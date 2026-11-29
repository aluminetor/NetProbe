import socket
from time import perf_counter

def probe(host, port, timeout=2.0):
    if not 1 <= port <= 65535 or timeout <= 0:
        raise ValueError("Puerto o timeout inválido")
    start = perf_counter()
    try:
        with socket.create_connection((host, port), timeout=timeout):
            pass
    except OSError as error:
        return {"host": host, "port": port, "reachable": False,
                "elapsed_ms": round((perf_counter() - start) * 1000, 2),
                "error": type(error).__name__}
    return {"host": host, "port": port, "reachable": True,
            "elapsed_ms": round((perf_counter() - start) * 1000, 2),
            "error": None}
