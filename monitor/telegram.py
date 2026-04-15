import requests
import time


def send_alert(bot_token, chat_id, message):
    """Envia un mensaje via Telegram Bot API."""
    url = f"https://api.telegram.org/bot{bot_token}/sendMessage"
    payload = {
        "chat_id": chat_id,
        "text": message,
        "parse_mode": "Markdown",
    }

    try:
        resp = requests.post(url, json=payload, timeout=10)
        return resp.status_code == 200
    except requests.RequestException:
        return False


def build_alert_message(server_result):
    """Genera el mensaje de alerta para un servidor con checks fallidos."""
    failed = [c for c in server_result["checks"] if not c["ok"]]
    if not failed:
        return None

    lines = [f"*{server_result['name']}* ({server_result['host']})"]
    for check in failed:
        lines.append(f"  - {check['label']}: FAIL")

    return "\n".join(lines)


def build_status_message(results):
    """Genera el mensaje con el estado completo de todos los servidores."""
    lines = []
    for server in results:
        lines.append(f"*{server['name']}* ({server['host']})")
        for check in server["checks"]:
            icon = "OK" if check["ok"] else "FAIL"
            lines.append(f"  {check['label']}: {icon}")
        lines.append("")
    return "\n".join(lines)


def send_failed_alerts(telegram_config, results):
    """Envia alertas solo por los checks que fallaron."""
    bot_token = telegram_config.get("bot_token", "")
    chat_id = telegram_config.get("chat_id", "")

    if not bot_token or not chat_id:
        return False

    sent = False
    for server in results:
        msg = build_alert_message(server)
        if msg:
            send_alert(bot_token, chat_id, msg)
            sent = True

    return sent


def poll_messages(bot_token, allowed_chat_id, on_status):
    """Escucha mensajes de Telegram via long polling. Llama on_status() cuando recibe /status."""
    url = f"https://api.telegram.org/bot{bot_token}/getUpdates"
    offset = 0

    print("Bot escuchando... manda /status por Telegram")

    while True:
        try:
            resp = requests.get(
                url,
                params={"offset": offset, "timeout": 30},
                timeout=35,
            )
            data = resp.json()
        except (requests.RequestException, ValueError):
            time.sleep(5)
            continue

        for update in data.get("result", []):
            offset = update["update_id"] + 1

            message = update.get("message")
            if not message:
                continue

            chat_id = str(message["chat"]["id"])
            if chat_id != str(allowed_chat_id):
                continue

            text = message.get("text", "").strip()

            if text == "/status":
                results = on_status()
                msg = build_status_message(results)
                send_alert(bot_token, chat_id, msg)

            elif text == "/start" or text == "/help":
                send_alert(bot_token, chat_id, "Comandos:\n/status - ver estado de servidores")
