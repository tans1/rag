SHELL := /bin/bash

# run all tests
test:
	uv run pytest

# install all dependencies
install:
	uv sync

# install project as a package
package:
	uv pip install -e .

# start the dev server
serve:
	uv run uvicorn src.server:app --reload
