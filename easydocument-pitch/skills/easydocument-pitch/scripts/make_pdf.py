"""Turn the filled pitch page (HTML) into a phone-friendly PDF for WhatsApp.

Makes ONE tall page at phone width (the mobile layout), so it scrolls like a chat
on a phone with no zooming and no page breaks.

Usage: python make_pdf.py input.html output.pdf

Tries, in order:
  1. Playwright (pip install playwright; python -m playwright install chromium)
  2. A Chrome or Chromium already on the machine, in headless mode
"""
import os, shutil, subprocess, sys, pathlib

WIDTH = 420  # CSS px, a typical phone screen
src = pathlib.Path(sys.argv[1]).resolve()
out = pathlib.Path(sys.argv[2]).resolve()


def with_playwright():
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page(viewport={"width": WIDTH, "height": 900}, device_scale_factor=2)
        page.emulate_media(media="screen")
        page.goto(src.as_uri(), wait_until="networkidle")
        page.wait_for_timeout(800)  # let fonts settle
        height = page.evaluate("Math.ceil(document.documentElement.scrollHeight)") + 2
        page.pdf(path=str(out), width=f"{WIDTH}px", height=f"{height}px", print_background=True,
                 margin={"top": "0", "right": "0", "bottom": "0", "left": "0"}, prefer_css_page_size=False)
        browser.close()


def with_chrome_cli():
    names = ["chromium", "chromium-browser", "google-chrome", "google-chrome-stable", "chrome"]
    exe = next((shutil.which(n) for n in names if shutil.which(n)), None)
    if not exe:
        raise RuntimeError("No Chrome or Chromium found")
    # The page sizes its own printed page (@page) to the phone layout at this window width.
    subprocess.run([exe, "--headless=new", "--no-sandbox", "--disable-gpu", "--hide-scrollbars",
                    f"--window-size={WIDTH},900", "--virtual-time-budget=4000", "--no-pdf-header-footer",
                    f"--print-to-pdf={out}", src.as_uri() + "#pdf"], check=True, capture_output=True, timeout=120)


for attempt in (with_playwright, with_chrome_cli):
    try:
        attempt()
        if out.exists() and out.stat().st_size > 0:
            print(out)
            sys.exit(0)
    except Exception as e:  # try the next way
        print(f"{attempt.__name__} failed: {e}", file=sys.stderr)
sys.exit("Could not make the PDF. Install Playwright: pip install playwright && python -m playwright install chromium")
