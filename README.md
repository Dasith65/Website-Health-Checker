# Website Health Checker

A Python tool that checks whether websites are up or down by sending HTTP requests and reading the status code.

## Features

- Checks multiple websites in one run using a list and a loop
- Prints Up when the status code is 200, Down otherwise
- Uses try/except so an unreachable site does not crash the script
- Sites can be changed by editing the sites list

## Usage

```bash
python3 health_checker.py
