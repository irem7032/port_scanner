# Port Scanner

A simple TCP port scanner written in Python using the `socket` module.

## How it works
For each port in the given range, the script tries to open a TCP connection.
If the connection succeeds, the port is reported as **OPEN**.

## Usage
```
python3 scanner.py
```
Enter the target IP and the port range when prompted.

## Example output
```
Target IP: 127.0.0.1
Start port: 7990
End port: 8010
Scanning 127.0.0.1...
Port 8000 is OPEN
Scan complete.
```

## Disclaimer
Only scan machines you own or have explicit permission to scan.
