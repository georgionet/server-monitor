import socket
import requests
import paramiko
from datetime import datetime


def check_port(host, port, timeout=5):
    """Verifica si un puerto TCP responde."""
    try:
        with socket.create_connection((host, port), timeout=timeout):
            return True
    except (socket.timeout, ConnectionRefusedError, OSError):
        return False


def check_http(url, expected_status=200, timeout=10):
    """Verifica si una URL responde con el status code esperado."""
    try:
        resp = requests.get(url, timeout=timeout, verify=True)
        return resp.status_code == expected_status
    except requests.RequestException:
        return False


def check_docker_containers(host, containers, ssh_key_path="~/.ssh/id_rsa", user="root", timeout=10):
    """Verifica via SSH que los containers de Docker esten corriendo."""
    results = {}
    key_path = _resolve_key(host, ssh_key_path)

    try:
        ssh = paramiko.SSHClient()
        ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())
        ssh.connect(host, username=user, key_filename=key_path, timeout=timeout)

        for container in containers:
            stdin, stdout, stderr = ssh.exec_command(
                f"docker ps --filter name={container} --format '{{{{.Names}}}}'"
            )
            output = stdout.read().decode().strip()
            results[container] = container in output

        ssh.close()
    except Exception:
        for container in containers:
            results[container] = False

    return results


def _resolve_key(host, default_key):
    """Resuelve la ruta de la clave SSH segun el host."""
    from pathlib import Path

    # Hetzner usa su propia key
    if host == "46.225.6.242":
        return str(Path.home() / ".ssh/hetzner_server")
    # AWS GS1 usa su propia key
    if host == "35.169.107.8":
        return str(Path.home() / ".ssh/n8nkey.pem")

    return str(Path(default_key).expanduser())


def _resolve_user(host):
    """Resuelve el usuario SSH segun el host."""
    if host == "46.225.6.242":
        return "jorge"
    if host == "35.169.107.8":
        return "ubuntu"
    return "root"


def run_checks(server):
    """Ejecuta todos los checks de un servidor y devuelve los resultados."""
    results = []
    host = server["host"]
    name = server["name"]

    for check in server.get("checks", []):
        check_type = check["type"]

        if check_type == "ssh":
            port = check.get("port", 22)
            ok = check_port(host, port, check.get("timeout", 5))
            results.append({
                "label": f"SSH :{port}",
                "ok": ok,
            })

        elif check_type == "port":
            port = check["port"]
            ok = check_port(host, port, check.get("timeout", 5))
            results.append({
                "label": f"Port :{port}",
                "ok": ok,
            })

        elif check_type == "http":
            url = check["url"]
            expected = check.get("status", 200)
            ok = check_http(url, expected)
            results.append({
                "label": f"HTTP {url}",
                "ok": ok,
            })

        elif check_type == "docker":
            containers = check.get("containers", [])
            user = _resolve_user(host)
            docker_results = check_docker_containers(host, containers, user=user)
            for container, ok in docker_results.items():
                results.append({
                    "label": f"Docker: {container}",
                    "ok": ok,
                })

    return {
        "name": name,
        "host": host,
        "checks": results,
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M"),
    }
