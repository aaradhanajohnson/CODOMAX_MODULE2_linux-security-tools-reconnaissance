#!/usr/bin/env bash
# Basic read-only Linux system inspection for learning.
set -euo pipefail

echo "=== Identity ==="
whoami
id

echo
echo "=== Current directory ==="
pwd

echo
echo "=== Directory listing ==="
ls -lah

echo
echo "=== Operating system ==="
if [ -r /etc/os-release ]; then
  cat /etc/os-release
else
  uname -a
fi

echo
echo "=== Disk usage ==="
df -h

echo
echo "=== Memory ==="
free -h 2>/dev/null || vmstat -s | head -n 12

echo
echo "=== Processes (top entries) ==="
ps -eo pid,comm,%cpu,%mem --sort=-%cpu | head -n 12

echo
echo "=== Network interfaces ==="
ip -brief address 2>/dev/null || ifconfig 2>/dev/null || true

echo
echo "Inspection complete. This script does not modify system settings."
