from pathlib import Path
from urllib.parse import quote
import base64

import streamlit as st

# ============================================================
# SR AGENT STUDIO | Business-friendly AI automation landing page
# Run locally: streamlit run app.py
# ============================================================

st.set_page_config(
    page_title="SR Agent Studio | Smart AI for Business",
    page_icon="✨",
    layout="wide",
    initial_sidebar_state="collapsed",
)

ROOT = Path(__file__).parent
IMAGE_DIR = ROOT / "images"

# Add your real details here before publishing.
WHATSAPP_NUMBER = ""  # Example: 919876543210 (country code + number, digits only)
BUSINESS_EMAIL = "hello@example.com"

st.markdown(
    """
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&family=Manrope:wght@500;600;700;800&display=swap" rel="stylesheet">
    <style>
    :root {
      --ink:#202b45; --muted:#66738a; --paper:#f7f8fc; --white:#fff;
      --purple:#7057d9; --teal:#159f9a; --coral:#ef7894; --gold:#e9a744;
      --blue:#548fe0; --line:#e8ecf4;
    }
    html, body, [class*="css"] { font-family:'DM Sans',sans-serif; }
    .stApp { background:var(--paper); color:var(--ink); }
    .block-container { max-width:1240px; padding-top:1.1rem; padding-bottom:3.2rem; }
    h1,h2,h3,h4 { font-family:'Manrope',sans-serif !important; }
    p { line-height:1.8 !important; }
    .brandbar { display:flex; align-items:center; justify-content:space-between; gap:20px;
      background:#fff; border:1px solid var(--line); border-radius:22px;
      padding:20px 26px; margin-bottom:26px; box-shadow:0 8px 28px rgba(32,43,69,.05); }
    .brandname { font-family:'Manrope',sans-serif; font-size:clamp(30px,4vw,48px);
      line-height:1.05; letter-spacing:-1.8px; font-weight:800; color:#202b45; }
    .brandname .sr { color:#7057d9; } .brandname .studio { color:#159f9a; }
    .brandline { margin-top:8px; color:#78849a; font-size:12px; font-weight:800; letter-spacing:2px; }
    .brand-pill { background:#f1efff; color:#644cc6; border-radius:30px; padding:10px 15px;
      font-size:12px; font-weight:800; letter-spacing:.8px; white-space:nowrap; }
    .hero { overflow:hidden; border-radius:30px; padding:62px 54px; color:white; margin-bottom:34px;
      background:radial-gradient(circle at 85% 20%,rgba(255,255,255,.23),transparent 24%),
      radial-gradient(circle at 10% 100%,rgba(255,255,255,.14),transparent 30%),
      linear-gradient(115deg,#263c73 0%,#7057d9 54%,#df789e 100%);
      box-shadow:0 18px 45px rgba(76,70,150,.18); }
    .hero-kicker { display:inline-block; border:1px solid rgba(255,255,255,.35);
      background:rgba(255,255,255,.13); border-radius:30px; padding:9px 15px;
      font-size:12px; font-weight:800; letter-spacing:1.3px; }
    .hero h1 { color:#fff !important; font-size:clamp(38px,5.2vw,64px) !important;
      font-weight:800 !important; line-height:1.12 !important; letter-spacing:-1.8px;
      margin:22px 0 16px !important; max-width:850px; }
    .hero-copy { color:#f3f1ff; font-size:18px; max-width:730px; margin-bottom:20px; }
    .hero-telugu { color:#fff; font-size:15px; font-weight:600; margin-top:22px; }
    .hero-small { color:#f3f1ff; font-size:13px; margin-top:20px; opacity:.9; }
    .section { padding:28px 0 12px; }
    .eyebrow { color:var(--purple); text-transform:uppercase; letter-spacing:2px;
      font-size:12px; font-weight:800; margin-bottom:9px; }
    .section-title { color:var(--ink); font-family:'Manrope',sans-serif;
      font-size:clamp(27px,3vw,38px); font-weight:800; line-height:1.22;
      letter-spacing:-.8px; margin-bottom:10px; }
    .section-sub { color:var(--muted); max-width:780px; font-size:16px; margin-bottom:24px; }
    .feature { background:#fff; border:1px solid var(--line); border-radius:20px; padding:24px;
      min-height:185px; box-shadow:0 8px 25px rgba(32,43,69,.045); }
    .feature-icon { font-size:28px; margin-bottom:13px; }
    .feature h3 { font-size:19px; font-weight:800; color:var(--ink); margin:0 0 9px; }
    .feature p { font-size:14px; color:var(--muted); margin:0; }
    .industry { border-radius:18px; padding:17px 8px; min-height:102px; text-align:center;
      font-weight:800; color:#34405a; border:1px solid rgba(32,43,69,.04); }
    .industry .emoji { font-size:26px; margin-bottom:7px; }
    .example-card { background:#fff; border:1px solid var(--line); border-radius:20px;
      overflow:hidden; box-shadow:0 9px 26px rgba(32,43,69,.06); height:100%; }
    .example-card img { display:block; width:100%; height:165px; object-fit:cover; }
    .example-body { padding:18px 17px 20px; }
    .example-tag { display:inline-block; color:#7057d9; background:#f1efff; border-radius:20px;
      padding:5px 9px; font-size:9px; font-weight:800; letter-spacing:.7px; margin-bottom:10px; }
    .example-body h3 { color:var(--ink); font-size:18px; font-weight:800; line-height:1.3; margin:0 0 9px; }
    .example-subhead { color:#159f9a; font-size:13px; font-weight:800; margin-bottom:8px; }
    .example-body p { color:var(--muted); font-size:13px; margin:0 0 13px; }
    .sample-quote { background:#f6f3ff; border-left:3px solid #7057d9; border-radius:9px;
      color:#514b6e; padding:11px 12px; font-size:12px; line-height:1.65; }
    .sample-note { color:#8a93a4; font-size:11px; margin-top:12px; }
    .step { background:#fff; border:1px solid var(--line); border-radius:18px; padding:22px; min-height:160px; }
    .step-no { color:#ef7894; font-size:12px; font-weight:800; letter-spacing:1.5px; }
    .step h3 { color:var(--ink); font-size:18px; font-weight:800; margin:9px 0; }
    .step p { color:var(--muted); font-size:14px; margin:0; }
    .cta { background:linear-gradient(110deg,#159f9a,#548fe0 56%,#7057d9); border-radius:26px;
      padding:40px; color:#fff; margin:36px 0 24px; }
    .cta h2 { color:#fff !important; font-size:clamp(27px,3.5vw,38px) !important;
      font-weight:800 !important; margin:10px 0 !important; }
    .cta p { color:#effcff; margin:0 0 10px; }
    .footer { text-align:center; color:#7c8799; padding:25px 0 5px; font-size:13px; }
    div.stButton > button, div.stFormSubmitButton > button { border-radius:12px; font-weight:800;
      min-height:46px; border:0; background:#7057d9; color:white; }
    div.stButton > button:hover, div.stFormSubmitButton > button:hover { background:#5b43c2; color:white; border:0; }
    @media(max-width:1050px) { .example-card img { height:145px; } }
    @media(max-width:700px) {
      .brandbar { padding:17px; align-items:flex-start; flex-direction:column; }
      .brand-pill { white-space:normal; } .hero { padding:38px 24px; }
      .example-card img { height:210px; } .cta { padding:28px 22px; }
      .block-container { padding-left:1rem; padding-right:1rem; }
    }
    </style>
    """,
    unsafe_allow_html=True,
)

