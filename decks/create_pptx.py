"""Generate native 16:9 PowerPoint (.pptx) deck for Limepaper Ideathon Grant Pitch."""
from pathlib import Path
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE

HERE = Path(__file__).parent
OUTPUT_PATH = HERE / "Limepaper_Grant_Deck.pptx"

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
    # Kicker
    tb_k = slide.shapes.add_textbox(Inches(0.8), Inches(0.5), Inches(11.7), Inches(0.35))
    p_k = tb_k.text_frame.paragraphs[0]
    p_k.text = kicker_text.upper()
    p_k.font.bold = True
    p_k.font.size = Pt(11)
    p_k.font.color.rgb = C_RUST

    # Title
    tb_t = slide.shapes.add_textbox(Inches(0.8), Inches(0.8), Inches(11.7), Inches(0.6))
    p_t = tb_t.text_frame.paragraphs[0]
    p_t.text = title_text
    p_t.font.bold = True
    p_t.font.size = Pt(24)
    p_t.font.color.rgb = C_INK

    # Brand bottom left
    tb_b = slide.shapes.add_textbox(Inches(0.8), Inches(6.8), Inches(5), Inches(0.3))
    p_b = tb_b.text_frame.paragraphs[0]
    p_b.text = "LIMEPAPER • CLEAN & GREEN TECH • TEAM ID: KT-2450"
    p_b.font.size = Pt(10)
    p_b.font.bold = True
    p_b.font.color.rgb = C_SLATE

    # Slide number bottom right
    tb_n = slide.shapes.add_textbox(Inches(12.0), Inches(6.8), Inches(0.5), Inches(0.3))
    p_n = tb_n.text_frame.paragraphs[0]
    p_n.text = str(slide_num)
    p_n.alignment = PP_ALIGN.RIGHT
    p_n.font.size = Pt(10)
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
    tf.margin_top = Inches(0.2)
    tf.margin_bottom = Inches(0.2)

    p0 = tf.paragraphs[0]
    p0.text = title
    p0.font.bold = True
    p0.font.size = Pt(15)
    p0.font.color.rgb = title_color

    if subtitle:
        p_sub = tf.add_paragraph()
        p_sub.text = subtitle
        p_sub.font.size = Pt(11)
        p_sub.font.color.rgb = C_SLATE
        p_sub.space_after = Pt(6)

    if items:
        for it in items:
            p = tf.add_paragraph()
            p.text = f"• {it}"
            p.font.size = Pt(12)
            p.font.color.rgb = C_INK
            p.space_after = Pt(4)
    return shape

# ================= SLIDE 1: Title =================
s1 = prs.slides.add_slide(blank_layout)
set_slide_background(s1)

tb1 = s1.shapes.add_textbox(Inches(0.8), Inches(1.2), Inches(11.7), Inches(5.0))
tf1 = tb1.text_frame
tf1.word_wrap = True

p_k1 = tf1.paragraphs[0]
p_k1.text = "KAYA IDEATHON 2026 • STUDENT INNOVATION: CLEAN & GREEN TECHNOLOGY"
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
p_pills.text = "Grant Request: ₹1.5 Lakhs (₹1,50,000)   |   Phase: China Sample Import, Engineering Analysis & Market Testing   |   Team ID: KT-2450"
p_pills.font.bold = True
p_pills.font.size = Pt(13)
p_pills.font.color.rgb = C_RUST

# Footer
tb_f1 = s1.shapes.add_textbox(Inches(0.8), Inches(6.8), Inches(6), Inches(0.3))
tb_f1.text_frame.paragraphs[0].text = "LIMEPAPER • PARTICIPANT DECK"
tb_f1.text_frame.paragraphs[0].font.size = Pt(10)
tb_f1.text_frame.paragraphs[0].font.color.rgb = C_SLATE

# ================= SLIDE 2: Problem =================
s2 = prs.slides.add_slide(blank_layout)
set_slide_background(s2)
add_header(s2, "The Problem", "Two massive crises that solve each other", 2)

add_card(s2, 0.8, 1.6, 5.6, 4.8, "1. Environmental & Pulp Paper Crisis", [
    "Deforestation & Water: Conventional paper uses ~200 tonnes of water and ~2,900 kWh energy per tonne.",
    "Surging Wood Costs: Wood pulp prices rose ~88% in recent cycles, squeezing converter margins across India.",
    "Plastic Restrictions: India's Plastic Waste Management (PWM) rules and ESG mandates force brands away from single-use plastics."
])

