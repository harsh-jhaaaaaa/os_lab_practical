#!/bin/bash
cd "$(dirname "$0")"
echo "OS Resource Management Simulator"
echo "Preparing environment..."
if [ ! -d .venv ]; then python3 -m venv .venv; fi
source .venv/bin/activate
python3 -m pip install -q -r requirements.txt
python3 main.py
printf "\nPress Enter to close..."
read
