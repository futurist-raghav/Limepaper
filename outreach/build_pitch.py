"""Build the 3 outreach PDFs (one-pager, deck, full plan) via headless Chromium. Run: .deckenv/bin/python outreach/build_pitch.py"""
import base64
from pathlib import Path
from playwright.sync_api import sync_playwright

HERE = Path(__file__).parent
ROOT = HERE.parent
SK = HERE / "assets"  # downscaled copies keep attachments small for deliverability
ASK = "≈ ₹50 crore (indicative, to be finalised with professional advisors)"

def b64(p):
    return f"data:image/{p.suffix[1:].replace('jpg','jpeg')};base64,{base64.b64encode(p.read_bytes()).decode()}"

IMG = {k: b64(v) for k, v in {
    "logo": SK / "logo.png",
    "bag": SK / "bag-carry-premium.jpg", "diary": SK / "notebook-diary.jpg",
    "rigid": SK / "carton-rigid.jpg", "tag": SK / "label-tag.jpg",
    "mailer": SK / "mailer.jpg", "carton": SK / "carton-mono.jpg",
}.items()}

def fill(html):
    for k, v in IMG.items():
        html = html.replace("{{" + k + "}}", v)
    return html.replace("{{ASK}}", ASK)

BASE = """
:root{--rust:#B5623A;--rust-d:#964823;--paper:#FAF7F2;--ink:#1F2937;--slate:#5B6470;--line:#E3DDD4;--card:#fff;--rl:#FDF5F2;--rb:#F0D5C9}
*{box-sizing:border-box;margin:0;padding:0;-webkit-print-color-adjust:exact;print-color-adjust:exact}
body{font-family:-apple-system,"Helvetica Neue",Arial,sans-serif;color:var(--ink);background:var(--paper)}
h1,h2,h3{letter-spacing:-.02em}
"""

