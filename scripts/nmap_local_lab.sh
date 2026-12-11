#!/usr/bin/env bash
# Intentionally limited to the local training service and one TCP port.
set -euo pipefail

TARGET="127.0.0.1"
PORT="3000"
OUT="reports/nmap_local_lab.txt"

if ! command -v nmap >/dev/null 2>&1; then
  echo "Nmap is not installed. Install it from https://nmap.org/download.html"
  exit 1
fi

mkdir -p reports
echo "Scanning only ${TARGET}, TCP port ${PORT} (the local training lab)."
nmap -n -sT -sV --version-light -p "${PORT}" --reason "${TARGET}" -oN "${OUT}"
echo
echo "Saved output to ${OUT}"
