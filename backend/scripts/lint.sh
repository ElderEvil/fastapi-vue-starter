#!/usr/bin/env bash

set -e
set -x

uv run --extra ai ty check app
ruff check app
ruff format app --check
