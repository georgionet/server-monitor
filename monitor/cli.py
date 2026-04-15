import argparse


def parse_args():
    parser = argparse.ArgumentParser(
        description="Server Monitor CLI - checkea servidores, actualiza Obsidian y envia alertas"
    )

    subparsers = parser.add_subparsers(dest="command")

    # check
    check_parser = subparsers.add_parser("check", help="Ejecutar health checks")
    check_parser.add_argument(
        "--update-vault", action="store_true",
        help="Actualizar nota en Obsidian vault"
    )
    check_parser.add_argument(
        "--alert", action="store_true",
        help="Enviar alertas por Telegram si hay fallos"
    )
    check_parser.add_argument(
        "--config", default="servers.yaml",
        help="Ruta al archivo de configuracion (default: servers.yaml)"
    )

    # update
    update_parser = subparsers.add_parser("update", help="Actualizar vault con ultimo check")
    update_parser.add_argument(
        "--config", default="servers.yaml",
        help="Ruta al archivo de configuracion"
    )

    return parser.parse_args()
