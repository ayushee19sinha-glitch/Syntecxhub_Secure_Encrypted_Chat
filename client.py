import socket
import threading
from config import SERVER_HOST, SERVER_PORT, BUFFER_SIZE
from crypto_utils import encrypt_message, decrypt_message


def receive_messages(sock):
    while True:
        try:
            data = sock.recv(BUFFER_SIZE).decode()
            message = decrypt_message(data)
            print(f"\n[Received]: {message}")
        except:
            break


def start_client():
    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client.connect((SERVER_HOST, SERVER_PORT))

    threading.Thread(target=receive_messages, args=(client,), daemon=True).start()

    print("Connected to Secure Chat Server")

    while True:
        msg = input("You: ")
        encrypted = encrypt_message(msg)
        client.send(encrypted.encode())


if __name__ == "__main__":
    start_client()