# Simple TCP Port Scanner
# Only scan machines you own or have permission to scan.
import socket 
import sys

target = input("Target IP: ")

try:
    target_ip = socket.gethostbyname(target)   # also accepts hostnames
except socket.gaierror:
    print("Error: invalid IP address or hostname.")
    sys.exit(1)
try:
    start_port = int(input("Start port: "))
    end_port = int(input("End port: "))
except ValueError:
    print("Error: ports must be numbers.")
    sys.exit(1)

if start_port < 1 or end_port > 65535 or start_port > end_port:
    print("Error: ports must be between 1 and 65535, and start <= end.")
    sys.exit(1)

print(f"Scanning {target_ip}...")

try:
    for port in range(start_port, end_port + 1):
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(0.5)
        result = s.connect_ex((target_ip, port))
        if result == 0:
            print(f"Port {port} is OPEN")
        s.close()
except KeyboardInterrupt:
    print("\nScan stopped by user.")
    sys.exit(0)

print("Scan complete.")
