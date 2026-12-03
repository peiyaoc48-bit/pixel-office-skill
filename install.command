#!/bin/sh
# macOS: double-click to install
cd "$(dirname "$0")" && python3 install.py
printf '\n按回车关闭 / press Enter to close '; read _
