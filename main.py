#!/usr/bin/env python3
from monitor.cli import parse_args
from monitor.config import load_config, get_servers, get_telegram_config, get_obsidian_config
from monitor.checks import run_checks
from monitor.obsidian import update_note
from monitor.telegram import send_failed_alerts


def print_results(results):
    for server in results:
        print(f"\n{server['name']} ({server['host']})")
        print("-" * 40)
        for check in server["checks"]:
            status = "OK" if check["ok"] else "FAIL"
            print(f"  {check['label']:30s} {status}")
    print()


def main():
    args = parse_args()

    if not args.command:
        print("Usa 'check' o 'update'. Ejecuta con --help para mas info.")
        return

    config = load_config(args.config)
    servers = get_servers(config)

    if args.command == "check":
        results = []
        for server in servers:
            result = run_checks(server)
            results.append(result)

        print_results(results)

        if args.update_vault:
            obsidian_cfg = get_obsidian_config(config)
            path = update_note(
                obsidian_cfg.get("vault_path", ""),
                obsidian_cfg.get("note_path", "Infra/Estado actual.md"),
                results,
            )
            print(f"Vault actualizado: {path}")

        if args.alert:
            telegram_cfg = get_telegram_config(config)
            if send_failed_alerts(telegram_cfg, results):
                print("Alertas enviadas por Telegram")
            else:
                print("Sin fallos para alertar")

    elif args.command == "update":
        results = []
        for server in servers:
            result = run_checks(server)
            results.append(result)

        obsidian_cfg = get_obsidian_config(config)
        path = update_note(
            obsidian_cfg.get("vault_path", ""),
            obsidian_cfg.get("note_path", "Infra/Estado actual.md"),
            results,
        )
        print(f"Vault actualizado: {path}")


if __name__ == "__main__":
    main()
