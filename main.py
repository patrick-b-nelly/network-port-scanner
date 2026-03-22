import socket
target = input("Enter target IP address: ")
print("Scanning target:", target)
open_ports = []
for port in range(1, 1025):
  sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
   sock.settimeout(0.2)
 result = sock.connect_ex((target, port))
if result == 0:
  print(f"Port {port} is OPEN")
  open_ports.append(port)
 sock.close()
print("\nScan complete.")
print("Open ports:", open_ports)
