"""Render Limepaper Startup Progress Report (2 pages A4) for JIC Incubation Week 2026 via Playwright."""
import base64
from pathlib import Path
from playwright.sync_api import sync_playwright

HERE = Path(__file__).parent
ROOT = HERE

def img_to_base64(path):
    if not path.exists():
        return ""
    with open(path, "rb") as f:
        data = f.read()
    ext = path.suffix.lower().replace(".", "")
    if ext == "jpg":
        ext = "jpeg"
    return f"data:image/{ext};base64,{base64.b64encode(data).decode('utf-8')}"

logo_b64 = img_to_base64(ROOT / "logo with name.png")
carton_b64 = img_to_base64(ROOT / "docs/images/skus/carton-mono.png")
mailer_b64 = img_to_base64(ROOT / "docs/images/skus/mailer.png")
bag_b64 = img_to_base64(ROOT / "docs/images/skus/bag-carry-premium.png")
sheet_b64 = img_to_base64(ROOT / "docs/images/skus/sheet-stock.png")

html_content = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>Limepaper — Startup Progress Assessment 2026 (JIC)</title>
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
    margin: 0;
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif;
    color: #1F2937;
    background: #FAF7F2;
    -webkit-font-smoothing: antialiased;
  }}
  .page {{
    width: 210mm;
    height: 297mm;
    max-height: 297mm;
    padding: 12mm 15mm 11mm 15mm;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    page-break-after: always;
    overflow: hidden;
    position: relative;
    background: #FAF7F2;
  }}
  .page:last-child {{
    page-break-after: avoid;
  }}

  :root {{
    --rust: #B5623A;
    --rust-dark: #8C4320;
    --rust-light: #FDF5F2;
    --rust-border: #F0D5C9;
    --green: #1F7A38;
    --green-bg: #F4FBF6;
    --green-border: #B7EB8F;
    --slate: #4B5563;
    --slate-light: #6B7280;
    --paper: #FAF7F2;
    --card-bg: #FFFFFF;
    --border: #E2DBD0;
    --border-dark: #CFC5B8;
  }}

  /* HEADER */
  .header {{
    display: flex;
    justify-content: space-between;
    align-items: center;
    border-bottom: 2.5px solid var(--rust);
    padding-bottom: 8px;
  }}
  .logo-box {{
    display: flex;
    align-items: center;
    gap: 10px;
  }}
  .logo-img {{
    height: 38px;
    object-fit: contain;
  }}
  .header-meta {{
    text-align: right;
  }}
  .doc-title {{
    font-size: 14px;
    font-weight: 800;
    color: #111827;
    text-transform: uppercase;
    letter-spacing: 0.04em;
  }}
  .doc-subtitle {{
    font-size: 11px;
    color: var(--rust);
    font-weight: 700;
    margin-top: 1px;
  }}
  .meta-pills {{
    display: flex;
    gap: 5px;
    justify-content: flex-end;
    margin-top: 4px;
  }}
  .pill {{
    font-size: 9px;
    font-weight: 700;
    padding: 2px 7px;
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

  /* METRICS STRIP */
  .metrics-strip {{
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    background: var(--card-bg);
    border: 1px solid var(--border);
    border-radius: 7px;
    padding: 7px 10px;
    margin-top: 7px;
    box-shadow: 0 1px 2px rgba(0,0,0,0.02);
  }}
  .metric-item {{
    text-align: center;
    border-right: 1px solid var(--border);
    padding: 0 6px;
  }}
  .metric-item:last-child {{
    border-right: none;
  }}
  .metric-val {{
    font-size: 17px;
    font-weight: 800;
    color: var(--rust);
    line-height: 1.1;
  }}
  .metric-lbl {{
    font-size: 9px;
    font-weight: 600;
    color: var(--slate);
    text-transform: uppercase;
    letter-spacing: 0.03em;
    margin-top: 1px;
  }}

  /* SECTION & CARDS */
  .section {{
    margin-top: 8px;
  }}
  .section-title {{
    font-size: 11.5px;
    font-weight: 800;
    color: #111827;
    text-transform: uppercase;
    letter-spacing: 0.05em;
    display: flex;
    align-items: center;
    gap: 6px;
    margin-bottom: 5px;
  }}
  .section-title::before {{
    content: "";
    display: inline-block;
    width: 7px;
    height: 7px;
    background: var(--rust);
    border-radius: 2px;
  }}

  .grid-2 {{
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 8px;
  }}
  .grid-3 {{
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 8px;
  }}
  .grid-4 {{
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 6px;
  }}

  .card {{
    background: var(--card-bg);
    border: 1px solid var(--border);
    border-radius: 7px;
    padding: 8px 10px;
    box-shadow: 0 1px 2px rgba(0,0,0,0.02);
  }}
  .card-rust {{
    background: #FFFDFB;
    border-left: 3px solid var(--rust);
  }}
  .card-green {{
    background: #FAFCFA;
    border-left: 3px solid var(--green);
  }}
  .card-h {{
    font-size: 10.5px;
    font-weight: 700;
    color: var(--rust);
    margin-bottom: 3px;
    display: flex;
    justify-content: space-between;
    align-items: center;
  }}
  .card-h-green {{
    color: var(--green);
  }}
  .card-p {{
    font-size: 9.5px;
    line-height: 1.38;
    color: #374151;
  }}
  .card-ul {{
    list-style: none;
    padding-left: 0;
  }}
  .card-ul li {{
    font-size: 9.2px;
    line-height: 1.36;
    color: #374151;
    position: relative;
    padding-left: 11px;
    margin-bottom: 2px;
  }}
  .card-ul li::before {{
    content: "•";
    position: absolute;
    left: 2px;
    color: var(--rust);
    font-weight: bold;
  }}

  /* SKU STRIP */
  .sku-card {{
    background: #FFFFFF;
    border: 1px solid var(--border);
    border-radius: 6px;
    padding: 5px;
    text-align: center;
  }}
  .sku-img {{
    height: 48px;
    width: 100%;
    object-fit: contain;
    margin-bottom: 3px;
  }}
  .sku-title {{
    font-size: 8.8px;
    font-weight: 700;
    color: #111827;
  }}
  .sku-spec {{
    font-size: 7.8px;
    color: var(--slate);
  }}

  /* TABLE */
  .prog-table {{
    width: 100%;
    border-collapse: collapse;
    background: #FFFFFF;
    border: 1px solid var(--border);
    border-radius: 6px;
    overflow: hidden;
    font-size: 9px;
  }}
  .prog-table th {{
    background: #F4EFE6;
    color: #111827;
    font-weight: 700;
    text-align: left;
    padding: 5px 8px;
    font-size: 8.5px;
    text-transform: uppercase;
    letter-spacing: 0.03em;
    border-bottom: 1px solid var(--border-dark);
  }}
  .prog-table td {{
    padding: 5px 8px;
    border-bottom: 1px solid var(--border);
    line-height: 1.3;
    color: #374151;
    vertical-align: top;
  }}
  .prog-table tr:last-child td {{
    border-bottom: none;
  }}

  /* FOOTER */
  .footer {{
    border-top: 1px solid var(--border-dark);
    padding-top: 6px;
    display: flex;
    justify-content: space-between;
    align-items: center;
    font-size: 8.5px;
    color: var(--slate-light);
  }}
  .footer-links a {{
    color: var(--rust);
    text-decoration: none;
    font-weight: 600;
    margin-left: 8px;
  }}
  .bold {{
    font-weight: 700;
    color: #111827;
  }}
  .tag-status {{
    display: inline-block;
    padding: 1px 5px;
    border-radius: 3px;
    font-size: 7.8px;
    font-weight: 700;
    text-transform: uppercase;
  }}
  .st-done {{ background: var(--green-bg); color: var(--green); border: 1px solid var(--green-border); }}
  .st-prog {{ background: #FEF3C7; color: #B45309; border: 1px solid #FCD34D; }}
  .st-gate {{ background: var(--rust-light); color: var(--rust); border: 1px solid var(--rust-border); }}
</style>
</head>
<body>

<!-- ================= PAGE 1 ================= -->
<div class="page">
  <div>
    <!-- Header -->
    <div class="header">
      <div class="logo-box">
        <img src="{logo_b64}" class="logo-img" alt="Limepaper">
      </div>
      <div class="header-meta">
        <div class="doc-title">JIC Startup Progress Assessment 2026</div>
        <div class="doc-subtitle">Incubation Week Preparation • Progress Report</div>
        <div class="meta-pills">
          <span class="pill pill-rust">Track: Clean & Green Tech</span>
          <span class="pill">Team ID: KT-2450</span>
          <span class="pill pill-green">Stage: Substrate Validated / Pilot Toll Prep</span>
        </div>
      </div>
    </div>

    <!-- Metrics Strip -->
    <div class="metrics-strip">
      <div class="metric-item">
        <div class="metric-val">10M+ T</div>
        <div class="metric-lbl">Slurry Feedstock Access</div>
      </div>
      <div class="metric-item">
        <div class="metric-val">100%</div>
        <div class="metric-lbl">Tree-Free & Water-Free</div>
      </div>
      <div class="metric-item">
        <div class="metric-val">50+</div>
        <div class="metric-lbl">Converters / B2B Reached</div>
      </div>
      <div class="metric-item">
        <div class="metric-val">4 Target SKUs</div>
        <div class="metric-lbl">Cartons, Mailers, Bags, Notes</div>
      </div>
    </div>

    <!-- SECTION 1: Executive Summary, Problem & Solution -->
    <div class="section">
      <div class="section-title">1. Original Problem Statement & Proposed Solution</div>
      <div class="grid-2">
        <div class="card card-rust">
          <div class="card-h">The Dual Ecological & Cost Crisis</div>
          <ul class="card-ul">
            <li><span class="bold">10M+ Tonnes Toxic Marble Slurry:</span> Rajasthan (Kishangarh & Rajsamand) dumps a slurry truck every 10 min, leaching toxic alkalinity into groundwater and degrading soils (flagged by CPCB & NGT). Processors face mounting disposal liabilities.</li>
            <li><span class="bold">Pulp Paper & Plastic Impasse:</span> Virgin pulp paper consumes ~200 tonnes of water and ~2,900 kWh/t with toxic bleaching, while wood pulp prices rose +88%. Concurrently, strict Plastic Waste Management (PWM) rules penalize single-use plastics.</li>
          </ul>
        </div>
        <div class="card card-green">
          <div class="card-h card-h-green">The Limepaper Solution & Mineral Innovation</div>
          <ul class="card-ul">
            <li><span class="bold">Circular Formulation:</span> ≈80% micronized marble slurry (6–10µm CaCO₃) + ≈18% recyclable HDPE resin + ≈2% coupling agents, compounded at 160–180°C.</li>
            <li><span class="bold">Unmatched Material Properties:</span> 100% water-free production (zero effluent/ETP), natively 100% waterproof, tear-resistant, insect-proof, food-contact safe, and recyclable under standard HDPE Category 2 streams.</li>
            <li><span class="bold">Disruptive Economics:</span> Feedstock acquired at near-zero logistics cost from quarry dumping yards vs ₹42k–73k/t conventional virgin pulp.</li>
          </ul>
        </div>
      </div>
    </div>

    <!-- Target SKUs Strip -->
    <div class="section">
      <div class="section-title">Target Product Applications (Converted Packaging Focus)</div>
      <div class="grid-4">
        <div class="sku-card">
          <img src="{carton_b64}" class="sku-img" alt="Carton">
          <div class="sku-title">Rigid & Mono Cartons</div>
          <div class="sku-spec">250–350 GSM • Cosmetics, Pharma</div>
        </div>
        <div class="sku-card">
          <img src="{mailer_b64}" class="sku-img" alt="Mailer">
          <div class="sku-title">Waterproof Courier Mailers</div>
          <div class="sku-spec">120–160 GSM • E-Commerce Logistics</div>
        </div>
        <div class="sku-card">
          <img src="{bag_b64}" class="sku-img" alt="Bag">
          <div class="sku-title">Luxury Carry Bags</div>
          <div class="sku-spec">180–240 GSM • High-Tensile Boutique</div>
        </div>
        <div class="sku-card">
          <img src="{sheet_b64}" class="sku-img" alt="Sheet">
          <div class="sku-title">Substrate Rolls & Stationery</div>
          <div class="sku-spec">100–400 GSM • B2B Sheets & Notebooks</div>
        </div>
      </div>
    </div>

    <!-- SECTION 2: Work Completed Since Pitching Round -->
    <div class="section">
      <div class="section-title">2. Work Completed Since the Pitching Round</div>
      <table class="prog-table">
        <thead>
          <tr>
            <th style="width: 20%;">Milestone Area</th>
            <th style="width: 58%;">Action Taken & Tangible Work Delivered</th>
            <th style="width: 22%;">Validation / Status</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td><span class="bold">Strategic Risk Diligence ("Roast Room")</span></td>
            <td>Convened an intensive 9-advisor multi-round strategic diligence council on Nov 4, 2026. Stress-tested the original ₹1.5 Cr debt-financed plant model. Established an empirical 3-stage validation gate to de-risk family capital and prevent premature capex lock-in.</td>
            <td><span class="tag-status st-done">Framework Adopted</span><br><span style="font-size:7.5px;color:var(--slate);">Gated Toll Strategy</span></td>
          </tr>
          <tr>
            <td><span class="bold">B2B Outbound Outreach</span></td>
            <td>Executed direct institutional and commercial outreach across 50+ enterprise packaging converters, paper mills, stationery majors (TCPL, Uflex, Cosmo First, Navneet, Parksons, ITC Classmate), and sustainability venture funds (Omnivore, Navam, Better Capital).</td>
            <td><span class="tag-status st-done">50+ Accounts Reached</span><br><span style="font-size:7.5px;color:var(--slate);">Direct Feedback Logged</span></td>
          </tr>
          <tr>
            <td><span class="bold">Physical Substrate Hands-On Testing</span></td>
            <td>Acquired and mechanically evaluated 300 GSM mineral substrate samples. Conducted physical water immersion, tear endurance, folding crease, and surface writeability testing; verified zero water uptake and high dimensional stability.</td>
            <td><span class="tag-status st-done">300 GSM Validated</span><br><span style="font-size:7.5px;color:var(--slate);">Zero Water Absorption</span></td>
          </tr>
          <tr>
            <td><span class="bold">Product Specs & SKU Standardization</span></td>
            <td>Engineered complete technical specification sheets across 4 core commercial categories (cartons, mailers, bags, stationery) including GSM ranges, density (1.2–1.3 g/cm³), tensile yield, and converting parameters.</td>
            <td><span class="tag-status st-done">Specs Published</span><br><span style="font-size:7.5px;color:var(--slate);">limepaper.in/sku.html</span></td>
          </tr>
          <tr>
            <td><span class="bold">Prior-Art & IP Landscape Diligence</span></td>
            <td>Surveyed global stone paper patent filings (Taiwan Lung Meng, CN102673061A, US5364610) and authored a provisional patent draft focused on ambient marble slurry de-watering, surface silane coupling, and calcium carbonate loading.</td>
            <td><span class="tag-status st-prog">IP Draft Prepared</span><br><span style="font-size:7.5px;color:var(--slate);">Provisional Ready</span></td>
          </tr>
          <tr>
            <td><span class="bold">Team Operations & Floor Mentorship</span></td>
            <td>Formally onboarded Sanjay Agarwal (~4 years hands-on packaging and corrugated carton factory floor experience) to oversee press calibrations and machinery audits; recruited HR executive support.</td>
            <td><span class="tag-status st-done">Floor Mentorship</span><br><span style="font-size:7.5px;color:var(--slate);">Operations Backing</span></td>
          </tr>
        </tbody>
      </table>
    </div>
  </div>

  <!-- Page 1 Footer -->
  <div class="footer">
    <div>Limepaper • JIC Incubation Week Progress Assessment 2026</div>
    <div class="footer-links">
      <span>Portal: <a href="https://limepaper.in">limepaper.in</a></span>
      <span>Pitch Video: <a href="https://youtu.be/e3rrPgLLOU0">youtu.be/e3rrPgLLOU0</a></span>
    </div>
    <div>Page 1 of 2</div>
  </div>
</div>

<!-- ================= PAGE 2 ================= -->
<div class="page">
  <div>
    <!-- Header -->
    <div class="header">
      <div class="logo-box">
        <img src="{logo_b64}" class="logo-img" alt="Limepaper">
      </div>
      <div class="header-meta">
        <div class="doc-title">JIC Startup Progress Assessment 2026</div>
        <div class="doc-subtitle">Customer Validation, Product Roadmap & Support Requirements</div>
        <div class="meta-pills">
          <span class="pill pill-rust">Founder: Raghav Agarwal</span>
          <span class="pill">Contact: +91 9664331774</span>
          <span class="pill pill-green">Pushkar & Kishangarh, Rajasthan</span>
        </div>
      </div>
    </div>

    <!-- SECTION 3: Customer Research & Validation Learnings -->
    <div class="section">
      <div class="section-title">3. Customer Research & Key Market Learnings</div>
      <div class="grid-2">
        <div class="card card-rust">
          <div class="card-h">What 50+ Converter & Buyer Interactions Revealed</div>
          <ul class="card-ul">
            <li><span class="bold">Touch-and-Feel is Mandatory:</span> Packaging procurement heads and press managers cannot evaluate stone paper digitally. Physical converted samples (folded boxes, creased bags) are strictly required before initiating vendor onboarding.</li>
            <li><span class="bold">The Non-Binding "LOI Trap":</span> Letters of Intent (LOIs) are easily promised by converters but carry zero financial commitment. Real commercial validation requires paid trial batches (₹10k–50k) or tooling advance deposits.</li>
            <li><span class="bold">Press Mechanics & Ink Drying:</span> Converters raised technical questions on ink drying rates on non-porous mineral substrate. Calibrating UV-cured inks and optimizing surface corona treatment (38–42 dynes/cm) on Indian flexo/offset lines is essential.</li>
          </ul>
        </div>
        <div class="card card-green">
          <div class="card-h card-h-green">Target Economics & Dual Revenue Channels</div>
          <ul class="card-ul">
            <li><span class="bold">Channel 1: Wholesale B2B Substrate Rolls:</span> Supplying rolls to carton box makers and corrugators. Production cost: ₹24k–32k/tonne; Wholesale price: ₹50k–70k/tonne (~45–55% GM). Serves steady factory base-load.</li>
            <li><span class="bold">Channel 2: Converted Branded Goods (Focus):</span> Direct supply of finished cartons, e-commerce mailers, and luxury bags. Realized revenue: ₹1.2L–2.5L/tonne equivalent (~65–75% GM). High defensibility and brand lock-in.</li>
            <li><span class="bold">High-Margin Niches:</span> Refrigerated pharma packaging, luxury cosmetic rigid boxes, outdoor nursery tags, and waterproof boutique bags show immediate price tolerance.</li>
          </ul>
        </div>
      </div>
    </div>

    <!-- SECTION 4: Product Development Stage & Strategic Pivot -->
    <div class="section">
      <div class="section-title">4. Product Development Status & Strategic Pivot</div>
      <div class="card" style="margin-bottom: 7px;">
        <div class="card-h">Current Product Development Stage: Substrate Validated / Pilot Toll Extrusion Prep</div>
        <p class="card-p">
          We have completed baseline mechanical and barrier validation on physical 300 GSM stone paper substrate sheets (confirming zero water soak, tear resistance, and smooth chalk-finish texture). The next engineering milestone is executing a controlled <span class="bold">200–500 kg toll extrusion batch</span> using our Kishangarh marble slurry blend on a commercial twin-screw compounding line, followed by live scoring, creasing, and print trials on Indian converting presses.
        </p>
      </div>
      <div class="card card-rust">
        <div class="card-h">Strategic Pivot Since Pitching: From "Capex-First" to "Demand-First Toll Validation"</div>
        <p class="card-p">
          <span class="bold">Why We Changed:</span> Our initial pitching deck outlined commissioning a ₹1.5 Cr asset-backed extrusion plant upfront. Our Nov 2026 strategic review concluded that building an industrial plant before validating converted SKUs on Indian customer presses creates severe capex vulnerability.<br>
          <span class="bold">The De-risked Staged Roadmap:</span> Instead of pledging capital prematurely, we shifted to: <span class="bold">(1)</span> Toll-extruding test batches on existing third-party lines; <span class="bold">(2)</span> Converting test batches into finished sample kits (mailers, cartons, bags); <span class="bold">(3)</span> Handing physical samples to 25+ target converters; <span class="bold">(4)</span> Gating plant capex strictly on signed purchase orders with cash deposits (covering 40% break-even volume).
        </p>
      </div>
    </div>

    <!-- SECTION 5: Evidence of Progress & Verifiable Assets -->
    <div class="section">
      <div class="section-title">5. Evidence of Progress (Documentation & Verifiable Links)</div>
      <div class="grid-3">
        <div class="card">
          <div class="card-h">Live Digital Infrastructure</div>
          <p class="card-p">
            • Official Domain: <a href="https://limepaper.in" style="color:var(--rust);font-weight:700;">limepaper.in</a><br>
            • Public SKU Catalog: <a href="https://limepaper.in/sku.html" style="color:var(--rust);font-weight:700;">/sku.html</a><br>
            • Video Pitch & Showcase: <a href="https://youtu.be/e3rrPgLLOU0" style="color:var(--rust);font-weight:700;">youtu.be/e3rrPgLLOU0</a><br>
            • Complete Business Plan & One Pager
          </p>
        </div>
        <div class="card">
          <div class="card-h">Empirical Data & Outreach</div>
          <p class="card-p">
            • 50+ Targeted Enterprise B2B Logs<br>
            • Prior-Art Patent Landscape Report<br>
            • 9-Advisor "Roast Room" Verdict Report<br>
            • Kishangarh Quarry Sourcing Plan
          </p>
        </div>
        <div class="card">
          <div class="card-h">Physical & Team Assets</div>
          <p class="card-p">
            • 300 GSM Tested Substrate Sheets<br>
            • ~4 Yrs Packaging Factory Mentorship<br>
            • Standardized Converting Dies (Carton/Bag)<br>
            • Registered Office: Pushkar, 305022
          </p>
        </div>
      </div>
    </div>

    <!-- SECTION 6: Challenges & Incubation Week Objectives -->
    <div class="section">
      <div class="section-title">6. Current Challenges & Objectives for JIC Incubation Week</div>
      <div class="grid-2">
        <div class="card card-rust">
          <div class="card-h">Top 3 Challenges Currently Facing</div>
          <ul class="card-ul">
            <li><span class="bold">1. Toll Line Availability for High-Filler Blends:</span> Domestic toll extruders are often hesitant to run 80% mineral-filled formulations without technical oversight or minimum 5-tonne batch commitments.</li>
            <li><span class="bold">2. Securing Advance Paid Deposits:</span> Transitioning converter interest from verbal support to upfront cash tooling/pilot order deposits before full-scale commercial manufacturing exists.</li>
            <li><span class="bold">3. Testing & Certification Capital:</span> Funding certified third-party lab testing (tensile modulus, RoHS, FDA food-contact migration, biodegradability/recyclability) to satisfy tier-1 brand compliance.</li>
          </ul>
        </div>
        <div class="card card-green">
          <div class="card-h card-h-green">Specific Incubation Week Goals (How JIC Can Help)</div>
          <ul class="card-ul">
            <li><span class="bold">Polymer & Materials Mentorship:</span> Connect with polymer processing experts to fine-tune compounding temperatures (160–180°C) and coupling agent ratios for high-speed calendering.</li>
            <li><span class="bold">Converter Introductions in Rajasthan/Gujarat:</span> Facilitate direct meetings with industrial packaging converters, corrugators, and FMCG brands in JIC's partner network.</li>
            <li><span class="bold">Toll Agreement Structuring:</span> Guidance from incubation mentors on drafting contract manufacturing and IP-protected toll compounding agreements.</li>
            <li><span class="bold">Grant & Seed Roadmap:</span> Finalize milestone execution for non-dilutive clean-tech grants (JIC ₹2.5L grant, iStart Rajasthan, BIRAC/DST).</li>
          </ul>
        </div>
      </div>
    </div>
  </div>

  <!-- Page 2 Footer -->
  <div class="footer">
    <div>Founding Team: Raghav Agarwal (Product), Navya Mathur (Brand), Sanjay Agarwal (Operations)</div>
    <div class="footer-links">
      <span>Email: <a href="mailto:raghav@limepaper.in">raghav@limepaper.in</a></span>
      <span>Phone: +91 9664331774</span>
    </div>
    <div>Page 2 of 2</div>
  </div>
</div>

</body>
</html>
"""

report_html_path = HERE / "decks/progress_report.html"
with open(report_html_path, "w", encoding="utf-8") as f:
    f.write(html_content)

print(f"Written progress report HTML to {report_html_path}")

output_pdf_path = ROOT / "Limepaper_Startup_Progress_Report_JIC_2026.pdf"

with sync_playwright() as p:
    try:
        browser = p.chromium.launch()
    except Exception:
        fallback = Path.home() / "Library/Caches/ms-playwright/chromium-1255/chrome-mac-arm64/Google Chrome for Testing.app/Contents/MacOS/Google Chrome for Testing"
        browser = p.chromium.launch(executable_path=str(fallback))
    page = browser.new_page()
    page.goto(report_html_path.resolve().as_uri())
    page.pdf(
        path=str(output_pdf_path),
        format="A4",
        print_background=True,
        margin={"top": "0", "bottom": "0", "left": "0", "right": "0"},
    )
    browser.close()

print(f"Generated PDF successfully: {output_pdf_path} (Size: {output_pdf_path.stat().st_size / 1024:.1f} KB)")
