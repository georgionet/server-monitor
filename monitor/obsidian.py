from pathlib import Path


def update_note(vault_path, note_path, results):
    """Genera/actualiza la nota de estado en el Obsidian vault."""
    full_path = Path(vault_path) / note_path

    lines = ["# Estado Servidores\n"]

    if results:
        lines.append(f"> Ultima actualizacion: {results[0]['timestamp']}\n")

    for server in results:
        lines.append(f"## {server['name']} ({server['host']})\n")
        lines.append("| Check | Estado |")
        lines.append("|-------|--------|")

        for check in server["checks"]:
            status = "OK" if check["ok"] else "FAIL"
            lines.append(f"| {check['label']} | {status} |")

        lines.append("")

    full_path.parent.mkdir(parents=True, exist_ok=True)
    full_path.write_text("\n".join(lines), encoding="utf-8")

    return str(full_path)
