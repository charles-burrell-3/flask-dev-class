#!/bin/bash
python -m venv venv
source ./venv/bin/activate
pip install make
make install
make update
deactivate