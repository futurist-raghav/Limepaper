"""Generate native 16:9 PowerPoint (.pptx) deck for Limepaper Navya Grant Pitch (12.5 Lakhs, 12 slides)."""
from pathlib import Path
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE

HERE = Path(__file__).parent
OUTPUT_PATH = HERE / "Limepaper_Navya_Grant_Deck.pptx"
ALT_OUTPUT_PATH = HERE / "Navya_Grant_Deck.pptx"

# Color Palette
C_BG = RGBColor(250, 247, 242)      # #FAF7F2 Paper
C_INK = RGBColor(44, 51, 59)        # #2C333B Dark Ink
C_RUST = RGBColor(181, 98, 58)      # #B5623A Terracotta/Rust
C_SLATE = RGBColor(91, 100, 112)    # #5B6470 Slate Gray
C_LINE = RGBColor(216, 208, 192)    # #D8D0C0 Border Line
C_CARD_BG = RGBColor(255, 255, 255) # White
C_GREEN = RGBColor(46, 125, 50)     # Green
C_GREEN_BG = RGBColor(232, 245, 233)
C_WARN_BG = RGBColor(255, 246, 236)
C_WARN_BORDER = RGBColor(233, 201, 160)

prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)
blank_layout = prs.slide_layouts[6]

def set_slide_background(slide, color=C_BG):
    bg = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, prs.slide_height)
    bg.fill.solid()
    bg.fill.fore_color.rgb = color
    bg.line.fill.background()
    return bg

def add_header(slide, kicker_text, title_text, slide_num):
    tb_k = slide.shapes.add_textbox(Inches(0.8), Inches(0.45), Inches(11.7), Inches(0.32))
    p_k = tb_k.text_frame.paragraphs[0]
    p_k.text = kicker_text.upper()
    p_k.font.bold = True
    p_k.font.size = Pt(11)
    p_k.font.color.rgb = C_RUST

    tb_t = slide.shapes.add_textbox(Inches(0.8), Inches(0.75), Inches(11.7), Inches(0.55))
    p_t = tb_t.text_frame.paragraphs[0]
    p_t.text = title_text
    p_t.font.bold = True
    p_t.font.size = Pt(23)
    p_t.font.color.rgb = C_INK

    tb_b = slide.shapes.add_textbox(Inches(0.8), Inches(6.85), Inches(6), Inches(0.3))
    p_b = tb_b.text_frame.paragraphs[0]
    p_b.text = "LIMEPAPER • CLEAN & GREEN TECH • GRANT PROPOSAL"
    p_b.font.size = Pt(9.5)
    p_b.font.bold = True
    p_b.font.color.rgb = C_SLATE

    tb_n = slide.shapes.add_textbox(Inches(11.5), Inches(6.85), Inches(1.0), Inches(0.3))
    p_n = tb_n.text_frame.paragraphs[0]
    p_n.text = f"{slide_num} / 12"
    p_n.alignment = PP_ALIGN.RIGHT
    p_n.font.size = Pt(9.5)
    p_n.font.color.rgb = C_SLATE

def add_card(slide, left, top, width, height, title, items=None, subtitle=None, bg_color=C_CARD_BG, border_color=C_LINE, title_color=C_RUST):
    shape = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(left), Inches(top), Inches(width), Inches(height))
    shape.fill.solid()
    shape.fill.fore_color.rgb = bg_color
    shape.line.color.rgb = border_color
    shape.line.width = Pt(1)

    tf = shape.text_frame
    tf.word_wrap = True
    tf.margin_left = Inches(0.2)
    tf.margin_right = Inches(0.2)
    tf.margin_top = Inches(0.18)
    tf.margin_bottom = Inches(0.18)

    p0 = tf.paragraphs[0]
    p0.text = title
    p0.font.bold = True
    p0.font.size = Pt(14)
    p0.font.color.rgb = title_color

    if subtitle:
        p_sub = tf.add_paragraph()
        p_sub.text = subtitle
        p_sub.font.size = Pt(10.5)
        p_sub.font.color.rgb = C_SLATE
        p_sub.space_after = Pt(4)

    if items:
        for it in items:
            p = tf.add_paragraph()
            p.text = f"• {it}"
            p.font.size = Pt(11.5)
            p.font.color.rgb = C_INK
            p.space_after = Pt(3)
    return shape

