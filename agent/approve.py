"""
approve.py — Acts on the approver's WhatsApp reply.

Called by the lightweight webhook (webhook.py) when a reply arrives, OR can be
run manually with a decision passed in. It reads pending.json, applies the
decision, and publishes if approved.

Reply grammar (parsed by webhook.py from the WhatsApp message text):
  APPROVE <run_id>              -> publish as-is
  EDIT <run_id>: <new caption>  -> replace caption, then publish
  SKIP <run_id>                 -> discard, post nothing
"""
import os
import json
import sys

import whatsapp
from publish import publish_all

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PENDING_PATH = os.path.join(ROOT, "pending.json")


def load_pending():
    with open(PENDING_PATH, encoding="utf-8") as f:
        return json.load(f)


def save_pending(p):
    with open(PENDING_PATH, "w", encoding="utf-8") as f:
        json.dump(p, f, indent=2, ensure_ascii=False)


def handle(decision: str, run_id: str, new_caption: str | None = None):
    pending = load_pending()
    if pending.get("run_id") != run_id:
        whatsapp.notify(f"⚠️ No pending post matches run {run_id}. Ignoring.")
        return

    if decision == "SKIP":
        pending["status"] = "skipped"
        save_pending(pending)
        whatsapp.notify(f"🗑️ Post {run_id} skipped. Nothing was published.")
        return

    if decision == "EDIT" and new_caption:
        pending["caption"] = new_caption

    # APPROVE (or EDIT then publish)
    caption = pending["caption"]
    image_path = pending["image_path"]
    results = publish_all(image_path, caption)
    pending["status"] = "published"
    pending["publish_results"] = results
    save_pending(pending)

    ok = [k for k, v in results.items() if "error" not in v]
    failed = [k for k, v in results.items() if "error" in v]
    msg = f"✅ Post {run_id} published to: {', '.join(ok) or 'no platforms configured'}."
    if failed:
        msg += f"\n⚠️ Failed: {', '.join(failed)} (check logs / tokens)."
    whatsapp.notify(msg)


if __name__ == "__main__":
    # Manual use:  python approve.py APPROVE 20260531
    decision = sys.argv[1].upper()
    run_id = sys.argv[2]
    new_caption = sys.argv[3] if len(sys.argv) > 3 else None
    handle(decision, run_id, new_caption)