add_card(s2, 6.8, 1.6, 5.6, 4.8, "2. Rajasthan's Marble Slurry Disaster", [
    "10M+ Tonnes Dumped: Kishangarh yards take a slurry dump truck every 10 minutes at peak.",
    "Severe Leaching & Pollution: CPCB and NGT flagged severe groundwater, air, and arable soil contamination.",
    "Free Offtake: Processors actively pay disposal fees and eagerly seek industrial offtakers — feedstock is abundant at near-zero cost."
])

# ================= SLIDE 3: Solution & Process =================
s3 = prs.slides.add_slide(blank_layout)
set_slide_background(s3)
add_header(s3, "The Solution & Innovation", "Mineral polymer composite: stone turned into paper", 3)

tb3 = s3.shapes.add_textbox(Inches(0.8), Inches(1.5), Inches(11.7), Inches(0.6))
p3 = tb3.text_frame.paragraphs[0]
p3.text = "Formulation: ≈80% ground calcium carbonate (CaCO₃) marble waste + ≈18% recyclable HDPE + ≈2% coupling additives. Zero water, zero tree pulp."
p3.font.size = Pt(14)
p3.font.color.rgb = C_INK

add_card(s3, 0.8, 2.2, 2.7, 2.2, "1. Feedstock Prep", ["Grind marble slurry to 6–10µm fine CaCO₃ powder."])
add_card(s3, 3.8, 2.2, 2.7, 2.2, "2. Compounding", ["Twin-screw compounding with HDPE at 160–180°C."])
add_card(s3, 6.8, 2.2, 2.7, 2.2, "3. Extrusion", ["Cast/blown extrusion & calendering (100–400µm)."])
add_card(s3, 9.8, 2.2, 2.7, 2.2, "4. Converting", ["Die-cut & print into cartons, bags, mailers & sheets."])

add_card(s3, 0.8, 4.7, 3.7, 1.8, "100% Water-Free", ["Zero industrial effluent (ETP) or water pollution during sheet manufacturing."], bg_color=C_GREEN_BG, title_color=C_GREEN)
add_card(s3, 4.8, 4.7, 3.7, 1.8, "100% Waterproof & Tear-Proof", ["Will not warp or disintegrate in humidity; replaces plastic packaging films."], bg_color=C_GREEN_BG, title_color=C_GREEN)
add_card(s3, 8.8, 4.7, 3.7, 1.8, "Fully Recyclable", ["Can be re-pelletized and extruded repeatedly under Category 2 (HDPE) recycling."], bg_color=C_GREEN_BG, title_color=C_GREEN)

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
    card_shape = s4.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(x), Inches(1.6), Inches(2.2), Inches(2.2))
    card_shape.fill.solid()
    card_shape.fill.fore_color.rgb = C_CARD_BG
    card_shape.line.color.rgb = C_LINE
    img_path = sku_dir / img_file
    if img_path.exists():
        s4.shapes.add_picture(str(img_path), Inches(x + 0.15), Inches(1.75), width=Inches(1.9))
    tb_lbl = s4.shapes.add_textbox(Inches(x), Inches(3.45), Inches(2.2), Inches(0.3))
    p_l = tb_lbl.text_frame.paragraphs[0]
    p_l.text = lbl
    p_l.alignment = PP_ALIGN.CENTER
    p_l.font.size = Pt(11)
    p_l.font.bold = True
    p_l.font.color.rgb = C_INK

add_card(s4, 0.8, 4.1, 5.6, 2.4, "What We Have Verified Hands-On", [
    "Hand-Tested 300 GSM Physical Sheet: Personally tested physical 300 GSM stone paper sheets — confirmed 100% water impermeability, exceptional tear endurance, and smooth texture.",
    "China Manufacturer Diligence: Evaluated technical data sheets, compounding formulas, and extrusion lines from established stone paper producers in China."
], bg_color=C_GREEN_BG, title_color=C_GREEN)

