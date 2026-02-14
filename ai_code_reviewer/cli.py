import sys
from ai_code_reviewer.static_analysis.reviewer import review_code
from .ai_engine import explain_issue

def main():
    if len(sys.argv) != 2:
        print("Usage: python cli.py <file_path>")
        return

    file_path = sys.argv[1]

    with open(file_path) as f:
        code = f.read()

    report = review_code(code)

    print("\n=== AI CODE REVIEW REPORT ===\n")

    print("Summary:")
    for key, value in report["summary"].items():
        print(f"  {key}: {value}")

    if report.get("security"):
        print("\nSecurity Issues:\n")

        for issue in report["security"]:
            print(f"[!] {issue['severity']} Line {issue['line']}")
            print("Generating AI explanation...\n")

            explanation = explain_issue(code, issue)
            print(explanation)
            print("\n" + "="*60 + "\n")

if __name__ == "__main__":
    main()