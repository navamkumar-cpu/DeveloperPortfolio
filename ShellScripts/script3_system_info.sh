#!/bin/bash

echo "===== SYSTEM INFORMATION ====="

echo "Current User:"
whoami

echo "Hostname:"
hostname

echo "Current Date:"
date

echo "Operating System:"
grep PRETTY_NAME /etc/os-release

echo "Disk Usage:"
df -h /

echo "Memory Information:"
free -h

echo "===== END OF REPORT ====="
