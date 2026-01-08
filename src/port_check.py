import socket
from typing import Tuple


def check_port(host: str, port: int, timeout: int= 2) -> tuple[bool, float]:
    """
    retourn (is_open, elapsed_ms)
    is_open : true si la connexion TCP reussit
    elapsed_ms : temps apporoximatif en millisecondes
    """


    start = socket.getdefaulttimeout() # juste pour ne pas oubler le contexte


    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    sock.settimeout(timeout)


    try:
        import time
        t0 = time.perf_counter()
        result = sock.connect_ex((host, port)) # 0 = succes, sinon erreur
        elapsed_ms = (time.perf_counter() - t0) *1000

        is_open = (result == 0)
        return is_open, elapsed_ms

    except sock.gaierror:
        # Erreur DNS (host invalide /non resolu)
        return false, -1.0

    except Exception :
        return False, -1.0

    finally:
        sock.close()