def section_heading(eyebrow: str, title: str, subtitle: str = "") -> None:
    """Render a consistently spaced section heading."""
    st.markdown(
        f'<div class="section"><div class="eyebrow">{eyebrow}</div>'
        f'<div class="section-title">{title}</div>'
        f'<div class="section-sub">{subtitle}</div></div>',
        unsafe_allow_html=True,
    )

def local_image_data(filename: str) -> str:
    # Return a self-contained SVG data URL, even if the images folder is missing.
    path = IMAGE_DIR / filename

    # Use the included local illustration whenever it is available.
    if path.is_file():
        svg_bytes = path.read_bytes()
    else:
        # Fallback illustration: copying only app.py will no longer crash.
        fallback_art = {
            "boutique.svg": ("BOUTIQUE", "#7658c9", "#f7d7e6"),
            "beauty_salon.svg": ("BEAUTY SALON", "#159f9a", "#ffe2d2"),
            "cake_shop.svg": ("CAKE SHOP", "#ef7894", "#fff2c9"),
            "real_estate.svg": ("REAL ESTATE", "#548fe0", "#dcecff"),
            "gym_fitness.svg": ("GYM & FITNESS", "#159f9a", "#d8f4e9"),
        }
        label, accent, background = fallback_art.get(
            filename, ("SR AGENT STUDIO", "#7057d9", "#eeeaff")
        )
        svg = (
            '<svg xmlns="http://www.w3.org/2000/svg" width="900" height="560" viewBox="0 0 900 560">'
            '<defs><linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">'
            f'<stop stop-color="{background}"/><stop offset="1" stop-color="#ffffff"/></linearGradient></defs>'
            '<rect width="900" height="560" rx="34" fill="url(#bg)"/>'
            '<circle cx="450" cy="245" r="145" fill="#ffffff" opacity=".72"/>'
            f'<rect x="290" y="155" width="320" height="205" rx="34" fill="{accent}" opacity=".92"/>'
            '<circle cx="450" cy="255" r="70" fill="#ffffff" opacity=".9"/>'
            f'<path d="M415 255 L440 280 L490 220" fill="none" stroke="{accent}" stroke-width="18" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<text x="450" y="445" text-anchor="middle" font-family="Arial,sans-serif" font-size="38" font-weight="700" fill="#263451">{label}</text>'
            '<text x="450" y="490" text-anchor="middle" font-family="Arial,sans-serif" font-size="20" fill="#66738a">AI BUSINESS EXAMPLE</text>'
            '</svg>'
        )
        svg_bytes = svg.encode("utf-8")

    encoded = base64.b64encode(svg_bytes).decode("ascii")
    return f"data:image/svg+xml;base64,{encoded}"


