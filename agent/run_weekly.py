"""
run_weekly.py — The weekly agent entrypoint.

Flow:
  1. Pick this week's theme from the rotating content calendar (by ISO week number).
  2. Render the post image at Full HD.
  3. Save a 'pending' record (theme + caption + image path + run_id).
  4. Send the image + caption to the approver via WhatsApp.

Nothing is posted here. Publishing happens only after approval
(see approve.py, triggered by the WhatsApp reply webhook).
"""
import os
import json
import datetime

from generate import generate_post
import whatsapp

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CAL_PATH = os.path.join(os.path.dirname(__file__), "content_calendar.json")
PENDING_PATH = os.path.join(ROOT, "pending.json")
OUT_DIR = os.path.join(ROOT, "out")


def pick_theme(calendar: dict) -> str:
    """Rotate by ISO week number so consecutive weeks never repeat."""
    rotation = calendar["rotation"]
    week = datetime.date.today().isocalendar().week
    return rotation[week % len(rotation)]


def main():
    with open(CAL_PATH, encoding="utf-8") as f:
        calendar = json.load(f)

    theme_key = pick_theme(calendar)
    theme = calendar["themes"][theme_key]
    template = theme["template"]
    caption = theme["caption"]

    run_id = datetime.date.today().strftime("%Y%m%d")
    image_path = os.path.join(OUT_DIR, f"biasharapos-{theme_key}-{run_id}.png")

    print(f"Week theme: {theme_key} -> rendering {image_path}")
    generate_post(template, image_path)

    # Save pending record for the approval step to read later
    pending = {
        "run_id": run_id,
        "theme_key": theme_key,
        "template": template,
        "caption": caption,
        "image_path": image_path,
        "created_at": datetime.datetime.utcnow().isoformat() + "Z",
        "status": "awaiting_approval",
    }
    with open(PENDING_PATH, "w", encoding="utf-8") as f:
        json.dump(pending, f, indent=2, ensure_ascii=False)

    # Send to approver
    whatsapp.send_for_approval(image_path, caption, run_id)
    print("Done. Awaiting approval for run", run_id)


if __name__ == "__main__":
    main()
