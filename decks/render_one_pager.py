"""Render Limepaper One Pager to PDF via headless Chromium."""
import base64
from pathlib import Path
from playwright.sync_api import sync_playwright

HERE = Path(__file__).parent
ROOT = HERE.parent

def img_to_base64(path):
    with open(path, "rb") as f:
        data = f.read()
    ext = path.suffix.lower().replace(".", "")
    if ext == "jpg":
        ext = "jpeg"
    return f"data:image/{ext};base64,{base64.b64encode(data).decode('utf-8')}"

# Pre-encode images to ensure clean, standalone rendering
logo_b64 = img_to_base64(ROOT / "logo with name.png")
carton_b64 = img_to_base64(ROOT / "docs/images/skus/carton-mono.png")
mailer_b64 = img_to_base64(ROOT / "docs/images/skus/mailer.png")
notebook_b64 = img_to_base64(ROOT / "docs/images/skus/notebook.png")
bag_b64 = img_to_base64(ROOT / "docs/images/skus/bag-carry-premium.png")

html_content = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>Limepaper — Investor One Pager</title>
<style>
  @page {{
    size: A4 portrait;
    margin: 0;
  }}
  * {{
    box-sizing: border-box;
    margin: 0;
    padding: 0;
    -webkit-print-color-adjust: exact;
    print-color-adjust: exact;
  }}
  html, body {{
    width: 210mm;
    height: 297mm;
    max-height: 297mm;
    margin: 0;
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif;
    color: #1F2937;
    background: #FAF7F2;
  }}
  body {{
    padding: 14mm 16mm 12mm 16mm;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    overflow: hidden;
  }}
  
  /* Brand colors */
  :root {{
    --rust: #B5623A;
    --rust-dark: #964823;
    --rust-light: #FDF5F2;
    --rust-border: #F0D5C9;
    --green: #1F7A38;
    --green-bg: #F4FBF6;
    --green-border: #B7EB8F;
    --slate: #4B5563;
    --slate-light: #6B7280;
    --paper: #FAF7F2;
    --card-bg: #FFFFFF;
    --border: #E3DDD4;
    --border-dark: #D1C8BC;
  }}

  /* HEADER */
  .header {{
    display: flex;
    justify-content: space-between;
    align-items: center;
    border-bottom: 2.5px solid var(--rust);
    padding-bottom: 11px;
  }}
  .logo-box {{
    display: flex;
    align-items: center;
  }}
  .logo-img {{
    height: 48px;
    object-fit: contain;
  }}
  .tagline-box {{
    text-align: right;
  }}
  .company-title {{
    font-size: 21px;
    font-weight: 800;
    color: #111827;
    letter-spacing: -0.02em;
    text-transform: uppercase;
  }}
  .company-tagline {{
    font-size: 12.5px;
    color: var(--rust);
    font-weight: 700;
    margin-top: 1px;
  }}
  .meta-pills {{
    display: flex;
    gap: 6px;
    justify-content: flex-end;
    margin-top: 6px;
  }}
  .pill {{
    font-size: 10px;
    font-weight: 700;
    padding: 3px 9px;
    border-radius: 999px;
    background: #EBE4DA;
    color: #374151;
  }}
  .pill-green {{
    background: var(--green-bg);
    color: var(--green);
    border: 1px solid var(--green-border);
  }}
  .pill-rust {{
    background: var(--rust-light);
    color: var(--rust);
    border: 1px solid var(--rust-border);
  }}

  /* STATS BANNER */
  .stats-banner {{
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    background: var(--card-bg);
    border: 1px solid var(--border);
    border-radius: 9px;
    padding: 10px 14px;
    margin-top: 11px;
    box-shadow: 0 1px 3px rgba(0,0,0,0.03);
  }}
  .stat-item {{
    text-align: center;
    border-right: 1px solid var(--border);
    padding: 0 8px;
  }}
  .stat-item:last-child {{
    border-right: none;
  }}
  .stat-number {{
    font-size: 20px;
    font-weight: 800;
    color: var(--rust);
    line-height: 1.1;
  }}
  .stat-label {{
    font-size: 9.5px;
    font-weight: 700;
    color: var(--slate);
    text-transform: uppercase;
    letter-spacing: 0.04em;
    margin-top: 3px;
  }}

  /* SECTION TITLE */
  .sec-heading {{
    display: flex;
    align-items: center;
    gap: 8px;
    font-size: 11.5px;
    font-weight: 800;
    text-transform: uppercase;
    letter-spacing: 0.08em;
    color: var(--rust);
    margin-top: 11px;
    margin-bottom: 7px;
  }}
  .sec-heading::after {{
    content: "";
    flex: 1;
    height: 1px;
    background: var(--border-dark);
  }}

  /* TWO COLUMN PROBLEM & SOLUTION */
  .two-col {{
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 12px;
  }}
  .card {{
    background: var(--card-bg);
    border: 1px solid var(--border);
    border-radius: 9px;
    padding: 11px 13px;
    box-shadow: 0 1px 2px rgba(0,0,0,0.02);
  }}
  .card-problem {{
    border-left: 3.5px solid #D97706;
  }}
  .card-solution {{
    border-left: 3.5px solid var(--green);
  }}
  .card-title {{
    font-size: 12px;
    font-weight: 800;
    color: #111827;
    margin-bottom: 6px;
    display: flex;
    align-items: center;
    gap: 6px;
  }}
  .card-list {{
    list-style: none;
    font-size: 10.5px;
    line-height: 1.42;
    color: #374151;
  }}
  .card-list li {{
    position: relative;
    padding-left: 12px;
    margin-bottom: 5px;
  }}
  .card-list li:last-child {{
    margin-bottom: 0;
  }}
  .card-list li::before {{
    content: "•";
    position: absolute;
    left: 0;
    font-weight: 800;
    font-size: 12px;
  }}
  .card-problem .card-list li::before {{
    color: #D97706;
  }}
  .card-solution .card-list li::before {{
    color: var(--green);
  }}

  /* PRODUCT SHOWCASE */
  .sku-grid {{
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 10px;
  }}
  .sku-card {{
    background: var(--card-bg);
    border: 1px solid var(--border);
    border-radius: 8px;
    padding: 8px;
    text-align: center;
    box-shadow: 0 1px 2px rgba(0,0,0,0.02);
  }}
  .sku-img {{
    width: 100%;
    height: 60px;
    object-fit: contain;
    background: #FAF7F2;
    border-radius: 6px;
    margin-bottom: 6px;
    padding: 2px;
  }}
  .sku-name {{
    font-size: 10.5px;
    font-weight: 700;
    color: #111827;
  }}
  .sku-desc {{
    font-size: 8.8px;
    color: var(--slate);
    margin-top: 2px;
    line-height: 1.25;
  }}

  /* ECONOMICS & TRACTION 2-COL */
  .grid-economics {{
    display: grid;
    grid-template-columns: 1.2fr 0.8fr;
    gap: 12px;
  }}
  .econ-table {{
    width: 100%;
    border-collapse: collapse;
    font-size: 9.6px;
    margin-top: 5px;
  }}
  .econ-table th {{
    background: #EDE6DC;
    color: #374151;
    font-weight: 700;
    text-align: left;
    padding: 5px 8px;
    font-size: 9.2px;
    text-transform: uppercase;
  }}
  .econ-table td {{
    padding: 5px 8px;
    border-bottom: 1px solid var(--border);
    color: #1F2937;
    line-height: 1.25;
  }}
  .econ-table tr:last-child td {{
    border-bottom: none;
  }}
  .highlight-green {{
    color: var(--green);
    font-weight: 700;
  }}

  /* TEAM & ASK */
  .grid-bottom {{
    display: grid;
    grid-template-columns: 1.2fr 0.8fr;
    gap: 12px;
  }}
  .team-grid {{
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 8px;
  }}
  .team-member {{
    background: var(--card-bg);
    border: 1px solid var(--border);
    border-radius: 8px;
    padding: 8px;
    box-shadow: 0 1px 2px rgba(0,0,0,0.02);
  }}
  .team-name {{
    font-size: 10.8px;
    font-weight: 800;
    color: #111827;
  }}
  .team-role {{
    font-size: 8.8px;
    font-weight: 700;
    color: var(--rust);
    margin-top: 2px;
  }}
  .team-bio {{
    font-size: 8.5px;
    color: var(--slate);
    line-height: 1.3;
    margin-top: 4px;
  }}

  .ask-box {{
    background: #FFF9F5;
    border: 1.5px solid var(--rust);
    border-radius: 9px;
    padding: 9px 12px;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
  }}
  .ask-title {{
    font-size: 11.5px;
    font-weight: 800;
    color: var(--rust);
    display: flex;
    justify-content: space-between;
    align-items: center;
  }}
  .ask-amount {{
    font-size: 12px;
    background: var(--rust);
    color: #FFFFFF;
    font-weight: 800;
    padding: 2.5px 8px;
    border-radius: 4px;
    letter-spacing: 0.02em;
  }}
  .ask-list {{
    list-style: none;
    font-size: 9.3px;
    line-height: 1.38;
    color: #374151;
    margin-top: 6px;
  }}
  .ask-list li {{
    position: relative;
    padding-left: 13px;
    margin-bottom: 4px;
  }}
  .ask-list li:last-child {{
    margin-bottom: 0;
  }}
  .ask-list li::before {{
    content: "✓";
    position: absolute;
    left: 0;
    color: var(--rust);
    font-weight: 800;
    font-size: 9px;
  }}

  /* FOOTER */
  .footer {{
    display: flex;
    justify-content: space-between;
    align-items: center;
    border-top: 1.5px solid var(--border-dark);
    padding-top: 8px;
    margin-top: 10px;
    font-size: 9.5px;
    color: var(--slate);
  }}
  .contact-links {{
    display: flex;
    gap: 14px;
    font-weight: 600;
  }}
  .contact-links a {{
    color: var(--rust);
    text-decoration: none;
    font-weight: 700;
  }}
