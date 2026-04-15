#!/usr/bin/env python3
from monitor.cli import parse_args
from monitor.config import load_config, get_servers, get_telegram_config
from monitor.checks import run_checks
from monitor.telegram import send_failed_alerts, poll_messages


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
        print("Usa 'check' o 'bot'. Ejecuta con --help para mas info.")
        return

    config = load_config(args.config)
    servers = get_servers(config)

    if args.command == "check":
        results = []
        for server in servers:
            result = run_checks(server)
            results.append(result)

        print_results(results)

        if args.alert:
            telegram_cfg = get_telegram_config(config)
            if send_failed_alerts(telegram_cfg, results):
                print("Alertas enviadas por Telegram")
            else:
                print("Sin fallos para alertar")

    elif args.command == "bot":
        telegram_cfg = get_telegram_config(config)

        def on_status():
            results = []
            for server in servers:
                results.append(run_checks(server))
            return results

        poll_messages(
            telegram_cfg["bot_token"],
            telegram_cfg["chat_id"],
            on_status,
        )


if __name__ == "__main__":
    main()
