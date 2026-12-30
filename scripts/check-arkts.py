"""Run the installed Kwai ArkTS checker and return a non-zero status on findings."""

import argparse
import os
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKIP = {".git", ".hvigor", ".preview", "node_modules", "oh_modules", "build", "dist"}


def is_source(path):
    return (
        path.suffix in {".ets", ".ts"}
        and path.name != "hvigorfile.ts"
        and not path.name.endswith((".d.ts", ".d.ets"))
    )


def sources(path):
    if path.is_file():
        if is_source(path):
            yield path
        return
    if not path.is_dir():
        raise FileNotFoundError(path)

    def fail(error):
        raise error

    for base, dirs, files in os.walk(path, onerror=fail):
        dirs[:] = sorted(set(dirs) - SKIP)
        for name in sorted(files):
            file = Path(base) / name
            if is_source(file):
                yield file


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("path", type=Path, nargs="?", default=ROOT / "apps/harmonyos")
    args = parser.parse_args()
    files = list(sources(args.path.resolve()))
    if not files:
        parser.error(f"没有可检查的 .ets 或 .ts 源文件，未运行检查。目录为 {args.path}")

    # The upstream CLI also exits successfully on findings. Use its engine directly.
    for root in (Path.home() / ".agents/skills", Path.home() / ".codex/skills"):
        tools = root / "arkts-code-check/tools"
        if (tools / "review_engine.py").is_file():
            break
    else:
        parser.error("缺少 arkts-code-check，请先检查用户级 Skill 安装。")

    sys.dont_write_bytecode = True
    sys.path.insert(0, str(tools))
    from review_engine import ReviewEngine
    from report_generator import ReportGenerator

    engine = ReviewEngine()
    issues = [issue for file in files for issue in engine.review_file(file)]
    output = ROOT / "artifacts/arkts"
    output.mkdir(parents=True, exist_ok=True)
    report = Path(tempfile.mkdtemp(prefix="run-", dir=output))
    results = report / "review_results.json"
    engine.save_results(issues, results)
    ReportGenerator(results).generate(report / "review_report.md")
    print(f"已检查 {len(files)} 个文件，发现 {len(issues)} 个问题。报告目录为 {report}")
    return 1 if issues else 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Exception as error:
        print(f"ArkTS 检查未完成，{error}", file=sys.stderr)
        sys.exit(2)