add_card(s4, 6.8, 4.1, 5.6, 2.4, "The Research Gap (What We Need to Test)", [
    "Converted Products Not Yet Tested: We have NOT yet manually tested finished products (cartons, mailers, bags) in Indian conditions.",
    "Engineering & Market Validation: We must import finished product samples from these manufacturers, have our engineering department dissect conversion mechanics, and test them with real Indian buyers before setting up our factory."
], bg_color=C_WARN_BG, border_color=C_WARN_BORDER, title_color=C_RUST)

# ================= SLIDE 5: The Grant Ask =================
s5 = prs.slides.add_slide(blank_layout)
set_slide_background(s5)
add_header(s5, "The Grant Ask — ₹1.5 Lakhs", "Import product samples, engineer conversion, test market", 5)

add_card(s5, 0.8, 1.6, 3.7, 4.8, "1. Product & Sample Import", [
    "Allocation: ₹85,000 (57%)",
    "Import physical samples of finished stone paper products: rigid cartons, e-commerce courier mailers, carry bags, and rolls (120–350 GSM) from verified Chinese manufacturers.",
    "Provides authentic, production-grade products for physical reverse-engineering and customer trials.",
    "Covers sample procurement, international freight, customs clearance, and delivery."
], title_color=C_RUST)

add_card(s5, 4.8, 1.6, 3.7, 4.8, "2. Engineering R&D & Machinery Trials", [
    "Allocation: ₹40,000 (27%)",
    "Our engineering team will analyze the imported products to reverse-engineer exact manufacturing parameters.",
    "Test die-cutting, scoring, creasing, and hot-melt/water-based glue bonding on Indian converting machinery.",
    "Run live test prints on Indian offset, flexo, and screen printing machines to calibrate drying and ink adhesion."
], title_color=RGBColor(217, 119, 6))

add_card(s5, 8.8, 1.6, 3.7, 4.8, "3. B2B Market Testing & Pre-Orders", [
    "Allocation: ₹25,000 (16%)",
    "Distribute imported sample product kits to 25+ enterprise packaging buyers (FMCG, e-commerce, stationery).",
    "Directly observe customer reception, touch-and-feel response, durability expectations, and willingness to pay.",
    "Convert pilot satisfaction into binding Letters of Intent (LOIs) and advance pilot purchase orders."
], title_color=C_GREEN)

# ================= SLIDE 6: Strategy =================
s6 = prs.slides.add_slide(blank_layout)
set_slide_background(s6)
add_header(s6, "Strategic Execution", "Why import and test before setting up the factory?", 6)

add_card(s6, 0.8, 1.6, 5.6, 4.8, "Typical Risky Approach", [
    "Building a ₹1.5 Cr+ manufacturing plant before testing market appetite.",
    "High upfront capex on machinery before knowing exact customer GSM & surface finish preferences.",
    "Risk of expensive machine downtime due to trial-and-error iterations on Indian printing presses and folding machines.",
    "Vulnerable to unverified pricing assumptions and customer resistance."
], subtitle="Premature Capex = High Risk", title_color=RGBColor(198, 40, 40))

add_card(s6, 6.8, 1.6, 5.6, 4.8, "Limepaper's Empirical Method", [
    "Engineering Blueprint: Our technical team examines how China manufactures these products, defining exact specs for domestic machinery.",
    "Real-World Market Validation: Put real products into buyers' hands to test customer acceptance, order volumes, and price tolerance.",
    "Pre-Sold Factory Capacity: Convert pilot feedback into signed LOIs — the factory opens with guaranteed orders.",
    "Eliminates 90% of industrial startup risk before committing to factory capex."
], subtitle="Testing First = De-risked Factory Setup", bg_color=C_GREEN_BG, title_color=C_GREEN)

# ================= SLIDE 7: Roadmap =================
s7 = prs.slides.add_slide(blank_layout)
set_slide_background(s7)
add_header(s7, "Implementation Roadmap", "From grant testing to domestic Rajasthan factory", 7)