# ---------------- ONE PAGER (A4) ----------------
ONE = """<!DOCTYPE html><html><head><meta charset="utf-8"><title>Limepaper — One Pager</title><style>
@page{size:A4;margin:0}""" + BASE + """
html,body{width:210mm;height:297mm}
body{padding:13mm 15mm 10mm;display:flex;flex-direction:column;gap:9px;overflow:hidden}
.hd{display:flex;justify-content:space-between;align-items:center;border-bottom:2.5px solid var(--rust);padding-bottom:9px}
.hd img{height:44px}.hd .t{text-align:right;font-size:11px;color:var(--rust);font-weight:700}
h1{font-size:25px;line-height:1.15;color:#111827}h1 span{color:var(--rust)}
.sub{font-size:12px;color:var(--slate);line-height:1.45}
.stats{display:grid;grid-template-columns:repeat(4,1fr);background:var(--card);border:1px solid var(--line);border-radius:9px;padding:9px}
.stats div{text-align:center;border-right:1px solid var(--line);padding:0 6px}.stats div:last-child{border:0}
.stats b{display:block;font-size:18px;color:var(--rust)}.stats small{font-size:8.5px;text-transform:uppercase;font-weight:700;color:var(--slate);letter-spacing:.04em}
h2{font-size:11px;text-transform:uppercase;letter-spacing:.08em;color:var(--rust);margin-bottom:5px}
.g3{display:grid;grid-template-columns:repeat(3,1fr);gap:8px}
.card{background:var(--card);border:1px solid var(--line);border-radius:9px;padding:8px;font-size:10px;line-height:1.35}
.card img{width:100%;height:62px;object-fit:cover;border-radius:6px;margin-bottom:5px}.card b{display:block;font-size:11px;margin-bottom:2px}
.two{display:grid;grid-template-columns:1.15fr 1fr;gap:10px}
ul{padding-left:14px;font-size:10.3px;line-height:1.45}li{margin-bottom:2px}
.ask{background:var(--rl);border:1px solid var(--rb);border-radius:9px;padding:10px;font-size:10.3px;line-height:1.45}
.ask .big{font-size:17px;font-weight:800;color:var(--rust-d);margin-bottom:3px}
.steps{display:grid;grid-template-columns:repeat(3,1fr);gap:8px}
.step{background:var(--card);border:1px solid var(--line);border-top:3px solid var(--rust);border-radius:9px;padding:8px;font-size:10px;line-height:1.35}
.step b{color:var(--rust-d);font-size:11px;display:block;margin-bottom:2px}
.ft{margin-top:auto;border-top:1px solid var(--line);padding-top:7px;font-size:9.5px;color:var(--slate);display:flex;justify-content:space-between}
</style></head><body>
<div class="hd"><img src="{{logo}}"><div class="t">INVESTOR / STRATEGIC PARTNER ONE-PAGER<br>Confidential · October 2026</div></div>
<div><h1>A premium, tree-free, water-free paper &amp; packaging house — <span>built from Rajasthan's marble waste.</span></h1>
<p class="sub" style="margin-top:5px">Limepaper makes stone paper (≈80% ground marble/limestone, ≈18% HDPE, ≈2% additive): natively waterproof, tear-resistant, silk-smooth. We are inviting a strategic partner to fund and own a manufacturing platform that Limepaper's founders will initiate, build and operate — taking premium products to the mass market.</p></div>
<div class="stats"><div><b>8.8%</b><small>India stone-paper CAGR<br>(USD 58.7m → 122.9m, 2024–33)</small></div><div><b>~0 L</b><small>process water<br>vs ~200 t per tonne (wood pulp)</small></div><div><b>−76%</b><small>energy per tonne<br>(~700 vs ~2,908 kWh)</small></div><div><b>₹24–32k</b><small>materials + energy cost/t vs<br>₹60k–1.08L+/t wholesale price</small></div></div>
<div><h2>Premium products &amp; use cases</h2><div class="g3">
<div class="card"><img src="{{diary}}"><b>Luxury stationery</b>Notebooks, diaries — sells at 2–5× retail premium on brand &amp; ESG story</div>
<div class="card"><img src="{{bag}}"><b>Premium carry bags</b>One material, no film lamination; for Indian premium retail &amp; gifting</div>
<div class="card"><img src="{{rigid}}"><b>Rigid-box wraps</b>Visible decorative layer for luxury / gift boxes</div>
<div class="card"><img src="{{carton}}"><b>Pharma &amp; FMCG cartons</b>Native moisture resistance saves a coating step</div>
<div class="card"><img src="{{tag}}"><b>Labels, tags, signage</b>Highest margin per tonne identified</div>
<div class="card"><img src="{{mailer}}"><b>Premium e-com mailers</b>Brand-led niche; also wallpaper &amp; institutional (GeM) later</div></div></div>
<div class="two"><div><h2>Why this wins</h2><ul>
<li><b>Feedstock is a liability we turn into an input</b> — marble slurry near Kishangarh/Rajsamand is a pollution problem; our input cost is low and supply secure.</li>
<li><b>ESG-ready for FMCG / retail buyers</b> — plastic-rule and procurement tailwinds; tree-free, water-free (we do not claim "plastic-free").</li>
<li><b>Thin field</b> — no India player claims a captive Rajasthan position.</li>
<li><b>Mass-market reach later</b> — premium first, volume via cartons, labels and bags.</li></ul></div>
<div class="ask"><div class="big">{{ASK}}</div>
<b>You fund and own the platform.</b> Investor-controlled entity holds the plant, IP and assets. Limepaper's founders (Raghav, co-founder, and father) initiate, build and operate it for 2.5% each (7.5% total) plus a ₹10 LPA salary each (negotiable). Release in tranches against validated milestones.</div></div>
<div><h2>Requirement &amp; plan — validate first, then build</h2><div class="steps">
<div class="step"><b>Stage 0 · ₹5 lakh · 60–90 days</b>Import existing stone-paper products from China, hand to our existing buyer network, collect LOIs, measure response.</div>
<div class="step"><b>Stage 1 · Pick the top 5</b>Analyse LOIs + market research. Shortlist the 5 most-accepted products; DPR, quotes, entity &amp; shareholders' agreement.</div>
<div class="step"><b>Stage 2 · Build &amp; operate</b>Funds released in tranches to set up manufacturing for those 5 products; commissioning, anchor accounts, scale.</div></div></div>
<div class="ft"><span><b>Raghav Agarwal</b> · Founder · raghav@limepaper.in</span><span>Pre-revenue venture. Figures are directional and from published sources; full plan available on request.</span></div>
</body></html>"""

