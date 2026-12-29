# Simple TCP Port Scanner
# Only scan machines you own or have permission to scan.
import socket 

target = input("Target IP: ")
start_port = int(input("Start port: "))
end_port = int(input("End port: "))

print(f"Scanning {target}...")

for port in range(start_port, end_port + 1):
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)  # TCP socket
    s.settimeout(0.5)   # wait max 0.5 sec
    result = s.connect_ex((target, port))
    if result == 0:
        print(f"Port {port} is OPEN")
    s.close()

print("Scan complete.")