# ================= SLIDE 1: Title =================
s1 = prs.slides.add_slide(blank_layout)
set_slide_background(s1)

tb1 = s1.shapes.add_textbox(Inches(0.8), Inches(1.2), Inches(11.7), Inches(5.0))
tf1 = tb1.text_frame
tf1.word_wrap = True

p_k1 = tf1.paragraphs[0]
p_k1.text = "SUSTAINABLE INNOVATION GRANT PITCH • CLEAN & GREEN TECHNOLOGY"
p_k1.font.bold = True
p_k1.font.size = Pt(13)
p_k1.font.color.rgb = C_RUST
p_k1.space_after = Pt(12)

p_h1 = tf1.add_paragraph()
p_h1.text = "Limepaper"
p_h1.font.bold = True
p_h1.font.size = Pt(50)
p_h1.font.color.rgb = C_INK
p_h1.space_after = Pt(14)

p_tag = tf1.add_paragraph()
p_tag.text = "Tree-free, water-free 'stone paper' made by upcycling Rajasthan's marble slurry waste — a high-performance, eco-friendly substrate for packaging, labels, and stationery."
p_tag.font.size = Pt(18)
p_tag.font.color.rgb = C_SLATE
p_tag.space_after = Pt(28)

p_pills = tf1.add_paragraph()
p_pills.text = "Grant Request: ₹12.5 Lakhs   |   Applicant: Navya Mathur   |   Phase: Pilot Validation & Market Testing"
p_pills.font.bold = True
p_pills.font.size = Pt(13)
p_pills.font.color.rgb = C_RUST

tb_f1 = s1.shapes.add_textbox(Inches(0.8), Inches(6.85), Inches(6), Inches(0.3))
tb_f1.text_frame.paragraphs[0].text = "LIMEPAPER • GRANT_PROPOSAL_DECK"
tb_f1.text_frame.paragraphs[0].font.size = Pt(9.5)
tb_f1.text_frame.paragraphs[0].font.color.rgb = C_SLATE

# ================= SLIDE 2: Problem & Target Market =================
s2 = prs.slides.add_slide(blank_layout)
set_slide_background(s2)
add_header(s2, "The Problem & Target Market", "Two massive crises that solve each other", 2)

add_card(s2, 0.8, 1.5, 5.6, 5.0, "1. Environmental & Pulp Paper Crisis", [
    "Deforestation & Water: Conventional paper uses ~200 tonnes of water and ~2,900 kWh energy per tonne.",
    "Surging Wood Costs: Wood pulp prices rose ~88% in recent cycles, squeezing converter margins across India.",
    "Plastic Restrictions: India's Plastic Waste Management (PWM) rules and ESG mandates force brands away from single-use plastics."
])

add_card(s2, 6.8, 1.5, 5.6, 5.0, "2. Rajasthan's Marble Slurry Disaster", [
    "10M+ Tonnes Dumped: Kishangarh yards take a slurry dump truck every 10 minutes at peak, causing groundwater leaching and soil degradation flagged by CPCB/NGT.",
    "Target B2B Market: Packaging converters, e-commerce brands needing waterproof mailers, FMCG rigid box buyers, and industrial label converters.",
    "Captive Free Feedstock: Processors actively seek offtakers to clear their disposal liability, giving us free raw material at near-zero logistics cost."
])

# ================= SLIDE 3: Solution & Process =================
s3 = prs.slides.add_slide(blank_layout)
set_slide_background(s3)
add_header(s3, "The Solution & Innovation", "Mineral polymer composite: stone turned into paper", 3)

