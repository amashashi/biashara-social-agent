"""
generate.py — Renders a BiasharaPOS post template to a Full HD (1920x1920) PNG.
Uses Playwright + locally installed Plus Jakarta Sans.
"""
import os
from playwright.sync_api import sync_playwright
from templates import render_html

OUTPUT_SIZE = 1920          # Full HD square
DESIGN_SIZE = 1080
SCALE = OUTPUT_SIZE / DESIGN_SIZE


def generate_post(template_key: str, out_path: str) -> str:
    """Render the given template to a Full HD PNG at out_path. Returns the path."""
    html = render_html(template_key)
    os.makedirs(os.path.dirname(out_path) or ".", exist_ok=True)
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page(
            viewport={"width": DESIGN_SIZE, "height": DESIGN_SIZE},
            device_scale_factor=SCALE,
        )
        page.set_content(html, wait_until="networkidle")
        page.wait_for_timeout(600)  # let webfont settle
        page.locator(".post").screenshot(path=out_path)
        browser.close()
    return out_path


if __name__ == "__main__":
    import sys
    key = sys.argv[1] if len(sys.argv) > 1 else "profit"
    out = sys.argv[2] if len(sys.argv) > 2 else f"out/{key}.png"
    print("Rendered:", generate_post(key, out))
