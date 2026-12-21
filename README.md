# Server Inventory Report

A Python script that parses server inventory data from JSON, summarizes running vs. stopped instances, flags servers missing an owner tag or exceeding 80% CPU usage, and exports high-CPU servers to CSV.

## Features
- Loads server records from servers.json.
- Counts total, running, and stopped servers.
- Identifies servers missing an owner tag.
- Flags servers with CPU usage above 80% and exports them to report.csv.

## Usage

Run the script using Python 3:

   python inventory.py