tb3 = s3.shapes.add_textbox(Inches(0.8), Inches(1.4), Inches(11.7), Inches(0.5))
p3 = tb3.text_frame.paragraphs[0]
p3.text = "Formulation: ≈80% ground calcium carbonate (CaCO₃) marble waste + ≈18% recyclable HDPE + ≈2% coupling additives. Zero water, zero tree pulp."
p3.font.size = Pt(13.5)
p3.font.color.rgb = C_INK

add_card(s3, 0.8, 2.0, 2.7, 2.2, "1. Feedstock Prep", ["Grind marble slurry to 6–10µm fine CaCO₃ powder."])
add_card(s3, 3.8, 2.0, 2.7, 2.2, "2. Compounding", ["Twin-screw compounding with HDPE at 160–180°C."])
add_card(s3, 6.8, 2.0, 2.7, 2.2, "3. Extrusion", ["Cast/blown extrusion & calendering (100–400µm)."])
add_card(s3, 9.8, 2.0, 2.7, 2.2, "4. Converting", ["Die-cut & print into cartons, bags, mailers & sheets."])

add_card(s3, 0.8, 4.5, 3.7, 1.9, "100% Water-Free", ["Zero industrial effluent (ETP) or water pollution during sheet manufacturing."], bg_color=C_GREEN_BG, title_color=C_GREEN)
add_card(s3, 4.8, 4.5, 3.7, 1.9, "100% Waterproof & Tear-Proof", ["Will not warp or disintegrate in humidity; replaces plastic packaging films."], bg_color=C_GREEN_BG, title_color=C_GREEN)
add_card(s3, 8.8, 4.5, 3.7, 1.9, "Fully Recyclable", ["Can be re-pelletized and extruded repeatedly under Category 2 (HDPE) recycling."], bg_color=C_GREEN_BG, title_color=C_GREEN)

# ================= SLIDE 4: Validation & Research Gap =================
s4 = prs.slides.add_slide(blank_layout)
set_slide_background(s4)
add_header(s4, "Validation & The Research Gap", "Hand-tested 300 GSM substrate; now testing converted products", 4)

skus = [
    ("300 GSM Sheet", "sheet-stock.png"),
    ("Target: Cartons", "carton.png"),
    ("Target: Carry Bags", "bag-carry-premium.png"),
    ("Target: Mailers", "mailer.png"),
    ("Target: Labels", "label-tag.png")
]
sku_dir = HERE.parent / "docs" / "images" / "skus"
for idx, (lbl, img_file) in enumerate(skus):
    x = 0.8 + idx * 2.4
    card_shape = s4.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(x), Inches(1.5), Inches(2.2), Inches(2.2))
    card_shape.fill.solid()
    card_shape.fill.fore_color.rgb = C_CARD_BG
    card_shape.line.color.rgb = C_LINE
    img_path = sku_dir / img_file
    if img_path.exists():
        s4.shapes.add_picture(str(img_path), Inches(x + 0.15), Inches(1.65), width=Inches(1.9))
    tb_lbl = s4.shapes.add_textbox(Inches(x), Inches(3.35), Inches(2.2), Inches(0.3))
    p_l = tb_lbl.text_frame.paragraphs[0]
    p_l.text = lbl
    p_l.alignment = PP_ALIGN.CENTER
    p_l.font.size = Pt(11)
    p_l.font.bold = True
    p_l.font.color.rgb = C_INK

add_card(s4, 0.8, 4.0, 5.6, 2.5, "What We Have Verified Hands-On", [
    "Hand-Tested 300 GSM Physical Sheet: Personally tested physical 300 GSM stone paper sheets — confirmed 100% water barrier, high tear endurance, and smooth texture.",
    "China Manufacturer Diligence: Evaluated technical data sheets, compounding formulas, and extrusion lines from established stone paper producers in China."
], bg_color=C_GREEN_BG, title_color=C_GREEN)

add_card(s4, 6.8, 4.0, 5.6, 2.5, "The Research Gap (What We Need to Test)", [
    "Converted Products Not Yet Tested: We have NOT yet manually tested finished products (cartons, mailers, bags) in Indian conditions.",
    "Engineering & Market Validation: We must import finished product samples from these manufacturers, have our engineering department dissect conversion mechanics, and test them with real Indian buyers before setting up our factory."
], bg_color=C_WARN_BG, border_color=C_WARN_BORDER, title_color=C_RUST)

