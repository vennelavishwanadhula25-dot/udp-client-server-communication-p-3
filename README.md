# Practical 3: Connectionless Client-Server Communication with UDP

A Python group-messaging demonstration using User Datagram Protocol (UDP) sockets. Clients send independent datagrams to a server, which relays messages to registered clients. The application models a game-lobby chat feature.

## Project files
- udp_server.py: UDP message relay server
- udp_client.py: interactive client with a background receive thread
- outputs/UDP_Client_Server_Practical.docx: full practical report and exact source listings

## Requirements
Python 3.9 or later. No external dependencies are required; the code uses Python standard-library socket and threading modules.

## Run locally
1. Open a terminal in this folder and run: python udp_server.py
2. Open two or more additional terminals and run: python udp_client.py
3. Enter a display name in each client and exchange messages.
4. Type /quit to leave. Stop the server with Ctrl+C.

For a LAN demonstration, set SERVER_HOST in udp_client.py to the server computer's reachable IPv4 address and allow UDP port 6000 through the trusted-network firewall. 127.0.0.1 only refers to the computer running that client.

## Application protocol
JOIN|name registers the sender address. MSG|text carries a chat message. QUIT leaves. SYSTEM|text is a server notice. MESSAGE|name|text is a relayed message. Each is a UTF-8 payload inside one datagram. recvfrom() provides packet data and sender address; sendto() sends a datagram to a destination. The server's broadcast is application-level fan-out: a separate unicast datagram is sent to each registered client.

## What the practical teaches
UDP keeps message boundaries and avoids a transport handshake, but does not guarantee delivery, ordering, or duplicate suppression. The server keeps an in-memory address-to-name table after JOIN. The client's background thread receives messages while the main thread waits for keyboard input. Message size is limited to keep packets modest.

## Testing ideas
Run one and then two clients; check welcome and join notices; exchange ASCII and Unicode text; include the separator character in a message; leave with /quit; try an incorrect server address; stop the server while a client is open. No reply after a lost datagram is expected because this sample has no acknowledgments or retransmission.

## Limitations and safety
The example has no authentication, encryption, rate limits, session expiry, or robust identity validation. UDP packets can be lost or reordered, and a crashed client can remain registered until server restart. Use on localhost or a trusted lab network only. Production systems should add appropriate security, congestion-aware sending, and reliability mechanisms where needed.

## References
- RFC 768, User Datagram Protocol: https://www.rfc-editor.org/rfc/rfc768
- Python socket documentation: https://docs.python.org/3/library/socket.html