# ---------------- DECK (16:9) ----------------
def slide(n, title, body, kicker=""):
    return f'<section class="s"><div class="k">{kicker}</div><h2>{title}</h2><div class="b">{body}</div><div class="pn">Limepaper · Confidential · {n}</div></section>'

def cards(items, cols=3):
    return f'<div class="cg" style="grid-template-columns:repeat({cols},1fr)">' + "".join(f'<div class="c"><b>{t}</b>{d}</div>' for t, d in items) + "</div>"

def imgcards(items):
    return '<div class="cg" style="grid-template-columns:repeat(3,1fr)">' + "".join(f'<div class="c"><img src="{{{{{i}}}}}"><b>{t}</b>{d}</div>' for i, t, d in items) + "</div>"

S = []
S.append('<section class="s cover"><img class="lg" src="{{logo}}"><h1>Premium paper &amp; packaging,<br><span>built from marble waste.</span></h1><p>A strategic partnership to build, own and scale India\'s stone-paper manufacturing platform.</p><div class="ask">Partnership ask: {{ASK}}</div><div class="pn">raghav@limepaper.in · Confidential · October 2026</div></section>')
S.append(slide(2, "A packaging buyer's problem: premium look, plastic rules, ESG scorecards",
    cards([("Rules are tightening", "India's single-use-plastic rules and state bans push converters toward substitutes."),
           ("Brands need proof", "FMCG and retail ESG mandates reward tree-free, water-free claims in procurement."),
           ("Premium is under-served", "Waterproof, tear-proof, silk-smooth paper in India is niche and imported.")]), "Why now"))
S.append(slide(3, "Stone paper: ≈80% marble/limestone, ≈18% HDPE, ≈2% additive",
    cards([("~0 L process water", "vs ~200 tonnes of water per tonne of wood-pulp paper."),
           ("−76% energy", "~700 kWh/t vs ~2,908 kWh/t conventional."),
           ("Natively waterproof &amp; tear-resistant", "No coating or film lamination needed for many formats."),
           ("Premium feel", "Smooth, matte, distinctive — reads as luxury on shelf."),
           ("Marble waste in, value out", "Rajasthan slurry becomes feedstock, not a disposal liability."),
           ("Honest claims", "Tree-free and water-free — not plastic-free or biodegradable.")], 3), "The material"))
S.append(slide(4, "Premium first, then the mass market",
    imgcards([("diary", "Luxury stationery", "Diaries and notebooks sell at 2–5× retail premium on brand and ESG."),
              ("bag", "Premium carry bags", "~20% below laminated incumbent at production cost; one material."),
              ("rigid", "Rigid-box wraps", "Decorative layer for gift and luxury boxes; same buyer as bags.")]), "Premium positioning"))
S.append(slide(5, "One line, many markets",
    imgcards([("carton", "Pharma &amp; FMCG cartons", "Cheaper at matched GSM; moisture resistance saves a coating step."),
              ("tag", "Labels, tags, signage", "Best margin per tonne identified; property match is the sale."),
              ("mailer", "Premium e-com mailers", "Brand-led niche. Wallpaper and institutional/GeM are later options.")]), "Use cases"))
S.append(slide(6, "A fast-growing niche, thin competition",
    cards([("India: USD 58.7m → 122.9m", "2024–2033, 8.8% CAGR — fastest-growing APAC market (Grand View Research)."),
           ("Global: USD 1.06bn → 1.34bn", "2026–2031, ~4.9% CAGR (Mordor Intelligence). Directional, not audited."),
           ("Packaging leads demand", "37.9% of global share; labels fastest-growing use at 7.6% CAGR.")]), "Market"))