# Brand header
st.markdown(
    """
    <div class="brandbar">
      <div>
        <div class="brandname"><span class="sr">SR</span> Agent <span class="studio">Studio</span></div>
        <div class="brandline">AI AGENTS &nbsp;•&nbsp; SMART AUTOMATION &nbsp;•&nbsp; BUSINESS GROWTH</div>
      </div>
      <div class="brand-pill">SMARTER WORK STARTS HERE ✨</div>
    </div>
    """,
    unsafe_allow_html=True,
)

# Hero
st.markdown(
    """
    <section class="hero">
      <div class="hero-kicker">✨ YOUR BUSINESS DESERVES A SMART HELPER</div>
      <h1>Make Everyday Business Work Easier with AI.</h1>
      <div class="hero-copy">
        We create helpful AI agents that answer customer questions, organise enquiries
        and support daily tasks — giving you more time to grow your business.
      </div>
      <div class="hero-telugu">మీ రోజువారీ పనులు సులభం. మీ బిజినెస్ ఎదుగుదలకు ఎక్కువ సమయం.</div>
      <div class="hero-small">Easy to understand &nbsp;•&nbsp; Designed around your business &nbsp;•&nbsp; Simple to get started</div>
    </section>
    """,
    unsafe_allow_html=True,
)

section_heading(
    "What we can do",
    "One smart assistant. Many helpful tasks.",
    "Simple AI solutions for business owners. No complicated language — just useful support for everyday work.",
)
features = [
    ("🤖", "Customer Questions", "Give quick answers to common questions about your products, services, prices and timings."),
    ("📅", "Appointment Requests", "Let customers ask for appointments and share the details you need."),
    ("💬", "Enquiry Follow-up", "Collect customer details and help you keep track of new enquiries."),
    ("🗂️", "Daily Tasks", "Organise routine information, reminders and repeated work."),
]
feature_cols = st.columns(4, gap="large")
for col, (emoji, title, description) in zip(feature_cols, features):
    with col:
        st.markdown(
            f'<div class="feature"><div class="feature-icon">{emoji}</div>'
            f'<h3>{title}</h3><p>{description}</p></div>',
            unsafe_allow_html=True,
        )

