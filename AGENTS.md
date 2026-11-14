# AGENTS.md

## Project Overview

This repository contains calculators for calculating electronic products, electrical circuits, and their components (transformers, capacitors, inductors). Most calculators are **Jupyter Notebooks**.

**Key Technologies:**

- Python 3.12+ with libraries: `pandas`, `numpy`, `matplotlib`
- Jupyter Notebooks for interactive learning
- Dev Containers for consistent development environment

## Environment Setup

### Python Environment Setup

Skip if directory `.venv` is exists

```bash
# Create file `.devcontainer/requirements.txt` (if not exists)
python3 .devcontainer/parse_deps.py

# Create virtual environment
python3 -m venv .venv

# Activate virtual environment
# On macOS/Linux:
source .venv/bin/activate
# On Windows PowerShell:
(Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned) ; (& .venv/Scripts/Activate.ps1)

# Install dependencies
.venv/Scripts/pip install -r .devcontainer/requirements.txt
```

### Dev Container Setup (Recommended)

The repository includes a `.devcontainer` configuration for GitHub Codespaces or VS Code Dev Containers:

1. Open repository in VS Code with Dev Containers extension
2. Dev Container will automatically:
   - Run post-create script (`.devcontainer/post-create.sh`)
   - Set up Jupyter kernel

## Development Workflow

### Running Python Scripts

```bash
# Activate virtual environment
# On macOS/Linux:
source .venv/bin/activate
# On Windows PowerShell:
(Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned) ; (& .venv/Scripts/Activate.ps1)

# Run a Python script in the repository root
.venv/Scripts/python <script-file-name>


# Or use VS Code with Python extension
```

### Running Jupyter Notebooks

```bash
# Activate virtual environment
# On macOS/Linux:
source .venv/bin/activate
# On Windows PowerShell:
(Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned) ; (& .venv/Scripts/Activate.ps1)

# Start Jupyter in the repository root
jupyter notebook <ipynb-filename>

# Or use VS Code with Jupyter extension
```

## Code Style Guidelines

### Python

- Use `pylint` for linting (some examples include `# pylint: disable=all` for simplicity)
- Follow PEP 8 naming conventions

### General Conventions

- Keep code simple and educational
- Include comments explaining key concepts

## Documentation Guidelines

### Markdown Style

- All URLs must be wrapped in `[text](url)` format with no extra spaces
- Relative links must start with `./` or `../`
- No country-specific locales in URLs (avoid `/en-us/`)
- Images stored in `./images` folder with descriptive names
- Use English characters, numbers, and dashes in file names

### Pre-submission Checks

This repository uses GitHub Actions for validation. Before submitting PRs:

1. **Check Markdown Links**:

   ```bash
   # The validate-markdown.yml workflow checks:
   # - Broken relative paths
   # - Missing tracking IDs on paths
   # - Missing tracking IDs on URLs
   # - URLs with country locale
   # - Broken external URLs
   ```

2. **Manual Testing**:
   - Test Python examples: Activate venv and run scripts
   - Test TypeScript examples: `npm install`, `npm run build`, `npm start`
   - Verify environment variables are configured correctly
   - Check that API keys work with the code examples

3. **Code Examples**:
   - Ensure all code runs without errors
   - Test with both Azure OpenAI and OpenAI API when applicable
   - Verify examples work with Microsoft Foundry Models where supported

## Common Workflows

### Updating Documentation

1. Edit README.md in the root directory
2. Follow Markdown guidelines (tracking IDs, relative links)

### Working with Dev Containers

1. Repository includes `.devcontainer/devcontainer.json`
2. Post-create script installs Python dependencies automatically
3. Extensions for Python and Jupyter are pre-configured
4. Environment instructions in `Dockerfile`

## Troubleshooting

### Common Issues

**Python Import Errors**:

- Ensure virtual environment is activated
- Run `pip install -r requirements.txt`
- Check Python version is 3.9+
