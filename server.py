import socket
import threading
import time
import json
from config import SERVER_HOST, SERVER_PORT, BUFFER_SIZE
from crypto_utils import decrypt_message
from logger import log_event

clients = []
used_timestamps = set()

def broadcast(message, sender_socket):
    for client in clients:
        if client != sender_socket:
            try:
                client.send(message.encode())
            except:
                clients.remove(client)


def handle_client(client_socket, address):
    log_event(f"New connection from {address}")

    while True:
        try:
            data = client_socket.recv(BUFFER_SIZE).decode()
            print("Encrypted packet received:", data)

            if not data:
                break

            packet = json.loads(data)
            packet_timestamp = float(packet["timestamp"])
            current_time = time.time()

            if current_time - packet_timestamp > 30:
                raise Exception("Replay attack detected! Packet expired.")

            if str(packet_timestamp) in used_timestamps:
                raise Exception("Replay attack detected! Duplicate packet.")

            used_timestamps.add(str(packet_timestamp))

            message = decrypt_message(data)
            print(f"[{address}] {message}")
            log_event(f"Message from {address}: {message}")

            broadcast(data, client_socket)

        except Exception as e:
            log_event(f"Security alert from {address}: {str(e)}")
            print(f"Security alert from {address}: {str(e)}")
            break

    clients.remove(client_socket)
    client_socket.close()


def start_server():
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.bind((SERVER_HOST, SERVER_PORT))
    server.listen(5)

    print(f"Secure Server running on {SERVER_HOST}:{SERVER_PORT}")

    while True:
        client_socket, addr = server.accept()
        clients.append(client_socket)

        thread = threading.Thread(target=handle_client, args=(client_socket, addr))
        thread.start()


if __name__ == "__main__":
    start_server()