# ================= SLIDE 5: Business Model & Dual Revenue Streams =================
s5 = prs.slides.add_slide(blank_layout)
set_slide_background(s5)
add_header(s5, "Business Model", "Two complementary revenue channels from one production line", 5)

add_card(s5, 0.8, 1.5, 5.6, 5.0, "Channel 1: Wholesale B2B Substrate (High Volume)", [
    "Target Customers: Commercial packaging converters, carton box makers, label printers, corrugators, paper merchants.",
    "Unit Selling Price: ≈ ₹50,000–70,000 per tonne (vs production cost of ₹24k–32k/t).",
    "Gross Margin: ~45–55%. Minimal finishing capex or labor required on our side.",
    "Strategic Role: Rapid volume absorption, steady factory capacity utilization, and recurring cash flow."
], subtitle="Bulk Raw Rolls & Sheet Stock Supply", title_color=C_RUST)

add_card(s5, 6.8, 1.5, 5.6, 5.0, "Channel 2: Converted Branded Packaging (High Margin)", [
    "Target Customers: FMCG brands, e-commerce companies, cosmetics, luxury retail, electronics packaging.",
    "Realized Value: ≈ ₹1,20,000–2,50,000 per tonne equivalent realized revenue.",
    "Gross Margin: ~65–75% by capturing downstream converting value.",
    "Strategic Role: Builds defensible brand equity, high customer lock-in, and premium margin profile across cartons, mailers, and bags."
], subtitle="Finished Converted Sustainable Goods", bg_color=C_GREEN_BG, title_color=C_GREEN)

# ================= SLIDE 6: Revenue Path & Financial Milestones =================
s6 = prs.slides.add_slide(blank_layout)
set_slide_background(s6)
add_header(s6, "Revenue Path & Financial Milestones", "Structured trajectory: from pilot validation to scale", 6)

rev_rows = [
    ("Phase 1: Pilot & Validation (Months 1–3)", "Grant-funded test batches", "Pipeline: ₹25L–40L LOIs", "Import master reels & samples; engineering conversion trials; deploy 50+ enterprise pilot kits; secure 5–8 commercial LOIs."),
    ("Phase 2: Stage 1 Starter Factory (Year 1)", "1.5 TPD (~450 t/yr)", "₹2.9 – ₹3.2 Crores (EBITDA ~28-32%)", "Commission initial extrusion + converting line in Kishangarh; fulfill pre-sold B2B supply contracts; breakeven within 8 months."),
    ("Phase 3: Stage 2 Scaled Plant (Year 2–3)", "5 TPD (~1,500 t/yr)", "₹10.0 – ₹12.5 Crores (EBITDA ~35%)", "Scale to turnkey 5 TPD plant; integrate in-house micronizing; expand national distribution across FMCG packaging and industrial labels.")
]

t_rev = s6.shapes.add_table(4, 4, Inches(0.8), Inches(1.5), Inches(11.7), Inches(4.0))
table_r = t_rev.table
table_r.columns[0].width = Inches(2.6)
table_r.columns[1].width = Inches(1.9)
table_r.columns[2].width = Inches(2.7)
table_r.columns[3].width = Inches(4.5)

headers_r = ["PHASE & TIMELINE", "CAPACITY / VOLUME", "PROJECTED REVENUE", "OPERATIONAL FOCUS"]
for col_idx, h in enumerate(headers_r):
    cell = table_r.cell(0, col_idx)
    cell.text = h
    cell.fill.solid()
    cell.fill.fore_color.rgb = RGBColor(230, 225, 215)
    for p in cell.text_frame.paragraphs:
        p.font.bold = True
        p.font.size = Pt(10.5)
        p.font.color.rgb = C_INK

