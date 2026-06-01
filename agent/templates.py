"""
templates.py — BiasharaPOS brand CSS + HTML post templates.
All design tokens are pulled directly from biashara-pos.com to keep brand consistency.
"""
import os
import base64

_ASSETS = os.path.join(os.path.dirname(__file__), "assets", "logos")


def _logo(name: str) -> str:
    """Return a base64 data-URI for a payment logo so it embeds in the HTML."""
    path = os.path.join(_ASSETS, name)
    with open(path, "rb") as f:
        return "data:image/png;base64," + base64.b64encode(f.read()).decode()


# Payment logos (embedded as data URIs at render time)
LOGOS = {
    "mpesa": _logo("mpesa.png"),
    "mixx": _logo("mixx.png"),
    "airtel": _logo("airtel.png"),
    "visa": _logo("visa.png"),
    "mastercard": _logo("mastercard.png"),
    "cash": _logo("cash.png"),
}

# ── Brand CSS (Plus Jakarta Sans must be installed locally; see fonts/ and setup) ──
CSS = """
:root{
  --green:#239b46;--green-dark:#1a7534;--green-light:#e8f7ed;
  --white:#fff;--off-white:#f6f8f6;--border:#d8e8dc;
  --text:#0f1f14;--text-body:#2c3e30;--text-muted:#6b8070;--red:#e03d3d;--amber:#e0922d;
}
*{margin:0;padding:0;box-sizing:border-box;
  font-family:'Plus Jakarta Sans','Plus Jakarta Sans ExtraBold',sans-serif;}
body{width:1080px;height:1080px;overflow:hidden;}
.post{width:1080px;height:1080px;position:relative;overflow:hidden;}
.brand-name{font-size:34px;font-weight:800;color:var(--text);}
.brand-name em{color:var(--green);font-style:italic;font-weight:800;}
.website{font-size:24px;color:var(--text-muted);font-weight:500;}

/* PROFIT */
.t-profit{background:#fff;height:100%;display:flex;flex-direction:column;justify-content:space-between;padding:88px;position:relative;overflow:hidden;}
.t-profit::before{content:'';position:absolute;top:-160px;right:-160px;width:640px;height:640px;border-radius:50%;background:var(--green-light);}
.t-profit .eyebrow{font-size:22px;font-weight:700;letter-spacing:3.6px;text-transform:uppercase;color:var(--green);position:relative;z-index:1;}
.t-profit .headline{font-size:80px;font-weight:800;line-height:1.08;letter-spacing:-2.4px;color:var(--text);max-width:720px;position:relative;z-index:1;}
.t-profit .headline em{color:var(--green);font-style:normal;font-weight:800;}
.t-profit .profit-card{background:var(--green);border-radius:28px;padding:36px 44px;display:flex;align-items:center;justify-content:space-between;max-width:720px;position:relative;z-index:1;}
.t-profit .profit-label{font-size:24px;color:rgba(255,255,255,0.75);font-weight:500;}
.t-profit .profit-amount{font-size:60px;font-weight:800;color:#fff;letter-spacing:-2px;}
.t-profit .profit-sub{font-size:22px;color:rgba(255,255,255,0.65);margin-top:4px;}
.t-profit .tag-row{display:flex;gap:14px;flex-wrap:wrap;position:relative;z-index:1;}
.t-profit .tag{background:var(--green-light);border:2px solid var(--border);color:var(--green-dark);border-radius:40px;padding:10px 24px;font-size:22px;font-weight:600;}
.t-profit .brand-footer{display:flex;align-items:center;justify-content:space-between;position:relative;z-index:1;}

/* FLAT */
.t-flat{height:100%;display:flex;flex-direction:column;background:#fff;}
.t-flat .top-band{background:var(--green);padding:72px 80px 96px;position:relative;overflow:hidden;}
.t-flat .top-band::after{content:'';position:absolute;bottom:-80px;right:-80px;width:360px;height:360px;border-radius:50%;background:rgba(255,255,255,0.08);}
.t-flat .top-label{font-size:22px;font-weight:700;letter-spacing:3px;text-transform:uppercase;color:rgba(255,255,255,0.7);margin-bottom:20px;}
.t-flat .big-number{font-size:150px;font-weight:800;color:#fff;letter-spacing:-6px;line-height:1;}
.t-flat .currency{font-size:60px;vertical-align:super;}
.t-flat .per{font-size:48px;color:rgba(255,255,255,0.55);}
.t-flat .bottom-content{padding:48px 80px 64px;flex:1;display:flex;flex-direction:column;justify-content:space-between;}
.t-flat .comp-title{font-size:22px;font-weight:700;color:var(--text-muted);text-transform:uppercase;letter-spacing:2px;margin-bottom:24px;}
.t-flat .comp-row{display:flex;align-items:center;justify-content:space-between;padding:20px 0;border-bottom:2px solid var(--border);font-size:30px;}
.t-flat .comp-row:last-child{border-bottom:none;}
.t-flat .comp-label{color:var(--text-body);font-weight:500;}
.t-flat .comp-bad{color:var(--red);font-weight:700;}
.t-flat .comp-good{color:var(--green);font-weight:800;font-size:34px;display:flex;align-items:center;gap:14px;}
.t-flat .save-pill{background:var(--green);color:#fff;font-size:20px;font-weight:700;padding:6px 16px;border-radius:40px;}
.t-flat .brand-row{display:flex;align-items:center;justify-content:space-between;margin-top:8px;}
.t-flat .sub{font-size:26px;color:var(--text-muted);margin-bottom:20px;font-weight:500;}

/* TRA */
.t-tra{background:var(--off-white);height:100%;display:flex;flex-direction:column;justify-content:space-between;padding:80px;position:relative;overflow:hidden;}
.t-tra::before{content:'TRA';position:absolute;right:-20px;top:50%;transform:translateY(-50%) rotate(90deg);font-size:240px;font-weight:800;color:rgba(35,155,70,0.05);letter-spacing:-8px;}
.t-tra .top{display:flex;gap:56px;align-items:flex-start;}
.t-tra .receipt{background:#fff;border:2px solid var(--border);border-radius:20px;padding:32px 36px;font-size:22px;font-family:'Courier New',monospace;line-height:1.9;width:420px;box-shadow:0 8px 32px rgba(0,0,0,0.07);flex-shrink:0;}
.t-tra .receipt *{font-family:'Courier New',monospace;}
.t-tra .r-top{font-weight:700;text-align:center;border-bottom:2px dashed #ccc;padding-bottom:12px;margin-bottom:12px;color:var(--text);}
.t-tra .r-row{display:flex;justify-content:space-between;color:var(--text-body);}
.t-tra .r-total{font-weight:700;border-top:2px dashed #ccc;padding-top:12px;margin-top:12px;display:flex;justify-content:space-between;color:var(--text);}
.t-tra .r-rctvnum{font-size:17px;color:var(--text-muted);text-align:center;margin-top:12px;line-height:1.6;}
.t-tra .r-verified{color:var(--green);font-weight:700;}
.t-tra .headline{font-size:64px;font-weight:800;letter-spacing:-1.6px;line-height:1.15;color:var(--text);}
.t-tra .headline em{color:var(--green);font-style:normal;font-weight:800;}
.t-tra .pills{display:flex;flex-direction:column;gap:18px;position:relative;z-index:1;}
.t-tra .pill{display:flex;align-items:center;gap:18px;font-size:26px;color:var(--text-body);font-weight:500;}
.t-tra .pill .dot{width:14px;height:14px;border-radius:50%;background:var(--green);flex-shrink:0;}
.t-tra .brand-row{display:flex;justify-content:space-between;align-items:center;position:relative;z-index:1;}

/* FREE */
.t-free{background:#fff;height:100%;display:flex;flex-direction:column;justify-content:center;align-items:center;text-align:center;padding:96px;gap:40px;position:relative;overflow:hidden;}
.t-free::before{content:'';position:absolute;bottom:-120px;left:50%;transform:translateX(-50%);width:1100px;height:560px;border-radius:50%;background:var(--green-light);}
.t-free .free-badge{background:var(--green);color:#fff;font-size:26px;font-weight:700;padding:12px 36px;border-radius:40px;letter-spacing:1.6px;text-transform:uppercase;position:relative;z-index:1;}
.t-free .big-text{font-size:104px;font-weight:800;letter-spacing:-4px;line-height:1.0;color:var(--text);position:relative;z-index:1;}
.t-free .big-text em{color:var(--green);font-style:normal;font-weight:800;}
.t-free .sub{font-size:30px;color:var(--text-muted);max-width:680px;line-height:1.55;font-weight:500;position:relative;z-index:1;}
.t-free .cta-row{display:flex;gap:20px;justify-content:center;position:relative;z-index:1;}
.t-free .cta{background:var(--green);color:#fff;padding:26px 52px;border-radius:16px;font-weight:700;font-size:30px;}
.t-free .cta2{background:transparent;color:var(--text-muted);padding:26px 44px;border:3px solid var(--border);border-radius:16px;font-weight:600;font-size:30px;}
.t-free .brand-name{position:relative;z-index:1;}

/* INDUSTRIES */
.t-industries{background:var(--off-white);height:100%;display:flex;flex-direction:column;padding:80px;gap:40px;}
.t-industries .headline{font-size:80px;font-weight:800;letter-spacing:-2px;line-height:1.1;color:var(--text);}
.t-industries .headline em{color:var(--green);font-style:normal;font-weight:800;}
.t-industries .grid{display:grid;grid-template-columns:1fr 1fr;gap:20px;flex:1;}
.t-industries .ind-card{background:#fff;border:3px solid var(--border);border-radius:20px;padding:36px;display:flex;flex-direction:column;gap:12px;justify-content:center;}
.t-industries .ind-card .icon{font-size:56px;}
.t-industries .ind-card .name{font-size:34px;font-weight:700;color:var(--text);}
.t-industries .ind-card .desc{font-size:24px;color:var(--text-muted);font-weight:500;}
.t-industries .brand-row{display:flex;align-items:center;justify-content:space-between;}
.t-industries .site{font-size:24px;color:var(--text-muted);font-weight:500;}

/* OFFLINE */
.t-offline{background:#0f1f14;height:100%;display:flex;flex-direction:column;justify-content:space-between;padding:88px;position:relative;overflow:hidden;}
.t-offline::before{content:'';position:absolute;top:-200px;right:-200px;width:620px;height:620px;border-radius:50%;background:radial-gradient(circle,rgba(35,155,70,0.35) 0%,transparent 70%);}
.t-offline .eyebrow{font-size:22px;font-weight:700;letter-spacing:3.6px;text-transform:uppercase;color:#4fd97a;position:relative;z-index:1;display:flex;align-items:center;gap:14px;}
.t-offline .eyebrow .nosignal{display:inline-block;width:18px;height:18px;border-radius:50%;background:var(--red);box-shadow:0 0 16px rgba(224,61,61,0.7);}
.t-offline .headline{font-size:88px;font-weight:800;line-height:1.04;letter-spacing:-2.8px;color:#fff;max-width:760px;position:relative;z-index:1;}
.t-offline .headline em{color:#4fd97a;font-style:normal;font-weight:800;}
.t-offline .sub{font-size:30px;color:rgba(255,255,255,0.65);max-width:720px;line-height:1.5;font-weight:500;position:relative;z-index:1;}
.t-offline .flow{display:flex;align-items:stretch;gap:18px;position:relative;z-index:1;}
.t-offline .step{flex:1;background:rgba(255,255,255,0.06);border:1px solid rgba(255,255,255,0.12);border-radius:20px;padding:28px 26px;display:flex;flex-direction:column;gap:10px;}
.t-offline .step .ico{font-size:44px;}
.t-offline .step .st{font-size:26px;font-weight:700;color:#fff;}
.t-offline .step .sd{font-size:20px;color:rgba(255,255,255,0.6);font-weight:500;line-height:1.4;}
.t-offline .step.live{background:var(--green);border-color:var(--green);}
.t-offline .step.live .sd{color:rgba(255,255,255,0.8);}
.t-offline .arrow{display:flex;align-items:center;color:rgba(255,255,255,0.4);font-size:36px;}
.t-offline .brand-footer{display:flex;align-items:center;justify-content:space-between;position:relative;z-index:1;}
.t-offline .brand-name{color:#fff;}
.t-offline .brand-name em{color:#4fd97a;font-style:italic;font-weight:800;}
.t-offline .website{color:rgba(255,255,255,0.55);}

/* RESTAURANT */
.t-rest{background:var(--off-white);height:100%;display:flex;flex-direction:column;padding:76px 80px;gap:34px;position:relative;overflow:hidden;}
.t-rest::before{content:'';position:absolute;top:-160px;right:-120px;width:480px;height:480px;border-radius:50%;background:var(--green-light);}
.t-rest .eyebrow{font-size:22px;font-weight:700;letter-spacing:3px;text-transform:uppercase;color:var(--green);position:relative;z-index:1;}
.t-rest .headline{font-size:72px;font-weight:800;line-height:1.06;letter-spacing:-2.2px;color:var(--text);position:relative;z-index:1;}
.t-rest .headline em{color:var(--green);font-style:normal;font-weight:800;}
.t-rest .grid{display:grid;grid-template-columns:1fr 1fr;gap:20px;flex:1;position:relative;z-index:1;}
.t-rest .card{background:#fff;border:2px solid var(--border);border-radius:20px;padding:32px 34px;display:flex;flex-direction:column;gap:12px;justify-content:center;}
.t-rest .card .ico{font-size:48px;}
.t-rest .card .ct{font-size:30px;font-weight:700;color:var(--text);}
.t-rest .card .cd{font-size:22px;color:var(--text-muted);font-weight:500;line-height:1.4;}
.t-rest .brand-row{display:flex;align-items:center;justify-content:space-between;position:relative;z-index:1;}
.t-rest .site{font-size:24px;color:var(--text-muted);font-weight:500;}

/* PAYMENTS */
.t-pay{background:#fff;height:100%;display:flex;flex-direction:column;padding:72px 80px 64px;position:relative;overflow:hidden;}
.t-pay::before{content:'';position:absolute;top:-180px;left:-140px;width:520px;height:520px;border-radius:50%;background:var(--green-light);}
.t-pay .eyebrow{font-size:22px;font-weight:700;letter-spacing:3px;text-transform:uppercase;color:var(--green);position:relative;z-index:1;}
.t-pay .headline{font-size:78px;font-weight:800;line-height:1.05;letter-spacing:-2.6px;color:var(--text);position:relative;z-index:1;margin-top:22px;max-width:840px;}
.t-pay .headline em{color:var(--green);font-style:normal;font-weight:800;}
.t-pay .sub{font-size:28px;color:var(--text-muted);font-weight:500;line-height:1.5;position:relative;z-index:1;margin-top:24px;max-width:760px;}
.t-pay .methods{display:grid;grid-template-columns:repeat(3,1fr);gap:18px;position:relative;z-index:1;margin-top:40px;flex:1;align-content:center;}
.t-pay .m{background:#fff;border:2px solid var(--border);border-radius:20px;padding:24px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:16px;text-align:center;}
.t-pay .logo-wrap{height:96px;width:100%;display:flex;align-items:center;justify-content:center;}
.t-pay .logo-wrap img{max-height:96px;max-width:180px;object-fit:contain;}
.t-pay .logo-wrap.navy{background:#003b7d;border-radius:18px;padding:16px 26px;}
.t-pay .logo-wrap.navy img{max-height:78px;max-width:150px;}
.t-pay .m .tiny{font-size:20px;font-weight:600;color:var(--text-muted);}
.t-pay .strip{display:flex;align-items:center;gap:16px;background:var(--green);border-radius:18px;padding:22px 30px;position:relative;z-index:1;margin-top:8px;}
.t-pay .strip .big{font-size:30px;font-weight:800;color:#fff;white-space:nowrap;}
.t-pay .strip .small{font-size:22px;font-weight:500;color:rgba(255,255,255,0.85);}
.t-pay .brand-row{display:flex;align-items:center;justify-content:space-between;position:relative;z-index:1;margin-top:34px;}
.t-pay .site{font-size:24px;color:var(--text-muted);font-weight:500;}
"""

