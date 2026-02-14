import ast


class CodeAnalyzer(ast.NodeVisitor):
    def __init__(self):
        self.function_count = 0
        self.max_nesting = 0
        self.current_nesting = 0
        self.long_functions = []

    def visit_FunctionDef(self, node):
        self.function_count += 1

        lines = node.end_lineno - node.lineno
        if lines > 20:
            self.long_functions.append(node.name)

        self.generic_visit(node)

    def visit_If(self, node):
        self.current_nesting += 1
        self.max_nesting = max(self.max_nesting, self.current_nesting)
        self.generic_visit(node)
        self.current_nesting -= 1

    def visit_For(self, node):
        self.current_nesting += 1
        self.max_nesting = max(self.max_nesting, self.current_nesting)
        self.generic_visit(node)
        self.current_nesting -= 1

    def visit_While(self, node):
        self.current_nesting += 1
        self.max_nesting = max(self.max_nesting, self.current_nesting)
        self.generic_visit(node)
        self.current_nesting -= 1


def analyze_code(code: str) -> dict:
    tree = ast.parse(code)
    analyzer = CodeAnalyzer()
    analyzer.visit(tree)

    return {
        "functions": analyzer.function_count,
        "max_nesting": analyzer.max_nesting,
        "long_functions": analyzer.long_functions,
        "issues": (
            ["Deep nesting detected"] if analyzer.max_nesting > 3 else []
        ),
    }