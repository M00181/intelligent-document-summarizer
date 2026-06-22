#!/usr/bin/env bash
# Simple run script: create venv, install deps, and run CLI on sample text
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python cli.py --file example_docs/sample.txt
