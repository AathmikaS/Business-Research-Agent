"""Command-line entry point for the business research report generator."""

import argparse
import sys
from guardrails import Guardrails, GuardrailError
from researcher import research_business
from report_generator import save_report

try:
    guardrails.require_approval(
        action="publish",
        content=report
    )

    # Publishing function goes here
    print("Publishing approved!")

except GuardrailError as e:
    print("BLOCKED:", e)
def main() -> int:
    parser = argparse.ArgumentParser(
        description="Research a business and save a cited Markdown brief."
    )
    parser.add_argument("business", nargs="?", help="Business name to research")
    parser.add_argument(
        "-o", "--output", default="business_research_report.md",
        help="Output Markdown file (default: %(default)s)",
    )
    args = parser.parse_args()

    business = (args.business or input("Business to research: ")).strip()
    if not business:
        parser.error("a business name is required")

    report = research_business(business)
    if report.startswith("Research failed:"):
        print(report, file=sys.stderr)
        return 1

    path = save_report(business, report, args.output)
    print(f"Report saved to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
