import socket
import threading

SERVER_HOST, SERVER_PORT = "127.0.0.1", 6000
MAX_PACKET = 1200
MAX_MESSAGE_PACKET = 1000

client_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
server_address = (SERVER_HOST, SERVER_PORT)


def receive_messages():
    while True:
        try:
            packet, _ = client_socket.recvfrom(MAX_PACKET)
            text = packet.decode("utf-8", errors="replace")
            parts = text.split("|", 2)

            if parts[0] == "MESSAGE" and len(parts) == 3:
                print(f"\n[{parts[1]}] {parts[2]}\n> ", end="", flush=True)
            elif parts[0] == "SYSTEM" and len(parts) > 1:
                print(f"\n* {parts[1]}\n> ", end="", flush=True)

        except OSError:
            break


name = input("Display name: ").strip()[:24] or "Guest"
client_socket.sendto(f"JOIN|{name}".encode("utf-8"), server_address)

threading.Thread(target=receive_messages, daemon=True).start()
print("Chat started. Type a message; enter /quit to leave.")

try:
    while True:
        message = input("> ").strip()

        if message.lower() == "/quit":
            client_socket.sendto(b"QUIT", server_address)
            break

        if message:
            packet = f"MSG|{message}".encode("utf-8")
            if len(packet) <= MAX_MESSAGE_PACKET:
                client_socket.sendto(packet, server_address)
            else:
                print("Message is too long for this practical.")

except (KeyboardInterrupt, EOFError):
    client_socket.sendto(b"QUIT", server_address)
finally:
    client_socket.close()
    