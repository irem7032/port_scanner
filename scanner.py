# Simple TCP Port Scanner (multithreaded)
# Only scan machines you own or have permission to scan.
import socket 
import sys
import time
from concurrent.futures import ThreadPoolExecutor

# Common TCP ports and their services
SERVICES = {
    21: "ftp",
    22: "ssh",
    23: "telnet",
    25: "smtp",
    53: "dns",
    80: "http",
    110: "pop3",
    143: "imap",
    443: "https",
    3306: "mysql",
    3389: "rdp",
    5432: "postgresql",
    8080: "http-alt",
}
def scan_port(port):
    """Return the port number if it is open, otherwise None."""
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.settimeout(0.5)
        if s.connect_ex((target_ip, port)) == 0:
            return port
    return None


target = input("Target IP: ")

try:
    target_ip = socket.gethostbyname(target) 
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
start_time = time.time()
open_ports = []

executor = ThreadPoolExecutor(max_workers=100)
try:
    for port in executor.map(scan_port, range(start_port, end_port + 1)):
        if port is not None:
            service = SERVICES.get(port, "unknown")
            print(f"Port {port:<5} is OPEN ({service})")
            open_ports.append(port)
except KeyboardInterrupt:
    executor.shutdown(wait=False, cancel_futures=True)
    print("\nScan stopped by user.")
    sys.exit(0)
executor.shutdown()

elapsed = time.time() - start_time
print(f"Scan complete in {elapsed:.2f} seconds. {len(open_ports)} open port(s) found.")
