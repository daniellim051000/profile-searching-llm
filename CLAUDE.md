# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

This is a Python learning project focused on LLM (Large Language Model) development, specifically using LangChain framework. The project is in its initial setup phase with dependencies installed but no source code yet.

## Environment Setup

- **Virtual Environment**: The project uses a Python virtual environment located in `env/`
- **Dependencies**: Managed via `requirements.txt` with LangChain ecosystem packages
- **Python Version**: Python 3.13 (based on virtual environment structure)

To activate the virtual environment:
```bash
source env/bin/activate  # On macOS/Linux
```

To install dependencies:
```bash
pip install -r requirements.txt
```

## Key Dependencies

The project includes these major packages:
- **LangChain** (0.3.27): Core LangChain framework
- **LangChain Community** (0.3.27): Community integrations
- **LangSmith** (0.4.13): LangChain debugging and monitoring
- **Pydantic** (2.11.7): Data validation
- **NumPy** (2.3.2): Numerical computing
- **SQLAlchemy** (2.0.43): Database ORM

## Current State

This is a fresh project setup with:
- Virtual environment configured
- Dependencies installed
- No source code files yet
- No testing framework configured
- No linting/formatting tools configured

When adding new code, consider:
- Creating a logical project structure (e.g., `src/`, `tests/`, `examples/`)
- Adding development dependencies for testing (pytest, black, flake8)
- Following Python packaging best practices