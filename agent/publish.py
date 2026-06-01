"""
publish.py — Auto-post an approved image + caption to social platforms.

Currently supports Meta (Facebook Page + Instagram Business) via the Graph API,
which is the most common stack for a Tanzanian SME and shares the same token
family as WhatsApp. Add more platforms by writing additional post_* functions.

Required secrets (only for the platforms you enable):
  META_PAGE_ID           Facebook Page ID
  META_PAGE_TOKEN        Page access token (long-lived)
  IG_USER_ID             Instagram Business account ID
  PUBLIC_IMAGE_URL       A public https URL to the rendered PNG (see note below)

NOTE: Instagram's API requires the image to be at a public URL (it cannot accept
a raw upload). The workflow publishes the PNG to the repo's GitHub Pages / a
release asset and passes that URL in as PUBLIC_IMAGE_URL. Facebook can take a
direct file upload, so it does not need the public URL.
"""
import os
import time
import requests

GRAPH = "https://graph.facebook.com/v21.0"


def post_facebook(image_path: str, caption: str) -> dict:
    page_id = os.environ["META_PAGE_ID"]
    token = os.environ["META_PAGE_TOKEN"]
    url = f"{GRAPH}/{page_id}/photos"
    with open(image_path, "rb") as f:
        files = {"source": (os.path.basename(image_path), f, "image/png")}
        data = {"caption": caption, "access_token": token}
        r = requests.post(url, data=data, files=files, timeout=120)
    r.raise_for_status()
    print("Posted to Facebook:", r.json())
    return r.json()


def post_instagram(public_image_url: str, caption: str) -> dict:
    ig_id = os.environ["IG_USER_ID"]
    token = os.environ["META_PAGE_TOKEN"]
    # 1) create media container
    create = requests.post(
        f"{GRAPH}/{ig_id}/media",
        data={"image_url": public_image_url, "caption": caption, "access_token": token},
        timeout=120,
    )
    create.raise_for_status()
    creation_id = create.json()["id"]
    # 2) wait for container to be ready
    for _ in range(10):
        status = requests.get(
            f"{GRAPH}/{creation_id}",
            params={"fields": "status_code", "access_token": token},
            timeout=60,
        ).json()
        if status.get("status_code") == "FINISHED":
            break
        time.sleep(3)
    # 3) publish
    publish = requests.post(
        f"{GRAPH}/{ig_id}/media_publish",
        data={"creation_id": creation_id, "access_token": token},
        timeout=120,
    )
    publish.raise_for_status()
    print("Posted to Instagram:", publish.json())
    return publish.json()


def publish_all(image_path: str, caption: str) -> dict:
    """Post to every platform whose credentials are present. Skips others quietly."""
    results = {}
    if os.environ.get("META_PAGE_ID") and os.environ.get("META_PAGE_TOKEN"):
        try:
            results["facebook"] = post_facebook(image_path, caption)
        except Exception as e:
            results["facebook"] = {"error": str(e)}
    if os.environ.get("IG_USER_ID") and os.environ.get("PUBLIC_IMAGE_URL"):
        try:
            results["instagram"] = post_instagram(os.environ["PUBLIC_IMAGE_URL"], caption)
        except Exception as e:
            results["instagram"] = {"error": str(e)}
    return results
