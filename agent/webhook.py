"""
webhook.py — Tiny Flask webhook that receives WhatsApp replies and triggers
publishing. Deploy this anywhere that's always-on and cheap (Render, Railway,
Fly.io, a small VPS). It's separate from the weekly GitHub Action because a
webhook must be continuously reachable, whereas the generator only runs weekly.

Endpoints:
  GET  /webhook   -> Meta verification handshake
  POST /webhook   -> incoming messages; parses APPROVE/EDIT/SKIP and acts

Required env:
  VERIFY_TOKEN    A string you choose; also entered in the Meta webhook config
  (plus all WHATSAPP_* and publishing secrets used by approve.py / publish.py)
"""
import os
import re
from flask import Flask, request

from approve import handle

app = Flask(__name__)
VERIFY_TOKEN = os.environ.get("VERIFY_TOKEN", "biashara-verify")

CMD = re.compile(r"^\s*(APPROVE|SKIP|EDIT)\s+(\d{8})\s*:?\s*(.*)$", re.IGNORECASE | re.DOTALL)


@app.get("/webhook")
def verify():
    if (request.args.get("hub.mode") == "subscribe"
            and request.args.get("hub.verify_token") == VERIFY_TOKEN):
        return request.args.get("hub.challenge"), 200
    return "forbidden", 403


@app.post("/webhook")
def incoming():
    data = request.get_json(force=True, silent=True) or {}
    try:
        for entry in data.get("entry", []):
            for change in entry.get("changes", []):
                for msg in change.get("value", {}).get("messages", []):
                    text = (msg.get("text", {}) or {}).get("body", "")
                    m = CMD.match(text or "")
                    if not m:
                        continue
                    decision = m.group(1).upper()
                    run_id = m.group(2)
                    new_caption = (m.group(3) or "").strip() or None
                    handle(decision, run_id, new_caption if decision == "EDIT" else None)
    except Exception as e:  # never 500 back to Meta; just log
        print("webhook error:", e)
    return "ok", 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 8080)))
