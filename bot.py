import websocket, json, requests

TOKEN = "8406978886:AAF7wv1JbSbn_UEYJde9rFoFhvRENk9A6bA"
CHAT  = "8482720284"

def send(msg):
    requests.post(f"https://api.telegram.org/bot{TOKEN}/sendMessage",
                  data={"chat_id": CHAT, "text": msg, "parse_mode": "HTML"})

def on_message(ws, message):
    data = json.loads(message)
    if data.get("type") == "block":
        h = data.get("height")
        tx = data.get("nTx", 0)
        send(f"<b>NEW BITCOIN BLOCK</b>\nHeight: <code>{h}</code>\nTXs: <b>{tx:,}</b>")

def on_open(ws):
    send("Bot LIVE in GitHub Codespaces — alerts every ~10 min!")
    ws.send(json.dumps({"action":"want","data":["blocks"]}))

ws = websocket.WebSocketApp("wss://mempool.space/ws",
                            on_open=on_open,
                            on_message=on_message)
ws.run_forever(ping_interval=30)

add bot