S.append(slide(7, "Why Rajasthan, why us",
    cards([("Mine-mouth feedstock", "Kishangarh/Rajsamand marble belt: low-cost, secure, near-zero logistics."),
           ("Policy support", "RIPS 2024 and Circular Economy Incentive Scheme 2025 can reduce capital needed."),
           ("Operator team in place", "Founders plus a father with ~4 years of carton-industry experience run the venture.")]), "Position"))
S.append(slide(8, "Economics that reward positioning",
    cards([("₹24–32k / tonne", "Materials + energy production cost for stone paper."),
           ("₹60k–1.08L+ / tonne", "Observed wholesale price range for stone paper."),
           ("23% RoR · 62% break-even", "Published benchmark for a 5 TPD turnkey plant (~₹17.2 cr). Our own financial model is built in Stage 1.")]), "Unit economics"))
S.append(slide(9, "Validate cheaply, then build with your capital",
    cards([("Stage 0 · ₹5 lakh", "Import existing products from China; hand to our buyer network; collect LOIs; read the response. 60–90 days."),
           ("Stage 1 · Select", "Market research + LOI analysis → top 5 products. DPR, machinery quotes, entity and shareholders' agreement."),
           ("Stage 2 · Build &amp; operate", "Tranche-based funding to set up manufacturing for the top 5; commissioning, anchor accounts, scale.")]), "The plan"))
S.append(slide(10, "Top-5 shortlist, chosen by evidence — not opinion",
    '<div class="c" style="font-size:16px;line-height:1.6"><b>Candidates:</b> premium stationery · pharma/FMCG cartons · labels &amp; tags · premium carry bags &amp; rigid-box wraps · premium e-com mailers.<br><br><b>Scorecard:</b> LOI count and volume · price acceptance · repeat intent · gross margin per SKU · manufacturing complexity. Highest combined scores become the Stage 2 product set.</div>', "Selection"))
S.append(slide(11, "The deal: you fund and own; we build and operate",
    cards([("Investor", "Provides ≈₹50 cr (indicative) in tranches; holds the majority and controls the entity, plant and IP."),
           ("Founders (3)", "Raghav, co-founder and father: 2.5% each (7.5% total), ₹10 LPA salary each — negotiable."),
           ("Governance", "Milestone-gated releases, monthly MIS, reserved matters for investor. Terms to be finalised with advisors.")]), "Structure"))
S.append(slide(12, "Risks we state upfront",
    cards([("Not yet validated", "Pre-revenue; Stage 0 exists precisely to test demand before capital is committed."),
           ("Printing and certification", "Standard water-based printing doesn't suit stone paper; UV/digital routes and food-contact certification need trials."),
           ("Classification &amp; end-of-life", "GST/HSN ruling pending; composite is not recyclable in existing streams — take-back and PBAT-binder options are being studied.")]), "Risks"))
S.append(slide(13, "Next step: a 30-minute conversation",
    '<div class="c" style="font-size:18px;line-height:1.7">We would like to walk you through the full plan, the Stage 0 test and a proposed term structure.<br><br><b>Raghav Agarwal</b> · Founder, Limepaper<br>raghav@limepaper.in</div>', "Ask"))

DECK = """<!DOCTYPE html><html><head><meta charset="utf-8"><title>Limepaper — Partner Deck</title><style>
@page{size:13.333in 7.5in;margin:0}""" + BASE + """
html,body{width:1280px}
.s{width:1280px;height:720px;page-break-after:always;position:relative;padding:60px 80px;overflow:hidden;background:var(--paper)}
.k{font-size:13px;font-weight:700;text-transform:uppercase;letter-spacing:.1em;color:var(--rust)}
.s h2{font-size:36px;line-height:1.15;margin:8px 0 30px;max-width:1060px}
.cg{display:grid;gap:18px}
.c{background:#fff;border:1px solid var(--line);border-top:4px solid var(--rust);border-radius:12px;padding:20px;font-size:16px;line-height:1.45;color:var(--slate)}
.c b{display:block;font-size:19px;color:var(--ink);margin-bottom:6px}
.c img{width:100%;height:190px;object-fit:cover;border-radius:8px;margin-bottom:12px}
.pn{position:absolute;bottom:26px;left:80px;right:80px;font-size:11px;color:var(--slate)}
.cover{background:linear-gradient(135deg,#FAF7F2,#E4DCC9)}
.cover .lg{height:70px}.cover h1{font-size:54px;line-height:1.1;margin:70px 0 20px}.cover h1 span{color:var(--rust)}
.cover p{font-size:21px;color:var(--slate);max-width:760px}
.cover .ask{display:inline-block;margin-top:34px;background:var(--rust);color:#fff;padding:12px 20px;border-radius:999px;font-size:15px;font-weight:700}
</style></head><body>""" + "".join(S) + "</body></html>"

