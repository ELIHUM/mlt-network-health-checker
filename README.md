# MLT Network Health Checker

A simple Python-based network health monitoring tool inspired by telecom and IT support environments.

## Features
- Ping connectivity checks
- TCP port availability checks
- CSV report generation
- Global status summary (OK / WARN / DOWN)
- Exit codes for automation
- Cross-platform (Windows / Linux / macOS)

## Usage
```bash
python src/main.py

## Example
python src/main.py --timeout 3 --output sample_output/report.csv

## Motivation

This project was built to understand and simulate basic network checks commonly performed by telecom and IT support teams.