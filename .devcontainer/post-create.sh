#!/bin/bash

# Install OpenAI and Dotenv for Python
pip install python-dotenv
pip install openai

# Install developer tooling for linting, formatting, type-checking, and tests.
# These match the checks run in .github/workflows/code-quality.yml so
# contributors can reproduce them locally before opening a pull request.
pip install ruff black mypy pytest