for row_idx, r in enumerate(rev_rows):
    for col_idx, val in enumerate(r):
        cell = table_r.cell(row_idx + 1, col_idx)
        cell.text = val
        for p in cell.text_frame.paragraphs:
            p.font.size = Pt(10.5)
            p.font.color.rgb = C_INK
            if col_idx == 0 or col_idx == 2:
                p.font.bold = True

add_card(s6, 0.8, 5.7, 11.7, 0.95, "Financial Discipline", [
    "We do not scale machinery capex until Phase 1 test results and commercial pre-orders are locked in, ensuring self-sustaining unit profitability from day one."
], bg_color=C_GREEN_BG, title_color=C_GREEN)

# ================= SLIDE 7: Unit Economics vs Wood Pulp =================
s7 = prs.slides.add_slide(blank_layout)
set_slide_background(s7)
add_header(s7, "Unit Economics", "40–50% cheaper materials than conventional wood-pulp paper", 7)

econ_rows = [
    ("Primary Raw Material", "₹32,000–60,000 (Virgin pulp)", "₹1,400–3,800 (Rajasthan marble slurry)"),
    ("Polymer / Resin Binder", "Negligible (chemical additives)", "₹16,900–21,800 (HDPE polymer)"),
    ("Process Water", "~200 tonnes / t + ETP treatment", "0 Litres (completely dry process)"),
    ("Energy Consumption", "~1,300–1,700 kWh/t + steam boiler", "~700 kWh/t (no boiler required)"),
    ("Total Material + Energy", "≈ ₹42,000–73,000+ / tonne", "≈ ₹24,000–32,000 / tonne")
]

t_econ = s7.shapes.add_table(6, 3, Inches(0.8), Inches(1.5), Inches(11.7), Inches(3.8))
table_e = t_econ.table
table_e.columns[0].width = Inches(3.2)
table_e.columns[1].width = Inches(4.2)
table_e.columns[2].width = Inches(4.3)

headers_e = ["COST ELEMENT (PER TONNE)", "CONVENTIONAL WOOD-PULP PAPER", "LIMEPAPER STONE PAPER"]
for col_idx, h in enumerate(headers_e):
    cell = table_e.cell(0, col_idx)
    cell.text = h
    cell.fill.solid()
    cell.fill.fore_color.rgb = RGBColor(230, 225, 215)
    for p in cell.text_frame.paragraphs:
        p.font.bold = True
        p.font.size = Pt(11)
        p.font.color.rgb = C_INK

for row_idx, r in enumerate(econ_rows):
    for col_idx, val in enumerate(r):
        cell = table_e.cell(row_idx + 1, col_idx)
        cell.text = val
        for p in cell.text_frame.paragraphs:
            p.font.size = Pt(11)
            p.font.color.rgb = C_INK
            if row_idx == 4 or col_idx == 2:
                p.font.bold = True

add_card(s7, 0.8, 5.5, 11.7, 1.1, "Core Economic Advantage", [
    "Even with HDPE resin as the primary cost line, Limepaper delivers a 35–45% material cost advantage over virgin pulp paper, eliminates water treatment liabilities, and secures captive free slurry."
], bg_color=C_GREEN_BG, title_color=C_GREEN)

# ================= SLIDE 8: Market Opportunity =================
s8 = prs.slides.add_slide(blank_layout)
set_slide_background(s8)
add_header(s8, "Market Opportunity", "Surging demand with an open domestic market", 8)

stats = [
    ("$122.9M", "India Stone Paper Market by 2033 (8.8% CAGR)"),
    ("$1.34B", "Global Stone Paper Market by 2031"),
    ("0", "Active Domestic Mine-Mouth Extruders in India")
]
for idx, (num, lbl) in enumerate(stats):
    x = 0.8 + idx * 4.0
    s_card = s8.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(x), Inches(1.5), Inches(3.7), Inches(1.4))
    s_card.fill.solid()
    s_card.fill.fore_color.rgb = C_CARD_BG
    s_card.line.color.rgb = C_LINE
    tf_s = s_card.text_frame
    p_num = tf_s.paragraphs[0]
    p_num.text = num
    p_num.font.bold = True
    p_num.font.size = Pt(30)
    p_num.font.color.rgb = C_RUST
    p_num.alignment = PP_ALIGN.CENTER
    p_lbl = tf_s.add_paragraph()
    p_lbl.text = lbl
    p_lbl.font.size = Pt(10.5)
    p_lbl.font.color.rgb = C_SLATE
    p_lbl.alignment = PP_ALIGN.CENTER

