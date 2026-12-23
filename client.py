# client.py
import socket

HOST = '127.0.0.1'
PORT = 65432

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
    s.connect((HOST, PORT))
    print("Connected to server")
    
    while True:
        # Send message
        msg = input("You: ")
        s.sendall(msg.encode())
        
        # Receive reply
        data = s.recv(1024)
        if not data:
            break
        print("Server:", data.decode())