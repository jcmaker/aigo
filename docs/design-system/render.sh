#!/bin/sh
# HTML과 PDF를 다시 만든다.
cd "$(dirname "$0")" && python3 build.py && "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new --disable-gpu --no-pdf-header-footer --print-to-pdf=AIGO-design-system.pdf "file://$PWD/index.html" 2>&1 | tail -1
