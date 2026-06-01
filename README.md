# BiasharaPOS — Weekly Social Media Agent

An automated agent that **every week**:

1. 🎨 Generates a branded BiasharaPOS post (Full HD, Plus Jakarta Sans, exact brand colors)
2. 📲 Sends it to you on **WhatsApp** for approval
3. ✅ When you reply **APPROVE**, auto-posts it to your social accounts

Nothing is ever posted without your approval.

```
┌──────────────────┐   weekly    ┌──────────────┐   image+caption   ┌──────────┐
│ GitHub Actions   │────cron─────▶│ run_weekly.py │──────────────────▶│ WhatsApp │
│ (scheduler)      │             │ (generate)    │                   │  (you)   │
└──────────────────┘             └──────────────┘                   └────┬─────┘
                                                                          │ reply
                                                            APPROVE / EDIT / SKIP
                                                                          ▼
                                  ┌──────────────┐   publish   ┌────────────────────┐
                                  │ webhook.py    │────────────▶│ Facebook / Instagram│
                                  │ approve.py    │             │  (Graph API)        │
                                  └──────────────┘             └────────────────────┘
```

## What's in here

| File | Purpose |
| --- | --- |
| `agent/run_weekly.py` | Weekly entrypoint: pick theme → render → send for approval |
| `agent/templates.py` | Brand CSS + the 7 post templates |
| `agent/generate.py` | Renders a template to a 1920×1920 PNG (Playwright) |
| `agent/content_calendar.json` | Rotating weekly themes + captions (edit freely) |
| `agent/whatsapp.py` | Sends the post to you on WhatsApp |
| `agent/webhook.py` | Receives your reply, parses APPROVE/EDIT/SKIP |
| `agent/approve.py` | Applies your decision, triggers publishing |
| `agent/publish.py` | Posts to Facebook + Instagram via Graph API |
| `.github/workflows/weekly-post.yml` | The scheduler (cron) |

## The weekly flow, in practice

- **Monday 09:00 EAT** — GitHub Actions runs, you get a WhatsApp with the image + caption.
- You reply one of:
  - `APPROVE 20260601` → publishes immediately
  - `EDIT 20260601: your new caption here` → swaps the caption, then publishes
  - `SKIP 20260601` → discards, posts nothing
- You get a confirmation WhatsApp once it's live.

The `run_id` (e.g. `20260601`) is just the date; it's included in every message.

## Setup (one time, ~30 min)

### 1. Create the repo
Push this folder to a new GitHub repository.

### 2. Get WhatsApp Cloud API credentials (free tier works)
1. Create a Meta developer app at <https://developers.facebook.com>.
2. Add the **WhatsApp** product. You'll get a **temporary token + phone number ID** to test.
3. For production, generate a **permanent token** (System User token).
4. Add your own number as a verified recipient (or use a live business number).

### 3. (Optional) Get Facebook/Instagram posting credentials
- **Facebook Page**: Page ID + a long-lived Page access token.
- **Instagram**: connect an IG Business account to the Page; get the IG User ID.
- Instagram requires the image at a public URL — the workflow can publish the PNG
  to GitHub Pages or a release asset and pass it as `PUBLIC_IMAGE_URL`.
- If you skip this, the agent still sends you the post on WhatsApp and you can
  post manually — auto-publish simply stays off until tokens are added.

### 4. Add GitHub Secrets
Repo → Settings → Secrets and variables → Actions → New repository secret:

| Secret | Required for | Example |
| --- | --- | --- |
| `WHATSAPP_TOKEN` | WhatsApp delivery | `EAAG...` |
| `WHATSAPP_PHONE_ID` | WhatsApp delivery | `123456789012345` |
| `APPROVER_PHONE` | WhatsApp delivery | `255754711960` |
| `META_PAGE_ID` | FB auto-post | `987654321` |
| `META_PAGE_TOKEN` | FB + IG auto-post | `EAAG...` |
| `IG_USER_ID` | IG auto-post | `178414...` |

### 5. Deploy the webhook (always-on, for replies)
The weekly generator runs on GitHub Actions, but receiving your *reply* needs an
always-reachable URL. Deploy `agent/webhook.py` to any free/cheap always-on host
(Render, Railway, Fly.io, or a small VPS):

```bash
pip install -r requirements.txt
export VERIFY_TOKEN=biashara-verify    # any string you choose
# also export the WHATSAPP_* and META_* vars used by approve.py/publish.py
python agent/webhook.py
```

Then in the Meta app's WhatsApp → Configuration, set the **Callback URL** to
`https://your-host/webhook` and the **Verify Token** to the same `VERIFY_TOKEN`.

### 6. Test it
- Run the workflow manually: Actions tab → *Weekly BiasharaPOS Post* → *Run workflow*.
- You should get a WhatsApp within a minute. Reply `APPROVE <run_id>` to test publishing.

## Running locally (for testing without the schedule)

```bash
pip install -r requirements.txt
python -m playwright install --with-deps chromium

# install the font
mkdir -p ~/.fonts && base="https://github.com/tokotype/PlusJakartaSans/raw/master/fonts/ttf"
for w in Regular Medium SemiBold Bold ExtraBold BoldItalic ExtraBoldItalic; do
  curl -sL "$base/PlusJakartaSans-$w.ttf" -o ~/.fonts/PlusJakartaSans-$w.ttf
done && fc-cache -f ~/.fonts

# just render one (no WhatsApp needed)
cd agent && python generate.py restaurant ../out/test.png

# full weekly run (needs WHATSAPP_* env vars set)
python run_weekly.py
```

## Customizing

- **Change the schedule** — edit the `cron` in `.github/workflows/weekly-post.yml`.
  (`0 6 * * 1` = Mondays 06:00 UTC. Use <https://crontab.guru> to build others.)
- **Add / edit themes** — edit `agent/content_calendar.json`. Add a new key under
  `themes` and add its key to `rotation`. To add a brand-new visual layout, add a
  template to `agent/templates.py` (CSS + HTML body) and reference it.
- **Change rotation order** — reorder the `rotation` array.
- **Add a platform** — write a `post_x()` in `publish.py` and call it from `publish_all()`.

## Notes & honest limits

- GitHub Actions' scheduled runs can be delayed a few minutes under load — fine for weekly.
- WhatsApp Cloud API free tier is enough for this volume (a handful of messages/week).
- Instagram cannot accept a direct file upload via API; it needs a public image URL.
- Keep tokens in GitHub Secrets / your host's env — never commit them.

## Update log

- Added the **Payments** template with real provider logos (M-Pesa, Mixx by Yas, Airtel Money, Visa, Mastercard, Cash). Logos live in `agent/assets/logos/` and are embedded at render time. The theme is registered in the rotation and content calendar.
