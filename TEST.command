#!/bin/bash
cd "$(dirname "$0")"
if [ ! -d .venv ]; then python3 -m venv .venv; fi
source .venv/bin/activate
python3 -m pip install -q -r requirements.txt
python3 -m unittest discover -v
printf "\nPress Enter to close..."
read
