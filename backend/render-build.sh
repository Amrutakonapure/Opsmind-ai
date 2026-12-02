#!/usr/bin/env bash
set -e

pip install --no-cache-dir --index-url https://download.pytorch.org/whl/cpu torch==2.14.0

pip install --no-cache-dir -r requirements.txt
