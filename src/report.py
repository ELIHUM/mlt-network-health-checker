import csv
from pathlib import Path
from typing import Dict, List


def write_csv_report(rows: List[Dict], output_path: Path) -> None:
    """
    Écrit une liste de dictionnaires dans un fichier CSV.
    """
    output_path.parent.mkdir(parents=True, exist_ok=True)

    if not rows:
        # Créer un fichier vide avec juste l'entête standard
        fieldnames = [
            "timestamp",
            "target_name",
            "host",
            "ping_status",
            "port",
            "port_status",
            "port_latency_ms",
        ]
        with open(output_path, "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=fieldnames)
            writer.writeheader()
        return

    fieldnames = list(rows[0].keys())

    with open(output_path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)
