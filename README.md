# Dagger CI Demo

A simple Python project with Dagger CI pipeline.

## Project Structure
- `app.py` - Simple utility functions
- `test_app.py` - Pytest tests
- `ci.py` - Dagger pipeline for CI

## Running the Pipeline

1. Install Dagger SDK:
   ```bash
   pip install dagger-io
   ```

2. Run the CI pipeline:
   ```bash
   python ci.py
   ```

## What the Pipeline Does
- Pulls a Python 3.12 container
- Installs dependencies from requirements.txt
- Runs pytest to execute tests
