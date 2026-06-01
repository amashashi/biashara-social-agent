# Quick Start — Deploy the BiasharaPOS Agent

Five steps. The whole thing takes ~30–40 min, mostly getting the WhatsApp token.

## Step 1 — Create the GitHub repo
- Go to <https://github.com/new>
- Name it e.g. `biashara-social-agent`
- Keep it **Private**. Do NOT add a README (we have one).
- Click **Create repository**. Copy the URL it shows, e.g.
  `https://github.com/yourname/biashara-social-agent.git`

## Step 2 — Push the code
On your computer, unzip `biashara-weekly-agent.zip`, open a terminal in the
`biashara-agent` folder, and run:

```bash
bash deploy.sh https://github.com/yourname/biashara-social-agent.git
```

(Git will ask you to log in to GitHub the first time — use your username and a
Personal Access Token as the password: create one at
GitHub → Settings → Developer settings → Personal access tokens.)

## Step 3 — Get WhatsApp Cloud API credentials
1. <https://developers.facebook.com> → Create App → type **Business**.
2. Add the **WhatsApp** product.
3. From the WhatsApp → API Setup page, copy:
   - **Temporary access token** (for testing) → later make a permanent one
   - **Phone number ID**
4. Add your own phone number under "To" and verify it with the code WhatsApp sends.

## Step 4 — Add GitHub Secrets
In your repo: **Settings → Secrets and variables → Actions → New repository secret**.
Add at least these three:

| Name | Value |
| --- | --- |
| `WHATSAPP_TOKEN` | the access token from step 3 |
| `WHATSAPP_PHONE_ID` | the phone number ID from step 3 |
| `APPROVER_PHONE` | your number, intl format, e.g. `2557XXXXXXXX` |

(Add `META_PAGE_ID`, `META_PAGE_TOKEN`, `IG_USER_ID` later when you want auto-posting.
Without them, you'll still get the post on WhatsApp and can post manually.)

## Step 5 — Test it
- Repo → **Actions** tab → **Weekly BiasharaPOS Post** → **Run workflow**.
- Within ~2 min you should get a WhatsApp with this week's post image + caption.
- It will run automatically every Monday from now on.

## Receiving your APPROVE reply (only needed for auto-posting)
GitHub Actions can't *listen* for your reply, so deploy `agent/webhook.py` to a
free always-on host (Render / Railway / Fly.io). See the README "Deploy the
webhook" section. Until then, just post manually after you review on WhatsApp.
