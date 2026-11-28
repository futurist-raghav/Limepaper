"""Render Limepaper 4-Page Minimalist Letterhead Proposal PDF via Playwright."""
import base64
from pathlib import Path
from playwright.sync_api import sync_playwright

HERE = Path(__file__).parent
ROOT = HERE.parent


def img_to_base64(path: Path) -> str:
    if not path.exists():
        return ""
    data = path.read_bytes()
    ext = path.suffix.lower().replace(".", "")
    if ext == "jpg":
        ext = "jpeg"
    return f"data:image/{ext};base64,{base64.b64encode(data).decode('utf-8')}"


logo_b64 = img_to_base64(ROOT / "logo with name.png")


def cont_header(tag: str) -> str:
    return f"""
    <div class="lh-top-min">
      <div class="lh-min-left">
        <img src="{logo_b64}" class="lh-min-logo" alt="Limepaper">
        <span class="sep">/</span>
        <span class="lh-min-doc">Import &amp; Distributor Validation Proposal</span>
      </div>
      <div class="lh-min-right">
        <span class="tag">{tag}</span>
      </div>
    </div>
    """


def footer(page_num: int) -> str:
    return f"""
    <div class="lh-foot">
      <span>Limepaper · Pushkar, Rajasthan 305022 · limepaper.in · raghav@limepaper.in · +91 9664331774</span>
      <span>Page {page_num} of 4</span>
    </div>
    """