# ---------------- FULL PLAN (A4 multipage) ----------------
def tbl(head, rows):
    return "<table><tr>" + "".join(f"<th>{h}</th>" for h in head) + "</tr>" + "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows) + "</table>"

PLAN_BODY = f"""
<div class="cv"><img src="{{{{logo}}}}"><h1>Limepaper — Complete Plan</h1><p>From a ₹5 lakh market test to an investor-owned, founder-operated stone-paper manufacturing platform.<br>Partner ask: {{{{ASK}}}}</p><p class="m">Confidential · October 2026 · Raghav Agarwal · raghav@limepaper.in</p></div>

<h2>1. Summary</h2>
<p>Limepaper proposes to build a premium stone-paper and packaging business in Rajasthan's marble belt. A strategic partner funds and owns the platform; Limepaper's three-person team initiates, builds and operates it. We do not ask for the full amount against an idea: we first spend ₹5 lakh of our own money to import existing products, put them in front of our existing network, and collect Letters of Intent (LOIs). The five most-accepted products define the manufacturing set-up, and capital is released in tranches against milestones.</p>

<h2>2. Proposed deal structure</h2>
{tbl(["Item","Proposal"],[
 ["Investor capital","{{ASK}}, released in tranches (see §6). Final size and terms to be refined with CA, legal and technical advisors."],
 ["Ownership","Investor holds the majority and controls the operating entity, plant, machinery and IP."],
 ["Founders / operators","Raghav, co-founder and father: <b>2.5% each = 7.5% total</b>; ₹10 LPA salary each (negotiable)."],
 ["Role of founders","Initiate the project, build the plant, operate it, report monthly."],
 ["Suggested safeguards","4-year vesting with 1-year cliff on founder equity; reserved-matters list; budget and capex approvals by investor; key-person and non-compete terms; board seat(s) for investor."]])}
<p class="n">Founders' equity is deliberately modest: investors should treat the team as owner-operators with upside, not as majority owners. Terms are a starting point for negotiation, not a legal instrument.</p>

<h2>3. Stage 0 — ₹5 lakh market test (60–90 days)</h2>
<p><b>Goal:</b> learn which stone-paper products Indian buyers actually want, at what price, before any plant is financed.</p>
{tbl(["Step","What happens","Output"],[
 ["Source","Import ready stone-paper products from Chinese manufacturers (notebooks, carry bags, rigid-box wraps, cartons, labels/tags, mailers, sample sheets). Obtain IEC, confirm customs classification (HSN), use trade-assurance/sample orders.","~10–15 SKUs in small lots"],
 ["Distribute","Hand samples to our existing network: stationery buyers, packaging users, pharma/FMCG contacts, retail and gifting brands.","Samples with each buyer; contact log"],
 ["Collect LOIs","Non-binding LOIs stating product, indicative annual volume, target price, start timeline.","LOI register"],
 ["Analyse","Score every product on the scorecard below. Add desk research on competitors, regulation and pricing.","Ranked product list"],
 ["Decide","Gate review (below). If gate is met, move to Stage 1; if not, we report why and stop with ₹5L spent.","Go / no-go memo"]])}
<h3>Indicative ₹5 lakh budget (proposed)</h3>
{tbl(["Line","₹ lakh"],[["Product import (samples/small lots)","3.0"],["Freight, customs duty, clearing","0.8"],["IEC, CA/legal, product-classification advice","0.3"],["Packaging, courier, demo kits","0.4"],["Travel, buyer meetings, survey costs","0.5"],["<b>Total</b>","<b>5.0</b>"]])}
<h3>Product scorecard</h3>
{tbl(["Criterion","Why it matters"],[["LOI count and indicative volume","Real demand signal"],["Price acceptance vs our target","Premium pricing must hold"],["Repeat-order intent","Revenue durability"],["Gross margin per SKU","From cost model in 'Unit economics'"],["Manufacturing complexity and trials needed","Time and capex risk"],["Certification / regulatory gates","e.g. food-contact, GST classification"]])}
<p class="n">Proposed gate (to be agreed with the partner): a meaningful number of LOIs across at least 5 distinct products, with stated volumes and acceptance of target pricing. The partner can set the exact thresholds.</p>

<h2>4. Stage 1 — Analysis and selecting the top 5</h2>
<ul><li>Consolidate LOIs and desk research into a ranked list; interview top buyers on spec, price, MOQ and payment terms.</li>
<li>Candidate pool from our catalogue work: premium stationery; pharma/FMCG cartons; labels, tags and signage; premium carry bags and rigid-box wraps; premium e-commerce mailers (wallpaper and institutional/GeM held for later).</li>
<li>Prepare the DPR and 3 firm turnkey machinery quotes per major line; financial model with a CA.</li>
<li>Incorporate the entity, execute the shareholders' agreement, apply for PCB consent, resolve GST/HSN via advance ruling, and run printing, glue and finishing trials on bought-in sheet.</li></ul>

<h2>5. Stage 2 — Manufacturing set-up for the top 5</h2>
<ul><li><b>Raw-material line:</b> marble-slurry sourcing, refining/micronising, compounding with HDPE, extrusion and calendering.</li>
<li><b>Converting lines:</b> only for the selected 5 products (e.g. sheeting, die-cutting, binding, bag making, labels).</li>
<li><b>Quality &amp; compliance:</b> lab testing, PCB consent, food-contact and pharma standards where relevant.</li>
<li><b>Go-to-market:</b> convert Stage 0 LOIs into purchase orders; anchor accounts before commissioning.</li>
<li><b>Operating model:</b> founders run production, sales and vendor relations; monthly MIS to the investor.</li></ul>

<h2>6. Indicative use of funds (≈₹50 crore) and tranches</h2>
{tbl(["Head","Indicative share","Note"],[
 ["Plant &amp; machinery (extrusion, calendering, coating)","≈ 45–50%","Scaled from a published ₹17.2 cr/5 TPD benchmark; multi-line capacity to be fixed after Stage 1"],
 ["Converting lines for top 5 products","≈ 10–15%","Chosen by LOI scorecard"],
 ["Feedstock refining / micronising","≈ 5–8%","Full-scale in-house beneficiation"],
 ["Land &amp; building / utilities","≈ 10–12%","Own site in Kishangarh/Rajsamand belt"],
 ["Working capital","≈ 10–12%","HDPE is the largest cost line"],
 ["Certification, trials, brand, team, contingency","≈ 5–8%","Includes patent and testing costs"]])}
<p class="n">These are planning ranges from our existing cost work and published benchmarks — not vendor quotations. They will be rebuilt from firm quotes in Stage 1.</p>
{tbl(["Tranche","Trigger","Use"],[
 ["T0","Signing of term sheet","Entity, legal, DPR, quotes, trials"],
 ["T1","LOI gate met and DPR approved","Site, shed, utilities, first line orders"],
 ["T2","Machinery delivered and installed","Balance of machinery, converting lines"],
 ["T3","Commissioning and first POs shipped","Working capital, scale-up"]])}

<h2>7. Team and compensation</h2>
<p>Raghav and his co-founder lead strategy, product, sales and operations; the father (≈4 years in the carton industry, 2022–present) leads vendor relationships, shop-floor operations and local sourcing. Each receives 2.5% equity and a ₹10 LPA salary (negotiable). We propose an advisory bench (CA, lawyer, process engineer, EHS specialist) paid from project funds.</p>

<h2>8. Indicative timeline</h2>
{tbl(["Window","Milestone"],[["Month 0–3","Stage 0: import, distribute, collect LOIs"],["Month 3–5","Analysis, top-5 selection, DPR, quotes"],["Month 5–7","Term sheet, entity, SHA, consents"],["Month 7–15","Site, machinery, commissioning"],["Month 15–24","Anchor accounts, ramp-up, second-line decision"]])}

<h2>9. Risks and mitigations</h2>
{tbl(["Risk","Mitigation"],[
 ["Demand unproven","Stage 0 test before capital; tranche gates"],
 ["Printing compatibility (water-based inks don't suit stone paper)","UV/digital printing routes tested in Stage 1 trials"],
 ["Food-contact / pharma certification","Defer food packaging; certify early for pharma cartons"],
 ["GST/HSN classification unresolved","Advance ruling during Stage 1"],
 ["End-of-life (HDPE fraction not biodegradable or recyclable in current streams)","Honest marketing; take-back scheme; study PBAT binder (~12–15% cost premium)"],
 ["HDPE price volatility","Forward buying, supplier diversification, pricing clauses"],
 ["Execution by a young team","Investor-controlled governance, experienced advisors, monthly reporting"]])}

<h2>10. What the investor receives</h2>
<ul><li>Majority ownership of the entity, plant and IP, with control of budgets and reserved matters.</li>
<li>A first-mover position in India's premium stone-paper market (USD 58.7m → 122.9m by 2033, directional).</li>
<li>ESG positioning: marble-waste diversion, ~0 process water, ~76% lower energy per tonne.</li>
<li>Monthly MIS, quarterly reviews and audited accounts; exit routes through strategic sale, buy-back or later listing.</li></ul>
<p class="n">Sources: Grand View Research, Mordor Intelligence, EIRI project report, Limepaper internal cost and SKU analysis (available on request). All forward figures are directional estimates, and the venture is pre-revenue.</p>
"""
PLAN = """<!DOCTYPE html><html><head><meta charset="utf-8"><title>Limepaper — Complete Plan</title><style>
@page{size:A4;margin:16mm 15mm}""" + BASE + """
body{font-size:11px;line-height:1.5;padding:0}
.cv{border-bottom:3px solid var(--rust);padding-bottom:12px;margin-bottom:14px}.cv img{height:46px}.cv h1{font-size:30px;margin:12px 0 6px}.cv .m{font-size:10px;color:var(--slate)}
h2{font-size:15px;color:var(--rust-d);margin:16px 0 6px;break-after:avoid}h3{font-size:12px;margin:10px 0 4px}
table{border-collapse:collapse;width:100%;margin:6px 0;break-inside:auto}th,td{border:1px solid var(--line);padding:5px 7px;text-align:left;vertical-align:top}
th{background:var(--rl);color:var(--rust-d)}tr{break-inside:avoid}
ul{padding-left:16px}li{margin-bottom:3px}.n{font-size:10px;color:var(--slate);margin:5px 0}
</style></head><body>""" + PLAN_BODY + "</body></html>"

def main():
    out = {"Limepaper_One_Pager_Partner.pdf": (ONE, dict(format="A4")),
           "Limepaper_Partner_Deck.pdf": (DECK, dict(width="13.333in", height="7.5in")),
           "Limepaper_Complete_Plan.pdf": (PLAN, dict(format="A4"))}
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page()
        for name, (html, size) in out.items():
            f = HERE / (name[:-4] + ".html"); f.write_text(fill(html))
            pg.goto(f.resolve().as_uri())
            pg.pdf(path=str(HERE / name), print_background=True, margin=dict(top="0", bottom="0", left="0", right="0") if "Plan" not in name else None, prefer_css_page_size=True)
            print("built", name)
        b.close()

if __name__ == "__main__":
    main()
