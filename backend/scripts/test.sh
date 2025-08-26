#!/bin/bash

# Set PYTHONPATH to include current directory
export PYTHONPATH=.

# Run pytest with uv
uv run pytest tests