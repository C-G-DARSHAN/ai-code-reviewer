from setuptools import setup, find_packages

setup(
    name="ai-code-reviewer",
    version="0.1",
    packages=find_packages(),
    install_requires=[
        "requests",
        "radon"
    ],
    entry_points={
        "console_scripts": [
            "ai-review=ai_code_reviewer.cli:main",
        ],
    },
)