# ── HTML body for each template ──
TEMPLATES = {
"profit": """<div class="post"><div class="t-profit">
  <div class="eyebrow">BiasharaPOS · Real-time profit</div>
  <div class="headline">See your <em>real profit</em> after every sale.</div>
  <div class="profit-card">
    <div><div class="profit-label">Net profit · this sale</div>
    <div class="profit-amount">+TZS 4,200</div>
    <div class="profit-sub">after COGS · expenses · VAT</div></div>
    <div style="text-align:right"><div class="profit-label">Today</div>
    <div style="font-size:44px;font-weight:800;color:#fff">TZS 312k</div>
    <div class="profit-sub">▲ 18% vs yesterday</div></div>
  </div>
  <div class="tag-row"><span class="tag">✓ Works offline</span><span class="tag">✓ TRA-compliant</span><span class="tag">✓ TZS 35k/mo</span></div>
  <div class="brand-footer"><div class="brand-name">Biashara<em>POS</em></div><div class="website">biashara-pos.com</div></div>
</div></div>""",

"flat": """<div class="post"><div class="t-flat">
  <div class="top-band">
    <div class="top-label">Flat monthly fee · no per-transaction charges</div>
    <div class="big-number"><span class="currency">TZS </span>35k<span class="per">/mo</span></div>
  </div>
  <div class="bottom-content">
    <div>
      <div class="comp-title">At TZS 5M monthly sales</div>
      <div class="comp-row"><span class="comp-label">Competitors (3.5%)</span><span class="comp-bad">TZS 175,000</span></div>
      <div class="comp-row"><span class="comp-label" style="font-weight:700;color:#0f1f14">BiasharaPOS</span><span class="comp-good">TZS 35,000 <span class="save-pill">Save 80%</span></span></div>
    </div>
    <div>
      <div class="sub">Kaa na pesa zako.</div>
      <div class="brand-row"><div class="brand-name">Biashara<em>POS</em></div><div class="website">biashara-pos.com</div></div>
    </div>
  </div>
</div></div>""",

"tra": """<div class="post"><div class="t-tra">
  <div class="top">
    <div class="receipt">
      <div class="r-top">BIASHARAPOS<br>Dar es Salaam, TZ</div>
      <div class="r-row"><span>Cooking Oil 2L</span><span>9,500</span></div>
      <div class="r-row"><span>Rice 5kg</span><span>22,000</span></div>
      <div class="r-row"><span>Unga 2kg</span><span>3,500</span></div>
      <div class="r-total"><span>TOTAL</span><span>TZS 35,000</span></div>
      <div class="r-rctvnum">RCTVNUM: TZ2026-00847291<br><span class="r-verified">VFD Verified ✓</span></div>
    </div>
    <div class="headline">TRA-<em>native</em> compliance on every sale.</div>
  </div>
  <div class="pills">
    <div class="pill"><div class="dot"></div>Automatic VFD fiscal receipt numbers</div>
    <div class="pill"><div class="dot"></div>One-click TRA audit PDF reports</div>
    <div class="pill"><div class="dot"></div>NF525 tamper-proof receipt chain</div>
    <div class="pill"><div class="dot"></div>Uuzaji salama, TRA imeridhika.</div>
  </div>
  <div class="brand-row"><div class="brand-name">Biashara<em>POS</em></div><div class="website">biashara-pos.com</div></div>
</div></div>""",

"free": """<div class="post"><div class="t-free">
  <div class="free-badge">Free to start</div>
  <div class="big-text">Start selling.<br><em>Right now.</em></div>
  <div class="sub">No card required. No hardware needed. Works on any phone.</div>
  <div class="cta-row"><div class="cta">Start for Free →</div><div class="cta2">biashara-pos.com</div></div>
  <div class="brand-name">Biashara<em>POS</em></div>
</div></div>""",

"industries": """<div class="post"><div class="t-industries">
  <div class="headline">One <em>POS</em>.<br>Every business.</div>
  <div class="grid">
    <div class="ind-card"><div class="icon">👗</div><div class="name">Clothing</div><div class="desc">Sizes, colors & variants</div></div>
    <div class="ind-card"><div class="icon">🛒</div><div class="name">Retail</div><div class="desc">Barcodes & bulk import</div></div>
    <div class="ind-card"><div class="icon">🍽️</div><div class="name">Restaurant</div><div class="desc">Tables & kitchen tickets</div></div>
    <div class="ind-card"><div class="icon">💊</div><div class="name">Pharmacy</div><div class="desc">Expiry & batch tracking</div></div>
  </div>
  <div class="brand-row"><div class="brand-name">Biashara<em>POS</em></div><div class="site">Kila biashara, mfumo mmoja · biashara-pos.com</div></div>
</div></div>""",

"restaurant": """<div class="post"><div class="t-rest">
  <div class="eyebrow">BiasharaPOS · For restaurants</div>
  <div class="headline">Run the whole<br>restaurant from <em>one POS.</em></div>
  <div class="grid">
    <div class="card"><div class="ico">📱</div><div class="ct">QR code menu</div><div class="cd">Guests scan, browse & order from their table — no app needed.</div></div>
    <div class="card"><div class="ico">👨‍🍳</div><div class="ct">Kitchen Display (KDS)</div><div class="cd">Orders fire straight to the kitchen screen. No lost tickets.</div></div>
    <div class="card"><div class="ico">📅</div><div class="ct">Online reservations</div><div class="cd">Take table bookings online & manage your floor in real time.</div></div>
    <div class="card"><div class="ico">🍽️</div><div class="ct">Tables & split bills</div><div class="cd">Assign orders to tables, split checks & accept M-Pesa.</div></div>
  </div>
  <div class="brand-row"><div class="brand-name">Biashara<em>POS</em></div><div class="site">Mgahawa wako, mfumo mmoja · biashara-pos.com</div></div>
</div></div>""",

"offline": """<div class="post"><div class="t-offline">
  <div>
    <div class="eyebrow"><span class="nosignal"></span> Internet down? Keep selling.</div>
    <div class="headline" style="margin-top:34px;">No network.<br><em>No problem.</em></div>
    <div class="sub" style="margin-top:28px;">BiasharaPOS works fully offline. Sales queue on your device and auto-sync the moment you reconnect — nothing lost, ever. Uza bila intaneti.</div>
  </div>
  <div class="flow">
    <div class="step"><div class="ico">📴</div><div class="st">Network drops</div><div class="sd">Keep ringing up sales as normal</div></div>
    <div class="arrow">→</div>
    <div class="step"><div class="ico">💾</div><div class="st">Sales queue</div><div class="sd">Stored safely on your device</div></div>
    <div class="arrow">→</div>
    <div class="step live"><div class="ico">🔄</div><div class="st">Auto-sync</div><div class="sd">Everything uploads when you're back online</div></div>
  </div>
  <div class="brand-footer"><div class="brand-name">Biashara<em>POS</em></div><div class="website">biashara-pos.com</div></div>
</div></div>""",
}

