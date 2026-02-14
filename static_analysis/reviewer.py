from .analyzer import analyze_code
from .complexity import analyze_complexity
from .security import analyze_security


def review_code(code: str) -> dict:
    ast_report = analyze_code(code)
    complexity_report = analyze_complexity(code)
    security_report = analyze_security(code)

    return {
        "summary": {
            "functions": ast_report["functions"],
            "max_nesting": ast_report["max_nesting"],
            "average_complexity": complexity_report["average_complexity"],
            "security_issues": len(security_report),
        },
        "complexity": complexity_report["functions"],
        "security": security_report,
        "issues": ast_report["issues"],
    }