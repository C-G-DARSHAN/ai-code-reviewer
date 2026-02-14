from radon.complexity import cc_visit


def complexity_rank(score: int) -> str:
    if score <= 5:
        return "A"
    elif score <= 10:
        return "B"
    elif score <= 20:
        return "C"
    elif score <= 30:
        return "D"
    else:
        return "E"


def analyze_complexity(code: str) -> dict:
    results = cc_visit(code)

    functions = []
    total_complexity = 0

    for block in results:
        rank = complexity_rank(block.complexity)

        functions.append(
            {
                "name": block.name,
                "complexity": block.complexity,
                "rank": rank,
                "line_range": f"{block.lineno}-{block.endline}",
            }
        )

        total_complexity += block.complexity

    avg_complexity = (
        total_complexity / len(functions)
        if functions else 0
    )

    return {
        "functions": functions,
        "average_complexity": round(avg_complexity, 2),
    }