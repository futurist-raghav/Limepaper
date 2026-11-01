"""Render deck HTML files to PDF via headless Chromium. Run inside .deckenv."""
from pathlib import Path
from playwright.sync_api import sync_playwright

DECKS = ["investor", "business", "customer", "grant"]
HERE = Path(__file__).parent

with sync_playwright() as p:
    try:
        browser = p.chromium.launch()
    except Exception:
        fallback = Path.home() / "Library/Caches/ms-playwright/chromium-1234/chrome-mac-arm64/Google Chrome for Testing.app/Contents/MacOS/Google Chrome for Testing"
        browser = p.chromium.launch(executable_path=str(fallback))
    page = browser.new_page()
    for name in DECKS:
        html_path = HERE / f"{name}.html"
        page.goto(html_path.resolve().as_uri())
        pdf_path = HERE / f"Limepaper_{name.capitalize()}_Deck.pdf"
        page.pdf(
            path=str(pdf_path),
            width="13.333in",
            height="7.5in",
            print_background=True,
            margin={"top": "0", "bottom": "0", "left": "0", "right": "0"},
        )
        if name == "grant":
            official_path = HERE / "KT-2450_Ideathon_Deck.pdf"
            page.pdf(
                path=str(official_path),
                width="13.333in",
                height="7.5in",
                print_background=True,
                margin={"top": "0", "bottom": "0", "left": "0", "right": "0"},
            )
            print(f"rendered KT-2450_Ideathon_Deck.pdf")
        print(f"rendered {name}")
    browser.close()
