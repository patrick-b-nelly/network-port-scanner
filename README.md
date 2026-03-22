import socket
from datetime import datetime
target = input("Enter target IP: ")
print(f"\nScanning target: {target}")
print("Time started:", datetime.now())
open_ports = []
for port in range(1, 1025):
sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
sock.settimeout(0.2)
result = sock.connect_ex((target, port))
if result == 0:
print(f"Port {port} is OPEN")
open_ports.append(port)
sock.close()
print("\nScan completed")
print("Open ports:", open_ports)
