import requests


def send_alert(bot_token, chat_id, message):
    """Envia un mensaje de alerta via Telegram Bot API."""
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
