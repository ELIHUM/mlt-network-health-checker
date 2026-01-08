import subprocess
import platform


def ping(host: str, timeout: int = 2) -> bool:
    """
    Retourne true si l'hote repond au ping, sin no False.
    Compatible Windwos / Linux / macOS
    """

    system = platform.system().lower()
    
    if system == "windows":
        # -n 1: 1 paquet
        # -w timeout(ms)
        command =["ping", "-n", "1", "-w", str(timeout *10000), host]

    else:
        # -c 1 : 1 paquet 
        # -w timeout(s)
        command = ["ping", "-c", "1", "-W", str(timeout), host]


    result = subprocess.run(

        command,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL
    )

    return result.returncode == 0