rows = [
    ("Month 1 (Oct 2026)", "Sample Product Import", "Order and receive finished product samples (cartons, mailers, bags) and multi-GSM stone paper rolls from verified Chinese manufacturers."),
    ("Month 2 (Nov 2026)", "Engineering Analysis & Trials", "Engineering department analyzes product mechanics; conducts die-cutting, scoring, gluing, and print runs on Indian machinery."),
    ("Month 3 (Dec 2026)", "B2B Market Testing & LOIs", "Distribute sample kits to 25+ packaging procurement heads; test pricing and demand; secure 3–5 commercial LOIs / pilot POs."),
    ("Months 4–6 (Q1 2027)", "Domestic Factory Siting & Setup", "Calibrate domestic extrusion line specs for Rajasthan marble slurry; lease industrial site; install initial compounding & extrusion line."),
    ("Month 7+ (Q2 2027)", "Commercial Production", "Begin commercial stone paper extrusion, fulfilling pre-sold B2B supply contracts using 100% Rajasthan marble slurry waste.")
]

t_shape = s7.shapes.add_table(6, 3, Inches(0.8), Inches(1.6), Inches(11.7), Inches(4.8))
table = t_shape.table
table.columns[0].width = Inches(2.2)
table.columns[1].width = Inches(2.6)
table.columns[2].width = Inches(6.9)

headers = ["TIMELINE", "MILESTONE", "KEY ACTIVITIES & DELIVERABLES"]
for col_idx, h in enumerate(headers):
    cell = table.cell(0, col_idx)
    cell.text = h
    cell.fill.solid()
    cell.fill.fore_color.rgb = RGBColor(230, 225, 215)
    for p in cell.text_frame.paragraphs:
        p.font.bold = True
        p.font.size = Pt(11)
        p.font.color.rgb = C_INK

for row_idx, r in enumerate(rows):
    for col_idx, val in enumerate(r):
        cell = table.cell(row_idx + 1, col_idx)
        cell.text = val
        for p in cell.text_frame.paragraphs:
            p.font.size = Pt(11)
            p.font.color.rgb = C_INK
            if col_idx == 0:
                p.font.bold = True

# ================= SLIDE 8: Unit Economics =================
s8 = prs.slides.add_slide(blank_layout)
set_slide_background(s8)
add_header(s8, "Unit Economics", "40–50% cheaper materials than conventional paper", 8)

econ_rows = [
    ("Primary Raw Material", "₹32,000–60,000 (Virgin pulp)", "₹1,400–3,800 (Rajasthan marble slurry)"),
    ("Polymer / Resin Binder", "Negligible (chemical additives)", "₹16,900–21,800 (HDPE polymer)"),
    ("Process Water", "~200 tonnes / t + ETP treatment", "0 Litres (completely dry process)"),
    ("Energy Consumption", "~1,300–1,700 kWh/t + steam boiler", "~700 kWh/t (no boiler required)"),
    ("Total Material + Energy", "≈ ₹42,000–73,000+ / tonne", "≈ ₹24,000–32,000 / tonne")
]

t_econ = s8.shapes.add_table(6, 3, Inches(0.8), Inches(1.6), Inches(11.7), Inches(3.8))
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

add_card(s8, 0.8, 5.6, 11.7, 1.0, "Core Economic Advantage", [
    "Even with HDPE resin as the primary cost line, Limepaper delivers a 35–45% material cost advantage over virgin pulp paper, eliminates water treatment liabilities, and secures captive free slurry."
], bg_color=C_GREEN_BG, title_color=C_GREEN)

# ================= SLIDE 9: Market Opportunity =================
s9 = prs.slides.add_slide(blank_layout)
set_slide_background(s9)
add_header(s9, "Market Opportunity", "Surging demand with an open domestic market", 9)

stats = [
    ("$122.9M", "India Stone Paper Market by 2033 (8.8% CAGR)"),
    ("$1.34B", "Global Stone Paper Market by 2031"),
    ("0", "Active Domestic Mine-Mouth Extruders in India")
]
for idx, (num, lbl) in enumerate(stats):
    x = 0.8 + idx * 4.0
    s_card = s9.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(x), Inches(1.6), Inches(3.7), Inches(1.5))
    s_card.fill.solid()
    s_card.fill.fore_color.rgb = C_CARD_BG
    s_card.line.color.rgb = C_LINE
    tf_s = s_card.text_frame
    p_num = tf_s.paragraphs[0]
    p_num.text = num
    p_num.font.bold = True
    p_num.font.size = Pt(32)
    p_num.font.color.rgb = C_RUST
    p_num.alignment = PP_ALIGN.CENTER
    p_lbl = tf_s.add_paragraph()
    p_lbl.text = lbl
    p_lbl.font.size = Pt(11)
    p_lbl.font.color.rgb = C_SLATE
    p_lbl.alignment = PP_ALIGN.CENTER

