# Localhost Port Scanner

A beginner Python TCP port scanner built with the standard `socket` library to check common ports on localhost (`127.0.0.1`).

## Safety Notice
This script is configured strictly for `127.0.0.1` (your own machine) for educational and lab use. Only scan systems you own or have explicit permission to test.

## Features
- Scans 7 common ports with service names (SSH, HTTP, Windows RPC, HTTPS, SMB, LM Studio, RDP)
- Uses a short socket timeout so closed ports don't hang
- Collects and summarizes all open ports found at the end

## Usage
Run the script with Python 3:

    py port_scanner.py
