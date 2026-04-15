# server-monitor

CLI en Python que monitorea servidores, actualiza una nota en Obsidian con el estado y envia alertas por Telegram cuando algo falla.

## Que hace

- Checkea servidores via SSH, Docker, HTTP y puertos TCP
- Genera una tabla de estado en el Obsidian vault
- Manda alertas por Telegram solo cuando hay fallos

## Uso

```bash
# Instalar dependencias
pip install -r requirements.txt

# Copiar config y editar con tus datos
cp servers.yaml.example servers.yaml

# Checkear servidores
python main.py check

# Checkear + actualizar Obsidian
python main.py check --update-vault

# Checkear + alertas Telegram
python main.py check --alert

# Todo junto
python main.py check --update-vault --alert
```

## Configuracion (`servers.yaml`)

```yaml
telegram:
  bot_token: "TU_TOKEN"
  chat_id: "TU_CHAT_ID"

obsidian:
  vault_path: "/ruta/al/vault"
  note_path: "Infra/Estado actual.md"

servers:
  - name: Mi Servidor
    host: 1.2.3.4
    checks:
      - type: ssh
        port: 22
      - type: docker
        containers: [nginx, redis]
      - type: http
        url: https://ejemplo.com
```

## Tipos de check

| Tipo | Descripcion |
|------|-------------|
| `ssh` | Verifica que el puerto SSH responde |
| `docker` | Via SSH, verifica que los containers esten corriendo |
| `http` | Verifica que una URL devuelva el status code esperado |
| `port` | Verifica cualquier puerto TCP |

## Dependencias

- Python 3
- requests
- pyyaml
- paramiko

## Licencia

MIT