add_card(s9, 0.8, 3.4, 5.6, 3.1, "Primary Target Segments", [
    "E-Commerce & Courier Packaging: Tear-resistant, waterproof mailers and protective carton wrap.",
    "Industrial Labels & Weatherproof Tags: High-margin, fastest-growing segment (7.6% CAGR).",
    "FMCG & Luxury Rigid Boxes: Sustainable drop-in packaging for cosmetics, confectionery & electronics."
])

add_card(s9, 6.8, 3.4, 5.6, 3.1, "Competitive White Space", [
    "Prior Player Inactive: Ston2pack, the only prior branded India player, has been dormant since 2022–23.",
    "Unoptimized Imports: Current Indian buyers rely on costly overseas imports with no technical support.",
    "Mine-Mouth Advantage: Limepaper is the first vertically integrated player based at the Rajasthan quarry mouth."
])

# ================= SLIDE 10: Team =================
s10 = prs.slides.add_slide(blank_layout)
set_slide_background(s10)
add_header(s10, "The Founding Team", "Lean execution backed by manufacturing mentorship", 10)

add_card(s10, 0.8, 1.6, 3.7, 4.8, "Raghav Agarwal", [
    "Role: Co-Founder — Product & Strategy",
    "Drives product design, China manufacturer diligence, and B2B corporate client outreach.",
    "Led technical diligence on marble slurry compounding and China supply-chain mapping.",
    "Committed full-time to building Limepaper into India's premier stone paper brand."
])

add_card(s10, 4.8, 1.6, 3.7, 4.8, "Navya Mathur", [
    "Role: Co-Founder — Brand & Market Research",
    "Manages enterprise client feedback protocols, brand architecture, and ESG compliance.",
    "Overseeing pilot kit distribution to 25+ packaging procurement heads.",
    "Committed full-time to clean-tech market adoption."
])

add_card(s10, 8.8, 1.6, 3.7, 4.8, "Sanjay Agarwal", [
    "Role: Operations Mentor — Packaging Veteran",
    "~4 years of hands-on carton and corrugated packaging factory-floor experience (2022–present).",
    "Brings established vendor relationships, machine operator oversight, and factory floor discipline.",
    "Guiding press trials, conversion analysis, and local factory commissioning in Rajasthan."
])

# ================= SLIDE 11: Closing Ask =================
s11 = prs.slides.add_slide(blank_layout)
set_slide_background(s11)
add_header(s11, "Catalyzing Clean-Tech Innovation", "Why the ₹1.5L Ideathon Grant Matters", 11)

add_card(s11, 0.8, 1.6, 5.6, 4.2, "Immediate Impact of ₹1.5L Grant", [
    "Imports physical finished product samples (cartons, mailers, bags) and rolls from verified Chinese manufacturers.",
    "Enables engineering department to analyze domestic manufacturing specs and run trials on Indian machinery.",
    "Tests real products with 25+ corporate packaging buyers to validate market appetite and secure LOIs."
])

add_card(s11, 6.8, 1.6, 5.6, 4.2, "Long-Term Industrial Transformation", [
    "Provides the exact empirical blueprint to build Rajasthan's first circular stone-paper plant.",
    "Permanently upcycles millions of tonnes of hazardous marble slurry into high-value products.",
    "Replaces tree-cutting and water pollution with 100% dry, circular clean technology."
], bg_color=C_GREEN_BG, title_color=C_GREEN)

tb11_ask = s11.shapes.add_textbox(Inches(0.8), Inches(6.0), Inches(11.7), Inches(0.6))
p_a11 = tb11_ask.text_frame.paragraphs[0]
p_a11.text = "Grant Requested: ₹1,50,000 (₹1.5 Lakhs)   •   Contact: raghav@limepaper.in   •   Pushkar & Kishangarh, Rajasthan"
p_a11.font.bold = True
p_a11.font.size = Pt(14)
p_a11.font.color.rgb = C_RUST

prs.save(str(OUTPUT_PATH))
print(f"Successfully generated {OUTPUT_PATH}")