html_content = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>Limepaper — China Product Import &amp; Investor Proposal</title>
<style>
  @page {{
    size: A4 portrait;
    margin: 0;
  }}
  :root {{
    --ink: #18181B;
    --body: #3F3F46;
    --muted: #71717A;
    --line: #E4E4E7;
    --line-strong: #D4D4D8;
    --tint: #FAFAFA;
    --accent: #9A4D2A;
    --accent-soft: #FDF8F6;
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
    font-family: -apple-system, BlinkMacSystemFont, "Inter", "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif;
    color: var(--ink);
    background: #FFFFFF;
    -webkit-font-smoothing: antialiased;
    font-size: 9.5px;
    line-height: 1.5;
  }}
  .page {{
    width: 210mm;
    height: 297mm;
    max-height: 297mm;
    padding: 15mm 17mm 13mm 17mm;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    page-break-after: always;
    overflow: hidden;
    background: #FFFFFF;
  }}
  .page:last-child {{
    page-break-after: avoid;
  }}
  .content {{
    display: flex;
    flex-direction: column;
    gap: 13px;
  }}

  /* MINIMALIST LETTERHEAD (PAGE 1) */
  .lh-p1 {{
    display: flex;
    justify-content: space-between;
    align-items: flex-end;
    padding-bottom: 10px;
    border-bottom: 1.5px solid var(--ink);
  }}
  .lh-p1 img {{
    height: 34px;
    width: auto;
    object-fit: contain;
  }}
  .lh-p1-right {{
    text-align: right;
    font-size: 8.3px;
    color: var(--muted);
    line-height: 1.45;
  }}
  .lh-p1-right strong {{
    color: var(--ink);
    font-size: 9px;
    font-weight: 600;
  }}

  /* MINIMALIST HEADER (PAGES 2-4) */
  .lh-top-min {{
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding-bottom: 8px;
    border-bottom: 1px solid var(--line-strong);
  }}
  .lh-min-left {{
    display: flex;
    align-items: center;
    gap: 8px;
  }}
  .lh-min-logo {{
    height: 20px;
    width: auto;
    object-fit: contain;
  }}
  .sep {{
    color: var(--line-strong);
    font-size: 11px;
  }}
  .lh-min-doc {{
    font-size: 8.5px;
    color: var(--muted);
    font-weight: 500;
    letter-spacing: 0.02em;
  }}
  .tag {{
    font-size: 8px;
    font-weight: 600;
    color: var(--accent);
    background: var(--accent-soft);
    border: 1px solid #EED9CF;
    padding: 2px 9px;
    border-radius: 3px;
    letter-spacing: 0.03em;
    text-transform: uppercase;
    white-space: nowrap;
  }}

  /* FOOTER */
  .lh-foot {{
    border-top: 1px solid var(--line);
    padding-top: 7px;
    display: flex;
    justify-content: space-between;
    font-size: 8px;
    color: var(--muted);
  }}

  /* TYPOGRAPHY */
  .title-block {{
    padding: 2px 0;
  }}
  .meta-line {{
    font-size: 8.3px;
    color: var(--muted);
    margin-bottom: 5px;
    letter-spacing: 0.02em;
  }}
  h1 {{
    font-size: 18px;
    font-weight: 700;
    color: var(--ink);
    letter-spacing: -0.02em;
    line-height: 1.25;
  }}
  .lead {{
    font-size: 9.5px;
    color: var(--body);
    margin-top: 5px;
    line-height: 1.5;
  }}
  h2 {{
    font-size: 11.5px;
    font-weight: 700;
    color: var(--ink);
    letter-spacing: -0.01em;
    padding-bottom: 4px;
    border-bottom: 1px solid var(--line);
    margin-bottom: 7px;
    display: flex;
    justify-content: space-between;
    align-items: baseline;
  }}
  h2 span {{
    font-size: 8.3px;
    font-weight: 500;
    color: var(--muted);
  }}
  h3 {{
    font-size: 9.5px;
    font-weight: 700;
    color: var(--ink);
    margin-bottom: 4px;
  }}
  ul.pts {{
    padding-left: 15px;
    color: var(--body);
    font-size: 9.1px;
    line-height: 1.55;
  }}
  ul.pts li {{
    margin-bottom: 3.5px;
  }}
  ul.pts li strong {{
    color: var(--ink);
  }}

  /* TABLES - CLEAN MINIMALIST */
  table {{
    width: 100%;
    border-collapse: collapse;
    font-size: 8.6px;
    line-height: 1.38;
  }}
  th {{
    text-align: left;
    font-size: 7.8px;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.05em;
    color: var(--muted);
    padding: 6px 7px;
    border-bottom: 1.5px solid var(--ink);
    background: #FFFFFF;
  }}
  td {{
    padding: 5.5px 7px;
    border-bottom: 1px solid var(--line);
    color: var(--body);
    vertical-align: top;
  }}
  td strong {{
    color: var(--ink);
    font-weight: 600;
  }}
  th.r, td.r {{ text-align: right; }}
  th.c, td.c {{ text-align: center; }}
  tr.tot td {{
    border-top: 1.5px solid var(--ink);
    border-bottom: 1.5px solid var(--ink);
    background: var(--tint);
    font-weight: 700;
    color: var(--ink);
    padding: 6.5px 7px;
  }}
  tr.subtot td {{
    background: var(--tint);
    font-weight: 600;
    color: var(--ink);
  }}

  /* LAYOUT BLOCKS */
  .grid-2 {{
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 14px;
  }}
  .grid-4 {{
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 10px;
  }}
  .stat {{
    border: 1px solid var(--line);
    border-radius: 4px;
    padding: 8px 10px;
    background: var(--tint);
  }}
  .stat .v {{
    font-size: 13.5px;
    font-weight: 700;
    color: var(--ink);
  }}
  .stat .v.acc {{
    color: var(--accent);
  }}
  .stat .l {{
    font-size: 7.8px;
    color: var(--muted);
    text-transform: uppercase;
    letter-spacing: 0.04em;
    margin-top: 2px;
  }}
  .box {{
    border: 1px solid var(--line);
    border-radius: 4px;
    padding: 10px 12px;
    background: #FFFFFF;
  }}
  .box.tint {{
    background: var(--tint);
  }}
  .box.accent {{
    background: var(--accent-soft);
    border-color: #EED9CF;
  }}
  .note {{
    font-size: 8.2px;
    color: var(--muted);
    line-height: 1.45;
  }}

  /* STEP FLOW (PAGE 4 JV) */
  .flow {{
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 10px;
  }}
  .step {{
    border: 1px solid var(--line);
    border-top: 2px solid var(--accent);
    border-radius: 4px;
    padding: 9px 10px;
    background: #FFFFFF;
  }}
  .step .num {{
    font-size: 7.5px;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.05em;
    color: var(--accent);
    margin-bottom: 3px;
  }}
  .step .st {{
    font-size: 9.3px;
    font-weight: 700;
    color: var(--ink);
    margin-bottom: 3px;
  }}
  .step p {{
    font-size: 8.2px;
    color: var(--body);
    line-height: 1.42;
  }}

  .sign-grid {{
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 12px;
    margin-top: 4px;
  }}
  .sign {{
    border-top: 1px solid var(--line-strong);
    padding-top: 6px;
    font-size: 8.2px;
    color: var(--body);
  }}
  .sign-space {{
    height: 24px;
  }}
</style>
</head>
<body>

