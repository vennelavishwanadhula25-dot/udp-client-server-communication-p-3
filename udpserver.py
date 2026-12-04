import socket

HOST, PORT = "0.0.0.0", 6000
MAX_PACKET = 1200
MAX_MESSAGE_PACKET = 1000
clients = {}

server_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
server_socket.bind((HOST, PORT))
print(f"UDP chat server listening on {HOST}:{PORT}")


def send(address, text):
    packet = text.encode("utf-8")
    if len(packet) <= MAX_PACKET:
        server_socket.sendto(packet, address)


def broadcast(text):
    for address in list(clients):
        send(address, text)


try:
    while True:
        packet, address = server_socket.recvfrom(MAX_PACKET)
        text = packet.decode("utf-8", errors="replace")
        command, separator, payload = text.partition("|")

        if command == "JOIN" and separator:
            name = payload.strip()[:24] or "Guest"
            clients[address] = name
            send(address, f"SYSTEM|Welcome, {name}")
            broadcast(f"SYSTEM|{name} joined the room.")
            print(f"{name} joined from {address}")

        elif (
            command == "MSG"
            and separator
            and address in clients
            and len(packet) <= MAX_MESSAGE_PACKET
        ):
            message = payload.strip()
            if message:
                name = clients[address]
                broadcast(f"MESSAGE|{name}|{message}")
                print(f"{name}: {message}")

        elif command == "QUIT" and address in clients:
            name = clients.pop(address)
            send(address, "SYSTEM|Goodbye.")
            broadcast(f"SYSTEM|{name} left the room.")
            print(f"{name} left")

except KeyboardInterrupt:
    print("\nServer stopped.")
finally:
    server_socket.close()
    