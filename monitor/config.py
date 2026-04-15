import yaml
from pathlib import Path


def load_config(path="servers.yaml"):
    """Carga la configuracion desde un archivo YAML."""
    config_path = Path(path)
    if not config_path.exists():
        raise FileNotFoundError(f"No se encontro {path}")

    with open(config_path) as f:
        return yaml.safe_load(f)


def get_servers(config):
    return config.get("servers", [])


def get_telegram_config(config):
    return config.get("telegram", {})


def get_obsidian_config(config):
    return config.get("obsidian", {})
