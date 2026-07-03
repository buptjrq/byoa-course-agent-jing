from __future__ import annotations

import argparse
import json
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Iterable
from urllib.request import Request, urlopen


@dataclass
class GitHubInfo:
    url: str
    title: str | None
    status: str


def read_text_files(paths: Iterable[Path]) -> dict[str, str]:
    result: dict[str, str] = {}
    for path in paths:
        if path.exists() and path.suffix.lower() in {".md", ".txt"}:
            result[str(path)] = path.read_text(encoding="utf-8")
    return result


def fetch_github_page(url: str) -> GitHubInfo:
    request = Request(url, headers={"User-Agent": "byoa-course-agent"})
    try:
        with urlopen(request, timeout=10) as response:
            html = response.read(200_000).decode("utf-8", errors="ignore")
        title = None
        if "<title>" in html and "</title>" in html:
            title = html.split("<title>", 1)[1].split("</title>", 1)[0].strip()
        return GitHubInfo(url=url, title=title, status="verified")
    except Exception as exc:
        return GitHubInfo(url=url, title=None, status=f"pending: {exc}")


def build_report_context(workspace: Path) -> dict[str, object]:
    prompt_path = workspace / "byoa-course-agent-jing" / "prompts" / "core_prompt.md"
    github_urls = [
        "https://github.com/buptjrq",
        "https://github.com/firstcontributions/first-contributions/pull/120421",
    ]
    return {
        "workspace": str(workspace),
        "context_files": read_text_files([prompt_path]),
        "github_info": [asdict(fetch_github_page(url)) for url in github_urls],
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Build context for course reports.")
    parser.add_argument("--workspace", default=".", help="Course workspace path")
    args = parser.parse_args()
    print(json.dumps(build_report_context(Path(args.workspace).resolve()), ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()

