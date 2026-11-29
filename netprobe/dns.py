import socket

def resolve(host):
    records = socket.getaddrinfo(host, None, type=socket.SOCK_STREAM)
    return sorted({record[4][0] for record in records})