<!-- ==================== PAGE 1: PACKING LIST ==================== -->
<div class="page">
  <div class="content">
    <div class="lh-p1">
      <img src="{logo_b64}" alt="Limepaper">
      <div class="lh-p1-right">
        <strong>Limepaper Ventures</strong> · Pushkar &amp; Kishangarh, Rajasthan<br>
        limepaper.in &nbsp;|&nbsp; raghav@limepaper.in &nbsp;|&nbsp; +91 9664331774<br>
        Ref: LP/INV/2026-11 &nbsp;|&nbsp; Date: 28 November 2026
      </div>
    </div>

    <div class="title-block">
      <div class="meta-line">PREPARED FOR: SEED / VALIDATION INVESTOR &nbsp;·&nbsp; TARGET: 50+ INDIAN DISTRIBUTORS</div>
      <h1>Stone-Paper Sample Import &amp; Market Validation Proposal</h1>
      <p class="lead">
        All listed items will be imported as <strong>ready-to-distribute products and press-ready stock</strong> from China to evaluate <strong>50+ Indian distributors and converters</strong> across six packaging verticals.
      </p>
    </div>

    <div class="grid-4">
      <div class="stat"><div class="v">50+ Buyers</div><div class="l">Target Distributors</div></div>
      <div class="stat"><div class="v">11 Line Items</div><div class="l">Ready Products + UV Unit</div></div>
      <div class="stat"><div class="v acc">₹3.98 Lakh</div><div class="l">Plan 1 (Online Direct)</div></div>
      <div class="stat"><div class="v acc">₹9.89 Lakh</div><div class="l">Plan 2 (Onsite + Trial)</div></div>
    </div>

    <div>
      <h2>Master Packing List, Quantities &amp; Expected Price Range <span>All products imported ready for India distribution</span></h2>
      <table>
        <thead>
          <tr>
            <th style="width:24%;">Product / Item</th>
            <th style="width:22%;">Specifications</th>
            <th style="width:18%;">Expected Qty (Plan A · ₹4L)</th>
            <th style="width:18%;">Expected Qty (Plan B · ₹10L)</th>
            <th class="r" style="width:18%;">Expected Price Range</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td><strong>Normal Paper Rolls</strong></td>
            <td>90/100, 144/150, 250/300 GSM (635 mm width, 3" core)</td>
            <td><strong>150 kg</strong> (3 rolls × 50 kg)</td>
            <td><strong>350 kg</strong> (7 rolls × 50 kg)</td>
            <td class="r">₹115–135/kg FOB<br><span class="note">(₹175–205/kg landed)</span></td>
          </tr>
          <tr>
            <td><strong>Press Sheets · 25" × 36"</strong></td>
            <td>250 GSM &amp; 300 GSM (RBD Double-Coated)</td>
            <td><strong>900 sheets</strong> (450 each)</td>
            <td><strong>2,000 sheets</strong> (1,000 each)</td>
            <td class="r">₹18–26 / sheet landed</td>
          </tr>
          <tr>
            <td><strong>Press Sheets · 28" × 40"</strong></td>
            <td>250 GSM &amp; 300 GSM (RBD Double-Coated)</td>
            <td><strong>900 sheets</strong> (450 each)</td>
            <td><strong>2,000 sheets</strong> (1,000 each)</td>
            <td class="r">₹22–32 / sheet landed</td>
          </tr>
          <tr>
            <td><strong>Press Sheets · 23" × 36"</strong></td>
            <td>90 GSM &amp; 100 GSM (RPD Double-Coated)</td>
            <td><strong>1,200 sheets</strong> (600 each)</td>
            <td><strong>3,000 sheets</strong> (1,500 each)</td>
            <td class="r">₹6–8 / sheet landed</td>
          </tr>
          <tr>
            <td><strong>Press Sheets · 25" × 36"</strong></td>
            <td>90 GSM &amp; 100 GSM (RPD Double-Coated)</td>
            <td><strong>1,200 sheets</strong> (600 each)</td>
            <td><strong>3,000 sheets</strong> (1,500 each)</td>
            <td class="r">₹7–9 / sheet landed</td>
          </tr>
          <tr>
            <td><strong>Pharma Mono-Cartons</strong></td>
            <td>Ready die-cut, creased &amp; printed tuck cartons</td>
            <td><strong>100 pcs</strong></td>
            <td><strong>220 pcs</strong></td>
            <td class="r">₹8–14 / pc landed</td>
          </tr>
          <tr>
            <td><strong>Hang Tags</strong></td>
            <td>Ready 300 GSM punched, eyeleted &amp; UV-printed</td>
            <td><strong>120 pcs</strong></td>
            <td><strong>250 pcs</strong></td>
            <td class="r">₹3–6 / pc landed</td>
          </tr>
          <tr>
            <td><strong>Folding Cartons</strong></td>
            <td>Ready cosmetic / FMCG straight &amp; reverse-tuck</td>
            <td><strong>100 pcs</strong></td>
            <td><strong>220 pcs</strong></td>
            <td class="r">₹10–18 / pc landed</td>
          </tr>
          <tr>
            <td><strong>Premium Carry Bags</strong></td>
            <td>Ready rope-handle boutique &amp; retail bags</td>
            <td><strong>70 pcs</strong></td>
            <td><strong>140 pcs</strong></td>
            <td class="r">₹25–45 / pc landed</td>
          </tr>
          <tr>
            <td><strong>Wallpaper</strong></td>
            <td>Ready UV-printed &amp; peel-and-stick mini-rolls/swatches</td>
            <td><strong>60 swatches + 4 rolls</strong></td>
            <td><strong>120 swatches + 10 rolls</strong></td>
            <td class="r">₹120–240 / roll landed</td>
          </tr>
          <tr>
            <td><strong>UV Printer + UV Ink</strong></td>
            <td>A3 UV Flatbed (TX800 in Plan A / XP600 in Plan B) + CMYK+W ink</td>
            <td><strong>1 unit + ink</strong> (Optional*)</td>
            <td><strong>1 unit + ink</strong> (Included)</td>
            <td class="r">₹85k–1.44L FOB<br><span class="note">(₹1.25–2.0L landed)</span></td>
          </tr>
          <tr class="tot">
            <td colspan="2">TOTAL IMPORT VOLUME</td>
            <td>4,200 sh + 150 kg rolls + 454 ready pcs + UV unit*</td>
            <td>10,000 sh + 350 kg rolls + 960 ready pcs + UV unit</td>
            <td class="r">Plan A: ₹3.98L<br>Plan B: ₹9.89L</td>
          </tr>
        </tbody>
      </table>
    </div>

    <div class="box tint">
      <h3>Key Sourcing Notes</h3>
      <ul class="pts">
        <li><strong>*Plan A UV Printer Trade-Off:</strong> Including the entry A3 TX800 UV Printer + Ink (~₹1.32L landed) inside ₹4L keeps sheets at 4,200 + 150 kg rolls. Skipping the printer in Plan A doubles stock to <strong>8,400 sheets + 250 kg rolls + 530 ready units</strong>.</li>
        <li><strong>Why UV Printer + Ink Matters:</strong> Allows in-house custom logo/artwork printing on blank stone-paper cartons, tags, bags, and sheets in Rajasthan for instant distributor demos without outsourcing press setup.</li>
        <li><strong>Distribution Split:</strong> Every 50+ distributor gets ready samples + evaluation sheets; top converting houses get 350–450 sheet batches for live press qualification.</li>
      </ul>
    </div>
  </div>
  {footer(1)}
</div>

<!-- ==================== PAGE 2: PLAN 1 ==================== -->
<div class="page">
  <div class="content">
    {cont_header("Plan 1 · ₹4 Lakh Budget")}

    <div class="title-block">
      <h1>Plan 1: Online Direct Sample Import (~₹4.00 Lakh)</h1>
      <p class="lead">Remote online sourcing from vetted Chinese factories with zero travel spend—focused on fast market entry and validating 50+ distributors within 45 days.</p>
    </div>

    <div class="grid-2">
      <div class="box">
        <h3>Operational Scope</h3>
        <ul class="pts">
          <li><strong>Zero Travel Cost:</strong> 100% online ordering via Alibaba Trade Assurance from shortlisted Shenzhen &amp; Guangzhou suppliers.</li>
          <li><strong>Dual Shipment Model:</strong> Air Express (5–7 days) for urgent ready product demos + Consolidated Sea LCL (25–30 days) for heavy sheets, rolls &amp; UV printer.</li>
          <li><strong>50+ Distributor Kits:</strong> 50 complete evaluation kits (ready cartons, tags, bags, wallpaper, roll swatches &amp; press sheets) + 3–4 full press trials.</li>
          <li><strong>In-House Custom Branding:</strong> Entry A3 TX800 UV Flatbed Printer + CMYK/White UV ink to print custom buyer logos on sample blanks.</li>
        </ul>
      </div>
      <div class="box tint">
        <h3>Remote Risk Safeguards</h3>
        <ul class="pts">
          <li><strong>30/70 Payment Rule:</strong> Pay 30% deposit via Trade Assurance; release 70% only after independent Pre-Shipment Inspection (PSI).</li>
          <li><strong>PSI Verification:</strong> Inspector checks GSM weight, thickness, corona surface energy (≥38 dynes), and printer test print video before shipping.</li>
          <li><strong>Compliance &amp; Packing:</strong> Valid IEC + GSTIN; declare composition (~80% CaCO₃ + 20% HDPE) cleanly; waterproof pallet wrapping + corner guards.</li>
          <li><strong>Ink Shipping Note:</strong> UV liquid ink shipped via special chemical sea-line / MSDS clearance alongside crated printer.</li>
        </ul>
      </div>
    </div>

    <div>
      <h2>Plan 1 Itemized Budget Breakdown <span>Planning FX: ₹90 / USD</span></h2>
      <table>
        <thead>
          <tr>
            <th style="width:30%;">Cost Head</th>
            <th style="width:52%;">Details &amp; Quantity Basis</th>
            <th class="r" style="width:18%;">Amount (INR)</th>
          </tr>
        </thead>
        <tbody>
          <tr><td><strong>Paper Sheets &amp; Rolls (FOB)</strong></td><td>4,200 press sheets (449.6 kg across 8 specs) + 150 kg rolls (3×50 kg) @ $1.45/kg</td><td class="r">₹78,253</td></tr>
          <tr><td><strong>Ready Converted Products (FOB)</strong></td><td>100 pharma cartons, 120 hang tags, 100 folding cartons, 70 bags, 60 wallpaper swatches + 4 rolls</td><td class="r">₹40,500</td></tr>
          <tr><td><strong>A3 TX800 UV Printer + Ink (FOB)</strong></td><td>Desktop A3 UV flatbed printer (CMYK+W) + starter UV ink set + RIP software ($1,050)</td><td class="r">₹94,500</td></tr>
          <tr><td><strong>LCL Ocean Freight + Air Express</strong></td><td>~1.5 CBM sea freight + crated printer handling + express air seed parcel + insurance</td><td class="r">₹27,400</td></tr>
          <tr><td><strong>Customs Duty, SWS &amp; 18% IGST</strong></td><td>Blended ~30% customs + IGST on ₹2,40,653 CIF (approx. ₹43k IGST creditable via GSTIN)</td><td class="r">₹72,196</td></tr>
          <tr><td><strong>Nhava Sheva Port, CHA &amp; Inland</strong></td><td>CFS deconsolidation, Delivery Order, CHA clearance, and pallet transport to Rajasthan</td><td class="r">₹35,000</td></tr>
          <tr><td><strong>Remote Third-Party Inspection (PSI)</strong></td><td>Independent China inspection of sheets, ready products &amp; printer before final payment</td><td class="r">₹15,000</td></tr>
          <tr><td><strong>50+ Distributor Kits &amp; Courier</strong></td><td>Packaging boxes + pan-India courier dispatch to 50+ distributors/converters</td><td class="r">₹20,000</td></tr>
          <tr><td><strong>Contingency Buffer</strong></td><td>FX movement, customs examination, or urgent local consumables</td><td class="r">₹15,000</td></tr>
          <tr class="tot"><td colspan="2">PLAN 1 TOTAL BUDGET &nbsp;<span style="font-weight:400;color:var(--muted);">(Net effective spend post-IGST credit: ~₹3.54 Lakh)</span></td><td class="r">₹3,97,849</td></tr>
        </tbody>
      </table>
    </div>

    <div>
      <h2>Plan 1 Execution Timeline (6 Weeks)</h2>
      <div class="flow">
        <div class="step"><div class="num">Week 1</div><div class="st">RFQ &amp; Orders</div><p>Confirm specs &amp; Trade Assurance orders; pay 30% deposit for ready kits, sheets &amp; UV unit.</p></div>
        <div class="step"><div class="num">Week 2</div><div class="st">Air Seed Launch</div><p>Receive fast-start ready samples by air; begin outreach to first 20 regional distributors.</p></div>
        <div class="step"><div class="num">Week 3</div><div class="st">PSI &amp; Dispatch</div><p>Independent PSI approves lot &amp; printer test; pay 70% balance; LCL container sails.</p></div>
        <div class="step"><div class="num">Weeks 4–6</div><div class="st">India Rollout</div><p>Clear Nhava Sheva; distribute 50+ kits; print custom samples &amp; collect LOIs/pilot orders.</p></div>
      </div>
    </div>
  </div>
  {footer(2)}
</div>

<!-- ==================== PAGE 3: PLAN 2 ==================== -->
<div class="page">
  <div class="content">
    {cont_header("Plan 2 · ₹10 Lakh Budget")}

    <div class="title-block">
      <h1>Plan 2: Offline Onsite China Visit + Trial Import (~₹10.00 Lakh)</h1>
      <p class="lead">2-founder factory audit across 5 Chinese manufacturers + 2.4x larger split-factory inventory + commercial-grade XP600 UV printer to lock in supply and close paid Indian pilots.</p>
    </div>

    <div class="grid-2">
      <div class="box">
        <h3>Why Onsite Visit Adds Value</h3>
        <ul class="pts">
          <li><strong>Verify Real Manufacturers:</strong> Eliminate trading middlemen by inspecting live compounding, extrusion, coating &amp; converting floors in person.</li>
          <li><strong>Lock Primary + Backup Mills:</strong> Split the 1.4-tonne trial order across the top 2 audited factories (Guangdong + Zhejiang) at lower factory-direct FOB rates.</li>
          <li><strong>Immediate Hand-Carried Kits:</strong> Carry back ready-made mono-cartons, hang tags, bags &amp; wallpaper rolls in checked luggage for Day-1 Indian buyer demos.</li>
        </ul>
      </div>
      <div class="box tint">
        <h3>Higher Commercial Firepower</h3>
        <ul class="pts">
          <li><strong>10,000 Press Sheets + 350 kg Rolls:</strong> Supports 65+ distributor kits plus <strong>10–14 full live offset/converting press trials</strong> (350–450 sheets each).</li>
          <li><strong>960+ Ready Products:</strong> Double the ready-to-distribute pharma cartons, hang tags, folding cartons, bags &amp; wallpaper samples.</li>
          <li><strong>XP600 UV Printer + Varnish:</strong> Higher-resolution XP600 head with CMYK + White + Gloss Varnish for luxury embossed packaging prototypes.</li>
        </ul>
      </div>
    </div>

    <div>
      <h2>7-Night / 8-Day China Factory Audit Route <span>2 Founders · Guangdong &amp; Zhejiang</span></h2>
      <table>
        <thead>
          <tr><th style="width:12%;">Days</th><th style="width:22%;">Location</th><th style="width:44%;">Target Factories &amp; Activities</th><th style="width:22%;">Outcome</th></tr>
        </thead>
        <tbody>
          <tr><td><strong>Day 0–1</strong></td><td>Shenzhen, GD</td><td>Arrive SZX; audit <strong>Shenzhen Stone Paper Enterprise</strong> &amp; <strong>China Stone Paper</strong></td><td>Inspect extrusion &amp; ready cartons/bags</td></tr>
          <tr><td><strong>Day 2</strong></td><td>Dongguan, GD</td><td>Audit <strong>Dongguan Xiaolong Packaging</strong>; live UV-offset &amp; crease test at print shop</td><td>Verify ink curing &amp; fold crack resistance</td></tr>
          <tr><td><strong>Day 3</strong></td><td>Guangzhou, GD</td><td>Audit <strong>Guangzhou BMPaper</strong> + UV printer vendor demo &amp; print hub visit</td><td>Verify custom sheet cuts &amp; XP600 printer</td></tr>
          <tr><td><strong>Day 4–5</strong></td><td>Yuyao / Ningbo, ZJ</td><td>Travel to Zhejiang; audit <strong>Yuyao Junhong</strong> moisture-proof paper &amp; bag lines</td><td>Score northern backup supplier</td></tr>
          <tr><td><strong>Day 6–7</strong></td><td>Port → Return India</td><td>Sign split POs (30% deposit); book LCL forwarder; pack ready samples in baggage</td><td>Fly home ready for immediate demos</td></tr>
        </tbody>
      </table>
    </div>

    <div>
      <h2>Plan 2 Itemized Budget Breakdown <span>Trip (₹3.10L) + Split Import &amp; Rollout (₹6.79L)</span></h2>
      <div class="grid-2">
        <table>
          <thead><tr><th>A. China Onsite Visit (2 Pax, 8D/7N)</th><th class="r">INR</th></tr></thead>
          <tbody>
            <tr><td>Return flights India ↔ Shenzhen (2 pax)</td><td class="r">₹1,10,000</td></tr>
            <tr><td>China M business visas, invites &amp; insurance</td><td class="r">₹20,000</td></tr>
            <tr><td>Business hotels (7 nights across 4 cities)</td><td class="r">₹42,000</td></tr>
            <tr><td>China domestic rail/flight, Didi &amp; metro</td><td class="r">₹33,000</td></tr>
            <tr><td>Meals, eSIM/VPN &amp; daily incidentals</td><td class="r">₹28,000</td></tr>
            <tr><td>Bilingual technical interpreter (6 days)</td><td class="r">₹42,000</td></tr>
            <tr><td>Onsite press trials &amp; extra sample buys</td><td class="r">₹35,000</td></tr>
            <tr class="subtot"><td>Subtotal — China Visit</td><td class="r">₹3,10,000</td></tr>
          </tbody>
        </table>
        <table>
          <thead><tr><th>B. Split Import, UV Unit &amp; India Rollout</th><th class="r">INR</th></tr></thead>
          <tbody>
            <tr><td>10,000 sheets (1,026 kg) + 350 kg rolls @ $1.30/kg</td><td class="r">₹1,60,969</td></tr>
            <tr><td>960+ ready converted products (all 5 SKUs, $950)</td><td class="r">₹85,500</td></tr>
            <tr><td>A3 XP600 UV Printer + CMYK/W/V Ink ($1,600)</td><td class="r">₹1,44,000</td></tr>
            <tr><td>LCL Ocean (~2.5 CBM) + origin + insurance</td><td class="r">₹37,400</td></tr>
            <tr><td>Customs BCD + SWS + 18% IGST (~30% on CIF)</td><td class="r">₹1,28,361</td></tr>
            <tr><td>Nhava Sheva CFS, CHA &amp; transport to Rajasthan</td><td class="r">₹48,000</td></tr>
            <tr><td>Third-party PSI (2 factories) + India kits/courier + cont.</td><td class="r">₹75,000</td></tr>
            <tr class="subtot"><td>Subtotal — Import &amp; Validation</td><td class="r">₹6,79,230</td></tr>
            <tr class="tot"><td>PLAN 2 TOTAL (Net post-IGST: ~₹9.08L)</td><td class="r">₹9,89,230</td></tr>
          </tbody>
        </table>
      </div>
    </div>
  </div>
  {footer(3)}
</div>

<!-- ==================== PAGE 4: INVESTOR EQUITY & EXIT ==================== -->
<div class="page">
  <div class="content">
    {cont_header("Investor Equity, JV Dilution & Exit")}

    <div class="title-block">
      <h1>Investor Offer: 10% Equity &amp; Joint Venture Exit Path</h1>
      <p class="lead">Designed to give our early validation investor clean ownership today, zero factory capex risk during market testing, and a structured liquidity event when we partner with an established industry player.</p>
    </div>

    <div class="grid-2">
      <div class="box accent">
        <h3>What the Investor Receives Today</h3>
        <ul class="pts">
          <li><strong>10% Equity Ownership:</strong> Direct 10% equity stake in the Limepaper operating/validation entity against this testing-phase capital.</li>
          <li><strong>Tangible Asset &amp; Inventory Backing:</strong> Funds go directly into saleable stone-paper stock, ready samples, and UV printing hardware—not salaries or sunk rent.</li>
          <li><strong>Full Transparency:</strong> Monthly distributor pipeline tracking, sample feedback logs across 50+ accounts, and milestone-gated spend control.</li>
        </ul>
      </div>
      <div class="box">
        <h3>Why This De-Risks Your Capital</h3>
        <ul class="pts">
          <li><strong>Zero Premature Plant Risk:</strong> We prove Indian buyer demand and pricing power with imported ready products before building domestic extrusion capacity.</li>
          <li><strong>Staged Release Option:</strong> Start with <strong>₹4 Lakh (Plan 1)</strong> to validate 50+ buyers, or deploy <strong>₹10 Lakh (Plan 2)</strong> to lock factories and scale press trials faster.</li>
          <li><strong>Clear Commercial Proof:</strong> Validated LOIs and pilot orders turn Limepaper from a concept into an investable JV-ready platform.</li>
        </ul>
      </div>
    </div>

    <div>
      <h2>Equity Transition, Joint Venture (JV) Dilution &amp; Investor Exit Path</h2>
      <div class="flow">
        <div class="step">
          <div class="num">Phase 1 · Now</div>
          <div class="st">10% Equity Entry</div>
          <p>Investor funds Plan 1 (₹4L) or Plan 2 (₹10L) for <strong>10% equity</strong>. Team imports ready stock, prints custom demos, and tests 50+ distributors.</p>
        </div>
        <div class="step">
          <div class="num">Phase 2 · Months 2–4</div>
          <div class="st">Demand &amp; LOI Proof</div>
          <p>Convert top distributors into signed LOIs, verified volume commitments, and paid pilot orders across winning SKUs.</p>
        </div>
        <div class="step">
          <div class="num">Phase 3 · Months 4–8</div>
          <div class="st">Large-Player JV</div>
          <p>Partner with an established market player (Joint Venture) who brings manufacturing scale &amp; capital; existing equity dilutes into the larger JV.</p>
        </div>
        <div class="step">
          <div class="num">Phase 4 · JV Closing</div>
          <div class="st">Investor Exit Option</div>
          <p>At JV formation, investor can <strong>take a cash exit</strong> (secondary buyout at JV step-up valuation) or roll diluted equity forward.</p>
        </div>
      </div>
    </div>

    <div class="box tint">
      <h3>How the Joint Venture Dilution &amp; Exit Works in Practice</h3>
      <ul class="pts">
        <li><strong>Valuation Step-Up via JV:</strong> Once 50+ distributors are sampled and anchor LOIs/pilots are secured, Limepaper enters a Joint Venture with a large pre-existing packaging or industrial player to set up domestic manufacturing and pan-India distribution.</li>
        <li><strong>Proportional Dilution:</strong> When the JV partner injects manufacturing capital or plant assets for majority/strategic equity, Limepaper’s existing cap table—including the investor’s initial 10%—dilutes proportionally into a vastly larger, revenue-generating enterprise.</li>
        <li><strong>Built-In Exit Window:</strong> Rather than locking the investor in for 7–10 years, the JV restructuring serves as a <strong>formal liquidity window</strong> where the investor may sell their stake (in part or full) to the incoming JV partner or strategic round at the newly established JV valuation.</li>
      </ul>
    </div>

    <div>
      <h2>Plan Selection &amp; Authorization</h2>
      <div class="box" style="margin-bottom:8px;">
        <p style="font-size:9px;color:var(--ink);">
          <strong>Selected Plan:</strong> &nbsp;&nbsp;
          [ &nbsp; ] <strong>Plan 1 — Online Direct Import (~₹4.00 Lakh)</strong> &nbsp;&nbsp;&nbsp;&nbsp;
          [ &nbsp; ] <strong>Plan 2 — Offline Onsite Visit + Trial Import (~₹10.00 Lakh)</strong>
        </p>
      </div>
      <div class="sign-grid">
        <div class="sign"><div class="sign-space"></div><strong>Raghav Agarwal</strong><br>Co-Founder · Product</div>
        <div class="sign"><div class="sign-space"></div><strong>Navya Mathur</strong><br>Co-Founder · Brand</div>
        <div class="sign"><div class="sign-space"></div><strong>Sanjay Agarwal</strong><br>Operations · Limepaper</div>
        <div class="sign"><div class="sign-space"></div><strong>Investor Approval</strong><br>10% Equity · Date: ____/____/26</div>
      </div>
    </div>
  </div>
  {footer(4)}
</div>

</body>
</html>
"""

html_path = HERE / "sample_proposal.html"
html_path.write_text(html_content, encoding="utf-8")

pdf_path = ROOT / "Limepaper_China_Sample_Import_and_Distributor_Proposal.pdf"

with sync_playwright() as p:
    try:
        browser = p.chromium.launch()
    except Exception:
        fallback = Path.home() / "Library/Caches/ms-playwright/chromium-1255/chrome-mac-arm64/Google Chrome for Testing.app/Contents/MacOS/Google Chrome for Testing"
        browser = p.chromium.launch(executable_path=str(fallback))
    page = browser.new_page()
    page.goto(html_path.resolve().as_uri())
    page.pdf(
        path=str(pdf_path),
        format="A4",
        print_background=True,
        margin={"top": "0", "bottom": "0", "left": "0", "right": "0"},
    )
    for idx in range(4):
        page.locator(".page").nth(idx).screenshot(path=str(HERE / f"proposal_page_{idx+1}.png"))
    browser.close()

print(f"Generated PDF: {pdf_path} ({pdf_path.stat().st_size / 1024:.1f} KB)")