</style>
</head>
<body>

  <!-- HEADER -->
  <div>
    <div class="header">
      <div class="logo-box">
        <img src="{logo_b64}" alt="Limepaper Logo" class="logo-img">
      </div>
      <div class="tagline-box">
        <div class="company-title">Limepaper</div>
        <div class="company-tagline">Tree-Free & Water-Free Stone Paper from Rajasthan Marble Waste</div>
        <div class="meta-pills">
          <span class="pill pill-green">Circular Climate-Tech</span>
          <span class="pill pill-rust">Pre-Seed Stage</span>
          <span class="pill">Kishangarh & Pushkar, Rajasthan</span>
          <span class="pill">B2B Manufacturing</span>
        </div>
      </div>
    </div>

    <!-- METRICS STRIP -->
    <div class="stats-banner">
      <div class="stat-item">
        <div class="stat-number">~80%</div>
        <div class="stat-label">Mineral Slurry Waste</div>
      </div>
      <div class="stat-item">
        <div class="stat-number">0 L / 0 Trees</div>
        <div class="stat-label">Zero Forestry & Water</div>
      </div>
      <div class="stat-item">
        <div class="stat-number">30–40%</div>
        <div class="stat-label">Material Cost Advantage</div>
      </div>
      <div class="stat-item">
        <div class="stat-number">$123M / 8.8%</div>
        <div class="stat-label">India Market ('33 CAGR)</div>
      </div>
    </div>
  </div>

  <!-- THE PROBLEM & SOLUTION -->
  <div>
    <div class="sec-heading">Problem & Disruptive Solution</div>
    <div class="two-col">
      <div class="card card-problem">
        <div class="card-title">⚠️ The Dual Ecological & Supply Crisis</div>
        <ul class="card-list">
          <li><strong>10M+ Tonnes Marble Slurry Liability:</strong> Kishangarh dumping yards take a truck every 10 min. CPCB/NGT strictly flag groundwater leaching and dust pollution; quarry processors pay disposal fees.</li>
          <li><strong>Pulp & Plastic Regulatory Pinch:</strong> Conventional wood paper consumes ~200T water and ~2,900 kWh per tonne with heavy chemical bleaching. Wood pulp costs surged +88% in recent cycles.</li>
          <li><strong>Tightening ESG & PWM Mandates:</strong> Single-use plastic bans and Extended Producer Responsibility (EPR) force FMCG/packaging buyers into scarce, costly green alternatives.</li>
        </ul>
      </div>

      <div class="card card-solution">
        <div class="card-title">🌱 The Limepaper Proprietary Solution</div>
        <ul class="card-list">
          <li><strong>Upcycling Mineral Hazard into Substrate:</strong> Compounding ~80% micronized calcium carbonate (CaCO₃) waste + ~18% recyclable HDPE resin + ~2% eco-coupling agents.</li>
          <li><strong>Waterless Dry Extrusion (160–180°C):</strong> Zero forestry pulp, zero process water, and zero acid/chlorine bleaching. Low carbon footprint with non-toxic, closed-loop processing.</li>
          <li><strong>Superior Drop-In Performance:</strong> 100% waterproof, tear-resistant, grease-proof, bug-resistant, photo-degradable under UV, and fully recyclable under HDPE Stream (Cat. 2).</li>
        </ul>
      </div>
    </div>
  </div>

  <!-- PRODUCT SKUS -->
  <div>
    <div class="sec-heading">Target B2B Product Applications</div>
    <div class="sku-grid">
      <div class="sku-card">
        <img src="{carton_b64}" class="sku-img" alt="Cartons">
        <div class="sku-name">Rigid & Folding Cartons</div>
        <div class="sku-desc">Waterproof luxury mono-cartons for cosmetics, pharma & premium FMCG.</div>
      </div>
      <div class="sku-card">
        <img src="{mailer_b64}" class="sku-img" alt="Mailers">
        <div class="sku-name">E-Commerce Mailers</div>
        <div class="sku-desc">Tear-proof courier bags replacing single-use plastic LDPE polybags.</div>
      </div>
      <div class="sku-card">
        <img src="{bag_b64}" class="sku-img" alt="Bags">
        <div class="sku-name">Boutique & Carry Bags</div>
        <div class="sku-desc">Heavy-duty, rainproof retail shopping bags with luxury matte texture.</div>
      </div>
      <div class="sku-card">
        <img src="{notebook_b64}" class="sku-img" alt="Notebooks">
        <div class="sku-name">Substrate Rolls & Stationery</div>
        <div class="sku-desc">Raw 120–450 GSM rolls for converters; all-weather durable notebooks.</div>
      </div>
    </div>
  </div>

  <!-- BUSINESS MODEL & TRACTION -->
  <div>
    <div class="sec-heading">Unit Economics & Validation Traction</div>
    <div class="grid-economics">
      <div class="card" style="padding: 9px 12px;">
        <div class="card-title" style="margin-bottom: 2px;">📊 Structural Cost Disruption vs Conventional Paper</div>
        <table class="econ-table">
          <thead>
            <tr>
              <th>Metric</th>
              <th>Conventional Wood Pulp</th>
              <th>Limepaper (Mine-Mouth)</th>
            </tr>
          </thead>
          <tbody>
            <tr>
              <td><strong>Raw Material Cost / Tonne</strong></td>
              <td>₹42,000 – ₹73,000+</td>
              <td class="highlight-green">₹24,000 – ₹32,000 (~35% Cost Advantage)</td>
            </tr>
            <tr>
              <td><strong>Process Resource Impact</strong></td>
              <td>200T Water + 2.7T Timber</td>
              <td class="highlight-green">0 Litres Water + 0 Trees Felled</td>
            </tr>
            <tr>
              <td><strong>Feedstock Supply Security</strong></td>
              <td>Global wood pulp volatility</td>
              <td class="highlight-green">Abundant Rajasthan slurry (Zero inward freight)</td>
            </tr>
            <tr>
              <td><strong>Domestic Market White Space</strong></td>
              <td>Crowded wood pulp oligopoly</td>
              <td class="highlight-green">0 active domestic mine-mouth stone paper plants</td>
            </tr>
          </tbody>
        </table>
      </div>

      <div class="card" style="padding: 9px 12px;">
        <div class="card-title" style="margin-bottom: 4px;">🚀 Physical Validation & Milestones</div>
        <ul class="card-list" style="font-size: 9.5px; line-height: 1.38;">
          <li><strong>300 GSM Substrate Tested:</strong> Hand-tested imported stone paper samples; validated water impermeability, fold endurance & printability.</li>
          <li><strong>Formulation & Vendor Diligence:</strong> Evaluated specialized twin-screw extrusion specs & mineral micronization suppliers in Kishangarh.</li>
          <li><strong>Commercial Pipeline:</strong> Building anchor pipeline with packaging converters & sustainable FMCG brands for advance LOIs.</li>
        </ul>
      </div>
    </div>
  </div>

  <!-- TEAM & FUNDING ASK -->
  <div>
    <div class="sec-heading">Leadership Team & Investor Ask</div>
    <div class="grid-bottom">
      <div>
        <div class="team-grid">
          <div class="team-member">
            <div class="team-name">Raghav Agarwal</div>
            <div class="team-role">Co-Founder • Product & Diligence</div>
            <div class="team-bio">Leads product engineering, vendor technical diligence, global manufacturer benchmarks, and B2B converter partnerships.</div>
          </div>
          <div class="team-member">
            <div class="team-name">Navya Mathur</div>
            <div class="team-role">Co-Founder • Brand & ESG</div>
            <div class="team-bio">Drives circular-economy positioning, sustainable corporate brand outreach, ESG compliance, and customer acquisition.</div>
          </div>
          <div class="team-member">
            <div class="team-name">Sanjay Agarwal</div>
            <div class="team-role">Co-Founder • Factory Ops Mentor</div>
            <div class="team-bio">~4 years hands-on corrugated & carton factory operations; machine maintenance, shopfloor workflows, and vendor coordination.</div>
          </div>
        </div>
      </div>

      <div class="ask-box">
        <div class="ask-title">
          <span>Target Pre-Seed Ask</span>
          <span class="ask-amount">₹25L – ₹50L</span>
        </div>
        <ul class="ask-list">
          <li><strong>Converting Machine Tooling (45%):</strong> Reverse-engineer die-cutting, scoring & glue bonding on domestic Indian packaging lines.</li>
          <li><strong>Enterprise Sampling & LOIs (30%):</strong> Distribute sample kits to 30+ enterprise packaging buyers to lock advance supply contracts.</li>
          <li><strong>Pilot Plant Engineering (25%):</strong> Finalize Kishangarh Stage-1 twin-screw extruder layout and slurry washing/drying specs.</li>
        </ul>
      </div>
    </div>
  </div>

  <!-- FOOTER -->
  <div class="footer">
    <div><strong>Limepaper Technologies</strong> • Pushkar & Kishangarh, Rajasthan, India</div>
    <div class="contact-links">
      <span>🌐 <a href="https://limepaper.in">limepaper.in</a></span>
      <span>✉️ <a href="mailto:raghav@limepaper.in">raghav@limepaper.in</a></span>
      <span>📞 +91 9664331774</span>
      <span style="color: var(--rust); font-weight: 700;">Startup Nivesh 3.0 Applicant</span>
    </div>
  </div>

</body>
</html>
"""

html_path = HERE / "one_pager.html"
with open(html_path, "w", encoding="utf-8") as f:
    f.write(html_content)

print(f"Generated HTML: {html_path}")

pdf_path = HERE / "Limepaper_One_Pager.pdf"
root_pdf_path = ROOT / "Limepaper_One_Pager.pdf"

with sync_playwright() as p:
    try:
        browser = p.chromium.launch()
    except Exception:
        fallback = Path.home() / "Library/Caches/ms-playwright/chromium-1234/chrome-mac-arm64/Google Chrome for Testing.app/Contents/MacOS/Google Chrome for Testing"
        browser = p.chromium.launch(executable_path=str(fallback))
    
    page = browser.new_page()
    page.goto(html_path.resolve().as_uri(), wait_until="networkidle")
    
    # Render A4 Portrait PDF
    page.pdf(
        path=str(pdf_path),
        format="A4",
        print_background=True,
        margin={"top": "0", "bottom": "0", "left": "0", "right": "0"}
    )
    # Also save to root
    page.pdf(
        path=str(root_pdf_path),
        format="A4",
        print_background=True,
        margin={"top": "0", "bottom": "0", "left": "0", "right": "0"}
    )
    
    # Take full-page preview screenshot
    page.screenshot(path=str(HERE / "one_pager_preview.png"), full_page=True)
    browser.close()

print(f"Rendered PDF to: {pdf_path}")
print(f"Rendered PDF to root: {root_pdf_path}")
