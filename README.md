# server-monitor

CLI en Python que monitorea servidores y envia alertas por Telegram. Tambien responde al comando `/status` desde Telegram para ver el estado en tiempo real.

## Que hace

- Checkea servidores via SSH, Docker, HTTP y puertos TCP
- Manda alertas por Telegram cuando algo falla
- Bot interactivo: manda `/status` por Telegram y recibe el estado al instante

## Uso

```bash
# Instalar dependencias
pip install -r requirements.txt

# Copiar config y editar con tus datos
cp servers.yaml.example servers.yaml

# Checkear servidores desde terminal
python main.py check

# Checkear + alertas Telegram si hay fallos
python main.py check --alert

# Iniciar bot (escucha /status por Telegram)
python main.py bot
```

## Comandos de Telegram

| Comando | Descripcion |
|---------|-------------|
| `/status` | Ver estado de todos los servidores |
| `/help` | Lista de comandos |

## Configuracion (`servers.yaml`)

```yaml
telegram:
  bot_token: "TU_TOKEN"
  chat_id: "TU_CHAT_ID"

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
