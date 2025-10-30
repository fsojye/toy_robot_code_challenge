# Toy Robot Code Challenge

## Requirements

- python3.10

## Quick start

```#!/bin/bash
python3 src/controller.py < commands
```

## Package Management

```#!/bin/bash
# install pipenv
python3 -m pip install pipenv

# install virtual environment
mkdir .venv
pipenv install -d

# activate virtual env
pipenv shell
```

## Usage

```#!/bin/bash
# send commands via tty
python src/controller.py

# or read commands from test file
python src/controller.py < commands
```

## Unit test

Test coverage report will be available in `.reports/unit_tests/pytest_cov/index.html`

```#!/bin/bash
# run unit test
pytest -v
```

## Logging

Change `LOG_LEVEL` in the environment to view debug logs.

```#!/bin/bash
export LOG_LEVEL=DEBUG
python src/controller.py < commands
```

Set `LOG_LEVEL` to `INFO` to silence output.

```#!/bin/bash
export LOG_LEVEL=INFO
python src/controller.py < commands
```