section_heading(
    "Who we help",
    "Useful for all kinds of businesses",
    "Whether you run a small shop or a growing service business, we can explore where AI can help.",
)
industries = [
    ("👗", "Boutiques", "#fff0f5"), ("💇", "Beauty Salons", "#fff2e8"),
    ("🧁", "Cake Shops", "#fff8df"), ("🏡", "Real Estate", "#eaf3ff"),
    ("🏋️", "Gyms", "#e8f7f1"), ("🦷", "Dental Clinics", "#f0edff"),
]
industry_cols = st.columns(6, gap="small")
for col, (emoji, title, background) in zip(industry_cols, industries):
    with col:
        st.markdown(
            f'<div class="industry" style="background:{background}">'
            f'<div class="emoji">{emoji}</div>{title}</div>',
            unsafe_allow_html=True,
        )

section_heading(
    "Five business examples",
    "Imagine what an AI helper could do for you",
    "Five easy examples to show how AI support may fit different businesses.",
)
examples = [
    {
        "name": "Boutique",
        "image": "boutique.svg",
        "tag": "FASHION & RETAIL",
        "subhead": "More time for your customers",
        "description": "Answer questions about dresses, sizes, prices and store timings. Collect customer requests while you help shoppers.",
        "quote": "“Customers can get quick answers about new collections, even when the shop is busy.”",
    },
    {
        "name": "Beauty Salon",
        "image": "beauty_salon.svg",
        "tag": "BEAUTY & WELLNESS",
        "subhead": "Simpler appointment requests",
        "description": "Help customers explore services, ask about prices and request appointment times without waiting for a reply.",
        "quote": "“Appointment enquiries are easier to organise, so I can focus on my clients.”",
    },
    {
        "name": "Cake Shop",
        "image": "cake_shop.svg",
        "tag": "FOOD & BAKERY",
        "subhead": "Collect cake order details",
        "description": "Collect flavour, size, design, delivery date and contact details for custom cake enquiries.",
        "quote": "“I can collect the important order details before I call the customer.”",
    },
    {
        "name": "Real Estate",
        "image": "real_estate.svg",
        "tag": "PROPERTY & REAL ESTATE",
        "subhead": "Organise buyer enquiries",
        "description": "Ask buyers about budget, preferred location and property type, then organise their details for follow-up.",
        "quote": "“It is easier to understand what each buyer is looking for.”",
    },
    {
        "name": "Gym & Fitness",
        "image": "gym_fitness.svg",
        "tag": "HEALTH & FITNESS",
        "subhead": "Support new members",
        "description": "Share membership information, class timings and collect requests for trial sessions.",
        "quote": "“New members can find basic information without waiting for us to become free.”",
    },
]
card_cols = st.columns(5, gap="medium")
for col, item in zip(card_cols, examples):
    with col:
        image_data = local_image_data(item["image"])
        st.markdown(
            f'<div class="example-card">'
            f'<img src="{image_data}" alt="{item["name"]} business illustration">'
            f'<div class="example-body">'
            f'<div class="example-tag">{item["tag"]}</div>'
            f'<h3>{item["name"]}</h3>'
            f'<div class="example-subhead">{item["subhead"]}</div>'
            f'<p>{item["description"]}</p>'
            f'<div class="sample-quote">{item["quote"]}</div>'
            f'</div></div>',
            unsafe_allow_html=True,
        )