# Payments template is built separately because it embeds logo data URIs.
TEMPLATES["payments"] = f"""<div class="post"><div class="t-pay">
  <div class="eyebrow">BiasharaPOS · Payments</div>
  <div class="headline">Accept <em>every way</em><br>your customers pay.</div>
  <div class="sub">Mobile money, cards or cash — all in one checkout, all reconciled automatically. Lipa kwa njia yoyote.</div>
  <div class="methods">
    <div class="m"><div class="logo-wrap"><img src="{LOGOS['mpesa']}"></div><div class="tiny">Instant STK push</div></div>
    <div class="m"><div class="logo-wrap navy"><img src="{LOGOS['mixx']}"></div><div class="tiny">Mixx by Yas</div></div>
    <div class="m"><div class="logo-wrap"><img src="{LOGOS['airtel']}"></div><div class="tiny">Instant push</div></div>
    <div class="m"><div class="logo-wrap"><img src="{LOGOS['visa']}"></div><div class="tiny">Tap &amp; chip</div></div>
    <div class="m"><div class="logo-wrap"><img src="{LOGOS['mastercard']}"></div><div class="tiny">Tap &amp; chip</div></div>
    <div class="m"><div class="logo-wrap"><img src="{LOGOS['cash']}"></div><div class="tiny">Cash · auto change</div></div>
  </div>
  <div class="strip"><div class="big">One checkout.</div><div class="small">Every payment auto-recorded &amp; reconciled in your dashboard.</div></div>
  <div class="brand-row"><div class="brand-name">Biashara<em>POS</em></div><div class="site">Lipa kwa njia yoyote · biashara-pos.com</div></div>
</div></div>"""


def render_html(template_key: str) -> str:
    body = TEMPLATES[template_key]
    return f"<!DOCTYPE html><html><head><meta charset='utf-8'><style>{CSS}</style></head><body>{body}</body></html>"