add_card(s8, 0.8, 3.2, 5.6, 3.3, "Primary Target Segments", [
    "E-Commerce & Courier Packaging: Tear-resistant, waterproof mailers and protective carton wrap.",
    "Industrial Labels & Weatherproof Tags: High-margin, fastest-growing segment (7.6% CAGR).",
    "FMCG & Luxury Rigid Boxes: Sustainable drop-in packaging for cosmetics, confectionery & electronics."
])

add_card(s8, 6.8, 3.2, 5.6, 3.3, "Competitive White Space", [
    "Prior Player Inactive: Ston2pack, the only prior branded India player, has been dormant since 2022–23.",
    "Unoptimized Imports: Current Indian buyers rely on costly overseas imports with no technical support.",
    "Mine-Mouth Advantage: Limepaper is the first vertically integrated player based at the Rajasthan quarry mouth."
])

# ================= SLIDE 9: The Grant Ask =================
s9 = prs.slides.add_slide(blank_layout)
set_slide_background(s9)
add_header(s9, "The Grant Ask — ₹12.5 Lakhs", "Comprehensive pilot validation, tooling trials, and commercial pre-orders", 9)

add_card(s9, 0.8, 1.5, 3.7, 5.0, "1. Master Rolls & Material R&D", [
    "Allocation: ₹5,50,000 (44%)",
    "Import production-volume master reels (120–350 GSM) & finished sample batches from verified Chinese extruders.",
    "Procure local Rajasthan micronized marble slurry & HDPE polymer grades for compounding lab trials.",
    "Full technical characterization: tensile strength, Elmendorf tear resistance, moisture barrier, and UV degradation."
], title_color=C_RUST)

add_card(s9, 4.8, 1.5, 3.7, 5.0, "2. Converting & Tooling Trials", [
    "Allocation: ₹4,20,000 (33.6%)",
    "Book live industrial converting line press time: folding cartons, courier mailers, boutique bags, and adhesive labels.",
    "Engineer custom die-cut tooling, scoring/creasing profiles, and hot-melt/water-based glue bonding formulations.",
    "Calibrate commercial offset, flexographic, and screen printing inks for mineral polymer adhesion and drying speeds."
], title_color=RGBColor(217, 119, 6))

add_card(s9, 8.8, 1.5, 3.7, 5.0, "3. Enterprise Pilots & LOI Pre-Orders", [
    "Allocation: ₹2,80,000 (22.4%)",
    "Deploy 50+ customized pilot sample kits to enterprise procurement heads across FMCG, e-commerce, and stationery.",
    "Execute real-world transit drop tests, temperature cycling, and high-humidity supply chain performance trials.",
    "Convert corporate trial satisfaction into ₹25L+ in binding commercial Letters of Intent (LOIs) and advance purchase orders."
], title_color=C_GREEN)

# ================= SLIDE 10: Strategy =================
s10 = prs.slides.add_slide(blank_layout)
set_slide_background(s10)
add_header(s10, "Strategic Execution", "Why fund pilot validation before factory commissioning?", 10)

add_card(s10, 0.8, 1.5, 5.6, 5.0, "Typical Risky Approach", [
    "Building a ₹1.5 Cr+ manufacturing plant before testing market appetite.",
    "High upfront capex on machinery before knowing exact customer GSM & surface finish preferences.",
    "Risk of expensive machine downtime due to trial-and-error iterations on Indian printing presses and folding machines.",
    "Vulnerable to unverified pricing assumptions and customer resistance."
], subtitle="Premature Capex = High Risk", title_color=RGBColor(198, 40, 40))

