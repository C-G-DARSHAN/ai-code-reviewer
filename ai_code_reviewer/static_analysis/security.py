import json
import tempfile
import subprocess


def analyze_security(code: str) -> list:
    """
    Runs Bandit security analysis on given Python code.
    Returns a list of security issues.
    """

    with tempfile.NamedTemporaryFile(
        mode="w", suffix=".py", delete=False
    ) as tmp:
        tmp.write(code)
        tmp_path = tmp.name

    try:
        result = subprocess.run(
            ["bandit", "-f", "json", tmp_path],
            capture_output=True,
            text=True,
        )

        data = json.loads(result.stdout)
        issues = []

        for item in data.get("results", []):
            issues.append(
                {
                    "issue": item["issue_text"],
                    "severity": item["issue_severity"],
                    "confidence": item["issue_confidence"],
                    "line": item["line_number"],
                }
            )

        return issues

    except Exception as e:
        return [{"error": str(e)}]