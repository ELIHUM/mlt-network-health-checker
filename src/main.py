import json
from pathlib import Path
from datetime import datetime
import sys

from ping_check import ping
from port_check import check_port
from report import write_csv_report
import argparse



def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="MLT Network Health Checker - Ping + Port checks + CSV report"
    )
    parser.add_argument(
        "--config",
        default="config/hosts.json",
        help="Path to JSON config file (default: config/hosts.json)"
    )
    parser.add_argument(
        "--output",
        default="sample_output/report.csv",
        help="Path to CSV output file (default: sample_output/report.csv)"
    )
    parser.add_argument(
        "--timeout",
        type=int,
        default=None,
        help="Override timeout in seconds (default: use config timeout_seconds)"
    )
    parser.add_argument(
        "--quiet",
        action="store_true",
        help="Less console output (still writes CSV and exit code)"
    )
    return parser.parse_args()


def load_config_from_path(config_path: Path) -> dict:
    with open(config_path, "r", encoding="utf-8") as f:
        return json.load(f)


def load_config() -> dict:
    config_path = Path(__file__).resolve().parent.parent / "config" / "hosts.json"
    with open(config_path, "r", encoding="utf-8") as f:
        return json.load(f)


def main() -> None:
    args = parse_args()

    config_path = Path(args.config).resolve()
    output_path = Path(args.output).resolve()

    cfg = load_config_from_path(config_path)
    targets = cfg.get("targets", [])
    timeout = cfg.get("timeout_seconds", 2)

    # override timeout si l'utilisateur le fournit
    if args.timeout is not None:
        timeout = args.timeout

    results = []
    timestamp = datetime.now().isoformat(timespec="seconds")

    down_hosts = 0
    closed_ports = 0

    if not args.quiet:
        print("MLT Network Health Checker (MVP)")
        print(f"Config: {config_path}")
        print(f"Output: {output_path}")
        print(f"Loaded {len(targets)} targets | timeout={timeout}s")
        print("-" * 50)
    for t in targets:
        host = t["host"]
        name = t["name"]
        ports = t.get("ports", [])

        is_up = ping(host, timeout)
        ping_status = "UP" if is_up else "DOWN"

        if not args.quiet:
            print(f"\n{name} ({host}) → {ping_status}")

        # Cas DOWN: écrire une ligne (ports vides) + skip
        if not is_up:
            results.append({
                "timestamp": timestamp,
                "target_name": name,
                "host": host,
                "ping_status": ping_status,
                "port": "",
                "port_status": "",
                "port_latency_ms": "",
            })
            print("  Skipping port checks (host not reachable).")
            down_hosts += 1
            continue

        # Cas UP sans ports configurés
        if not ports:
            results.append({
                "timestamp": timestamp,
                "target_name": name,
                "host": host,
                "ping_status": ping_status,
                "port": "",
                "port_status": "",
                "port_latency_ms": "",
            })
            print("  No ports configured.")
            continue

        # Cas UP avec ports
        for p in ports:
            is_open, ms = check_port(host, int(p), timeout)
            port_status = "OPEN" if is_open else "CLOSED"
            if not is_open:
                closed_ports += 1

            ms_value = f"{ms:.1f}" if ms >= 0 else ""

            print(f"  Port {p}: {port_status}" + (f" ({ms_value} ms)" if ms_value else ""))

            results.append({
                "timestamp": timestamp,
                "target_name": name,
                "host": host,
                "ping_status": ping_status,
                "port": int(p),
                "port_status": port_status,
                "port_latency_ms": ms_value,
            })

    
    
    write_csv_report(results, output_path)
    if not args.quiet:
        print(f"\nReport saved to: {output_path}")
    print(f"\nReport saved to: {output_path}")
    print("\n" + "=" * 50)
    print("SUMMARY")

    if down_hosts > 0:
        overall = "DOWN"
        exit_code = 2
    elif closed_ports > 0:
        overall = "WARN"
        exit_code = 1
    else:
        overall = "OK"
        exit_code = 0

    print(f"- Overall status: {overall}")
    print(f"- Hosts DOWN: {down_hosts}")
    print(f"- Ports CLOSED: {closed_ports}")
    print(f"- Exit code: {exit_code}")
    print("=" * 50)

    sys.exit(exit_code)



if __name__ == "__main__":
    main()