add_card(s10, 6.8, 1.5, 5.6, 5.0, "Limepaper's Empirical Method", [
    "Engineering Blueprint: Technical trials define exact domestic machinery parameters before commissioning.",
    "Real-World Market Validation: Put finished products into 50+ corporate buyers' hands to validate price & quality.",
    "Pre-Sold Factory Capacity: Convert pilot feedback into ₹25L+ signed LOIs — factory opens with guaranteed orders.",
    "Eliminates 90% of industrial startup risk before committing to large-scale factory capex."
], subtitle="Testing First = De-risked Factory Setup", bg_color=C_GREEN_BG, title_color=C_GREEN)

# ================= SLIDE 11: Team =================
s11 = prs.slides.add_slide(blank_layout)
set_slide_background(s11)
add_header(s11, "The Founding Team", "Lean execution backed by manufacturing mentorship", 11)

add_card(s11, 0.8, 1.5, 3.7, 5.0, "Navya Mathur", [
    "Role: Co-Founder — Brand & Market Research",
    "Leads enterprise client feedback protocols, brand architecture, and circular ESG compliance.",
    "Overseeing pilot deployment across 50+ corporate packaging and retail procurement heads.",
    "Committed full-time to commercializing clean-tech alternatives across Indian industry."
])

add_card(s11, 4.8, 1.5, 3.7, 5.0, "Raghav Agarwal", [
    "Role: Co-Founder — Product & Strategy",
    "Drives product design, China manufacturer diligence, and supply-chain technical mapping.",
    "Led technical diligence on marble slurry compounding and extrusion specifications.",
    "Committed full-time to building Limepaper into India's premier stone paper brand."
])

add_card(s11, 8.8, 1.5, 3.7, 5.0, "Sanjay Agarwal", [
    "Role: Co-Founder & Operations Mentor",
    "~4 years of hands-on carton and corrugated packaging factory-floor experience (2022–present).",
    "Brings established vendor relationships, machine operator oversight, and factory floor discipline.",
    "Guiding press trials, conversion analysis, and local factory commissioning in Rajasthan."
])

# ================= SLIDE 12: Closing Ask =================
s12 = prs.slides.add_slide(blank_layout)
set_slide_background(s12)
add_header(s12, "Catalyzing Clean-Tech Innovation", "Empowering Circular Packaging with ₹12.5L", 12)

add_card(s12, 0.8, 1.5, 5.6, 4.3, "Immediate Impact of ₹12.5L Grant", [
    "Funds master reel imports, localized CaCO₃ compounding, and full material qualification across GSMs.",
    "Completes commercial converting trials on Indian machinery (die-cutting, scoring, high-speed adhesive bonding).",
    "Deploys enterprise pilot kits to 50+ corporate packaging buyers to validate market appetite and secure ₹25L+ in LOIs."
])

add_card(s12, 6.8, 1.5, 5.6, 4.3, "Long-Term Industrial Transformation", [
    "Provides the exact empirical blueprint to build Rajasthan's first circular stone-paper plant.",
    "Permanently upcycles millions of tonnes of hazardous marble slurry into high-value products.",
    "Replaces tree-cutting and water pollution with 100% dry, circular clean technology."
], bg_color=C_GREEN_BG, title_color=C_GREEN)

tb12_ask = s12.shapes.add_textbox(Inches(0.8), Inches(6.0), Inches(11.7), Inches(0.6))
p_a12 = tb12_ask.text_frame.paragraphs[0]
p_a12.text = "Grant Requested: ₹12,50,000 (₹12.5 Lakhs)   •   Contact: navya@limepaper.in   •   Pushkar & Kishangarh, Rajasthan"
p_a12.font.bold = True
p_a12.font.size = Pt(14)
p_a12.font.color.rgb = C_RUST

prs.save(str(OUTPUT_PATH))
prs.save(str(ALT_OUTPUT_PATH))
print(f"Successfully generated {OUTPUT_PATH} and {ALT_OUTPUT_PATH}")