st.markdown(
    '<div class="sample-note">Note: These quote-style lines are illustrative examples, not reviews from real customers. Replace them with genuine customer feedback before publishing them as testimonials.</div>',
    unsafe_allow_html=True,
)

section_heading("How it works", "Getting started is simple")
steps = [
    ("01", "Tell us about your work", "Tell us which tasks take too much time in your business."),
    ("02", "We plan your AI helper", "We suggest a simple solution based on your needs."),
    ("03", "Put it to work", "Start using the workflow and improve it as your business grows."),
]
step_cols = st.columns(3, gap="large")
for col, (number, title, description) in zip(step_cols, steps):
    with col:
        st.markdown(
            f'<div class="step"><div class="step-no">STEP {number}</div>'
            f'<h3>{title}</h3><p>{description}</p></div>',
            unsafe_allow_html=True,
        )

st.markdown(
    """
    <div class="cta">
      <div style="font-size:12px;font-weight:800;letter-spacing:2px;">LET'S MAKE BUSINESS EASIER</div>
      <h2>Ready to explore AI for your business?</h2>
      <p>Tell us what you want to make easier. We’ll help you find a practical next step.</p>
      <div style="font-weight:700;">మీ బిజినెస్‌కు AI ఎలా ఉపయోగపడుతుందో తెలుసుకుందాం.</div>
    </div>
    """,
    unsafe_allow_html=True,
)
section_heading(
    "Contact us",
    "Let’s talk about your business",
    "Share a few details and tell us what kind of help you are looking for.",
)

with st.form("sr_agent_studio_enquiry", clear_on_submit=False):
    left, right = st.columns(2, gap="large")
    with left:
        customer_name = st.text_input("Your name")
        business_name = st.text_input("Business name")
    with right:
        contact = st.text_input("Email address or phone number")
        business_type = st.selectbox(
            "Your business",
            [
                "Boutique", "Beauty Salon", "Cake Shop / Bakery", "Real Estate",
                "Gym / Fitness", "Dental Clinic / Hospital", "Restaurant / Cafe", "Other",
            ],
        )
    requirement = st.text_area(
        "What would you like to make easier?",
        placeholder="Example: I want to answer customer questions and collect appointment requests.",
        height=120,
    )
    submitted = st.form_submit_button("Prepare my enquiry", use_container_width=True)

if submitted:
    if not customer_name.strip() or not contact.strip():
        st.error("Please enter your name and a way to contact you.")
    else:
        body = (
            f"Hello SR Agent Studio,%0A"
            f"My name: {customer_name}%0A"
            f"Business: {business_name}%0A"
            f"Contact: {contact}%0A"
            f"Business type: {business_type}%0A"
            f"Requirement: {requirement}"
        )
        st.success("Your enquiry details are ready. Choose how you would like to contact us.")
        if BUSINESS_EMAIL and BUSINESS_EMAIL != "hello@example.com":
            st.link_button(
                "Send by email",
                f"mailto:{BUSINESS_EMAIL}?subject={quote('SR Agent Studio enquiry')}&body={body}",
                use_container_width=True,
            )
        if WHATSAPP_NUMBER:
            st.link_button(
                "Send on WhatsApp",
                f"https://wa.me/{WHATSAPP_NUMBER}?text={body}",
                use_container_width=True,
            )
        if BUSINESS_EMAIL == "hello@example.com" and not WHATSAPP_NUMBER:
            st.info("Website owner: add your real email or WhatsApp number near the top of app.py.")

st.markdown(
    """
    <div class="footer">
      <div style="font-family:Manrope,sans-serif;font-size:25px;font-weight:800;color:#263451;margin-bottom:7px;">
        <span style="color:#7057d9;">SR</span> Agent <span style="color:#159f9a;">Studio</span>
      </div>
      Smart AI support for everyday business growth.<br>
      © 2026 SR Agent Studio. All rights reserved.
    </div>
    """,
    unsafe_allow_html=True,
)
