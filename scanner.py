# scanner.py -- بسيط لمسح بورتات TCP
import socket
import sys

def scan_host(host, start_port=1, end_port=1024):
    open_ports = []
    for port in range(start_port, end_port+1):
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(0.5)
        try:
            res = s.connect_ex((host, port))
            if res == 0:
                open_ports.append(port)
        except KeyboardInterrupt:
            print("Interrupted.")
            break
        finally:
            s.close()
    return open_ports

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python scanner.py <host> [start_port] [end_port]")
        sys.exit(1)
    host = sys.argv[1]
    start = int(sys.argv[2]) if len(sys.argv) > 2 else 1
    end = int(sys.argv[3]) if len(sys.argv) > 3 else 1024
    print(f"Scanning {host} ports {start}-{end} ...")
    res = scan_host(host, start, end)
    print("Open ports:", res) 
    