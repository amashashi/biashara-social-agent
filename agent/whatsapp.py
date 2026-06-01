"""
whatsapp.py — Send the weekly post to you for approval via WhatsApp Cloud API.

Requires (set as GitHub secrets / env vars):
  WHATSAPP_TOKEN         Meta WhatsApp Cloud API permanent access token
  WHATSAPP_PHONE_ID      Your WhatsApp Business phone-number ID
  APPROVER_PHONE         Your personal number in intl format, e.g. 255754711960

The image must be reachable by a public URL for WhatsApp to fetch it.
The agent uploads the PNG to the WhatsApp Media endpoint first, then sends it.
"""
import os
import requests

GRAPH = "https://graph.facebook.com/v21.0"


def _cfg():
    return (
        os.environ["WHATSAPP_TOKEN"],
        os.environ["WHATSAPP_PHONE_ID"],
        os.environ["APPROVER_PHONE"],
    )


def upload_media(image_path: str) -> str:
    """Upload a local PNG to WhatsApp, return the media_id."""
    token, phone_id, _ = _cfg()
    url = f"{GRAPH}/{phone_id}/media"
    with open(image_path, "rb") as f:
        files = {"file": (os.path.basename(image_path), f, "image/png")}
        data = {"messaging_product": "whatsapp", "type": "image/png"}
        headers = {"Authorization": f"Bearer {token}"}
        r = requests.post(url, headers=headers, data=data, files=files, timeout=60)
    r.raise_for_status()
    return r.json()["id"]


def send_for_approval(image_path: str, caption: str, run_id: str) -> None:
    """Send the post image + caption + approve/reject instructions to the approver."""
    token, phone_id, approver = _cfg()
    media_id = upload_media(image_path)
    url = f"{GRAPH}/{phone_id}/messages"
    headers = {"Authorization": f"Bearer {token}", "Content-Type": "application/json"}

    body = (
        f"📣 *BiasharaPOS — weekly post ready*\n\n"
        f"{caption}\n\n"
        f"———\n"
        f"Reply *APPROVE {run_id}* to publish, or *SKIP {run_id}* to discard.\n"
        f"To edit, reply *EDIT {run_id}: your new caption*."
    )

    payload = {
        "messaging_product": "whatsapp",
        "to": approver,
        "type": "image",
        "image": {"id": media_id, "caption": body[:1024]},
    }
    r = requests.post(url, headers=headers, json=payload, timeout=60)
    r.raise_for_status()
    print("Sent approval request to", approver)


def notify(text: str) -> None:
    """Plain-text WhatsApp message to the approver (status updates)."""
    token, phone_id, approver = _cfg()
    url = f"{GRAPH}/{phone_id}/messages"
    headers = {"Authorization": f"Bearer {token}", "Content-Type": "application/json"}
    payload = {
        "messaging_product": "whatsapp",
        "to": approver,
        "type": "text",
        "text": {"body": text[:4096]},
    }
    r = requests.post(url, headers=headers, json=payload, timeout=60)
    r.raise_for_status()
