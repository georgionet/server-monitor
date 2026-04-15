import argparse


def parse_args():
    parser = argparse.ArgumentParser(
        description="Server Monitor CLI - checkea servidores y envia alertas por Telegram"
    )

    subparsers = parser.add_subparsers(dest="command")

    # check
    check_parser = subparsers.add_parser("check", help="Ejecutar health checks")
    check_parser.add_argument(
        "--alert", action="store_true",
        help="Enviar alertas por Telegram si hay fallos"
    )
    check_parser.add_argument(
        "--config", default="servers.yaml",
        help="Ruta al archivo de configuracion (default: servers.yaml)"
    )

    # bot
    bot_parser = subparsers.add_parser("bot", help="Escuchar comandos por Telegram")
    bot_parser.add_argument(
        "--config", default="servers.yaml",
        help="Ruta al archivo de configuracion"
    )

    return parser.parse_args()
