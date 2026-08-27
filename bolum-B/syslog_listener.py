import socket

HOST = "0.0.0.0"
PORT = 514

def start_syslog_listener():
   
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    sock.bind((HOST, PORT))
    print(f"[*] NOC Syslog Listener started on UDP {PORT}...")
    print("[*] Waiting for incoming alerts...")

    try:
        while True:
         
            data, addr = sock.recvfrom(1024)
            message = data.decode('utf-8', errors='ignore').strip()
            print(f"\n[!] ALERT RECEIVED FROM {addr[0]}:")
            print(f"    -> {message}")
    except KeyboardInterrupt:
        print("\n[*] Listener stopped by user.")

if __name__ == "__main__":
    start_syslog_listener()
