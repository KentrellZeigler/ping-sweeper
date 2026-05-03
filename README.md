# Network Ping Sweeper

A Python network reconnaissance tool that sweeps a range of IP addresses, identifies alive hosts, and generates a timestamped report.

## What it does
- Accepts a network base and IP range as user input
- Pings each address in the range and records the response
- Identifies and lists all alive hosts on the network
- Saves a timestamped report to a text file

## Why I built it
Network reconnaissance is the first step in any security assessment. Before you can analyze services or detect vulnerabilities, you need to know which hosts are alive. This tool replicates that initial discovery phase and pairs directly with a port scanner for a complete reconnaissance workflow.

## Tech stack
- Python 3
- Built-in libraries only: `subprocess`, `datetime`

## How to run it

1. Clone this repository

git clone https://github.com/KentrellZeigler/ping-sweeper.git
cd ping-sweeper

2. Run the sweeper

python3 ping_sweeper.py

3. Enter your network details when prompted

Enter network base (e.g. 192.168.1): 192.168.1
Enter start of range (e.g. 1): 1
Enter end of range (e.g. 254) 20

## Sample output

```
--- Network Ping Sweep Report ---
Generated: 2026-05-03 02:15:51
Network scanned: 192.168.1.1 to 192.168.1.20

[ALIVE] 192.168.1.1
[ALIVE] 192.168.1.2
[ALIVE] 192.168.1.15

Total alive hosts: 3
--- Scan Complete ---
```

## How this fits into a reconnaissance workflow
1. Run the ping sweeper to identify alive hosts
2. Feed alive IPs into a port scanner to identify open services
3. Analyze results to detect misconfigured or unexpected services

## Author
Kentrell Zeigler  
[LinkedIn](https://www.linkedin.com/in/kentrell.zeigler) | [Portfolio](https://www.youtube.com/playlist?list=PLSJ9pQBYMJnCjqzSaE6GTfqEodK2FAhbi)