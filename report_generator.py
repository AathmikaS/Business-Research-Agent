"""Write generated research briefs to Markdown files."""

from pathlib import Path


def save_report(business: str, report: str, output: str = "business_research_report.md") -> Path:
    path = Path(output)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(f"# Business Research Brief: {business}\n\n{report.strip()}\n", encoding="utf-8")
    return path.resolve()
