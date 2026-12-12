import streamlit as st
import requests
from PIL import Image
from io import BytesIO

st.set_page_config(
    page_title="Flower AI Classifier",
    page_icon="🌸",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------- PREMIUM PURPLE / PINK THEME ----------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Poppins', sans-serif;
}
.stApp {
    background: linear-gradient(135deg, #100b2e 0%, #211044 48%, #35134b 100%);
    color: #f8f3ff;
}
header[data-testid="stHeader"] { background: rgba(16, 11, 46, 0.85); }
section[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #1b123c 0%, #2c1550 100%);
    border-right: 1px solid rgba(231, 174, 255, .18);
}
section[data-testid="stSidebar"] * { color: #f8efff !important; }
.hero {
    padding: 34px 38px;
    border-radius: 25px;
    background: linear-gradient(115deg, rgba(128, 67, 190, .42), rgba(224, 83, 157, .22));
    border: 1px solid rgba(240, 197, 255, .25);
    box-shadow: 0 16px 45px rgba(0,0,0,.22);
    margin-bottom: 24px;
}
.hero h1 { color: #fff; font-size: 2.45rem; font-weight: 800; margin: 0; }
.hero p { color: #eadcff; font-size: 1rem; margin: 8px 0 0 0; }
.section-title { color: #f5c8ff; font-size: 1.25rem; font-weight: 700; margin: 12px 0; }
.panel {
    background: rgba(255,255,255,.075);
    border: 1px solid rgba(238,208,255,.18);
    padding: 22px;
    border-radius: 20px;
    box-shadow: 0 10px 30px rgba(0,0,0,.14);
}
.metric {
    background: linear-gradient(135deg, rgba(173,103,230,.28), rgba(239,106,173,.18));
    border: 1px solid rgba(255,255,255,.2);
    padding: 20px;
    border-radius: 18px;
    text-align: center;
}
.metric-label { color: #e7d5ff; font-size: .9rem; }
.metric-value { color: #fff; font-size: 1.65rem; font-weight: 800; }
div.stButton > button {
    background: linear-gradient(90deg, #a855f7, #ec4899);
    color: white; border: 0; border-radius: 13px;
    padding: .7rem 1.4rem; font-weight: 700;
    width: 100%; transition: .2s ease;
}
div.stButton > button:hover {
    border: 1px solid #fff; color: white;
    box-shadow: 0 6px 22px rgba(236,72,153,.35);
}
[data-testid="stFileUploader"] {
    background: rgba(255,255,255,.07);
    border: 1px dashed rgba(232,190,255,.55);
    border-radius: 16px;
    padding: 12px;
}
[data-testid="stFileUploader"] * { color: #f8efff !important; }
.stTextInput input {
    background: rgba(255,255,255,.10) !important;
    color: white !important;
    border: 1px solid rgba(230,190,255,.35) !important;
    border-radius: 10px !important;
}
.stProgress > div > div { background: linear-gradient(90deg,#a855f7,#ec4899); }
div[data-testid="stAlert"] { border-radius: 14px; }
footer { visibility: hidden; }
.small-note { color: #cbb8e8; font-size: .82rem; text-align: center; margin-top: 30px; }
</style>
""", unsafe_allow_html=True)

# ---------- SIDEBAR ----------
with st.sidebar:
    st.markdown("## 🌺 Flower AI")
    st.markdown("Your intelligent flower recognition app")
    st.markdown("---")
    st.markdown("### ⚙️ API Settings")
    api_url = st.text_input(
        "Backend API URL",
        value="",
        placeholder="Paste your live Render API URL here"
    ).strip().rstrip("/")
    st.caption("Enter the URL of your deployed FastAPI backend.")
    if st.button("Check API Connection"):
        if not api_url:
            st.warning("Please enter your actual API URL first.")
        else:
            try:
                response = requests.get(f"{api_url}/health", timeout=20)
                response.raise_for_status()
                st.success("API connection successful!")
                st.json(response.json())
            except Exception as e:
                st.error(f"Could not connect: {e}")
    st.markdown("---")
    st.markdown("### 🌼 Supported Flowers")
    for flower in ["Daisy", "Dandelion", "Rose", "Sunflower", "Tulip"]:
        st.markdown(f"• {flower}")
    st.markdown("---")
    st.caption("Deep Learning • CNN • Image Classification")

# ---------- MAIN ----------
st.markdown("""
<div class="hero">
  <h1>🌸 Flower Classification</h1>
  <p>Discover the flower in your image using a Convolutional Neural Network.</p>
</div>
""", unsafe_allow_html=True)

left, right = st.columns([1.05, 0.95], gap="large")

with left:
    st.markdown('<div class="section-title">📤 Upload a flower image</div>', unsafe_allow_html=True)
    st.markdown('<div class="panel">', unsafe_allow_html=True)
    uploaded_file = st.file_uploader(
        "Choose a flower photo",
        type=["jpg", "jpeg", "png", "webp"],
        help="Upload a clear image of one flower."
    )
    if uploaded_file:
        image = Image.open(uploaded_file).convert("RGB")
        st.image(image, caption="Your uploaded image", use_container_width=True)
    else:
        st.markdown(
            "<div style='text-align:center;padding:48px 10px;color:#d9c5f4;'>"
            "<div style='font-size:3.2rem;'>🌷 🌹 🌻</div>"
            "<b>Your flower image will appear here</b><br>"
            "<span style='font-size:.85rem;'>JPG, JPEG, PNG or WEBP</span></div>",
            unsafe_allow_html=True
        )
    st.markdown('</div>', unsafe_allow_html=True)

with right:
    st.markdown('<div class="section-title">🔍 AI Prediction</div>', unsafe_allow_html=True)
    st.markdown('<div class="panel">', unsafe_allow_html=True)
    st.write("Upload an image and click the button to let the CNN model identify the flower.")
    predict_clicked = st.button("✨ Predict Flower", disabled=uploaded_file is None)
    st.markdown("<br>", unsafe_allow_html=True)

    if predict_clicked:
        if not api_url:
            st.error("Please add your actual live API URL in the sidebar.")
        else:
            try:
                with st.spinner("AI is analysing your flower..."):
                    uploaded_file.seek(0)
                    files = {"file": (uploaded_file.name, uploaded_file.getvalue(), uploaded_file.type)}
                    response = requests.post(f"{api_url}/predict", files=files, timeout=90)
                    response.raise_for_status()
                    result = response.json()

                flower = str(result.get("predicted_flower", "Unknown")).replace("_", " ").title()
                confidence = float(result.get("confidence", 0))
                st.markdown(
                    f"""<div class="metric">
                    <div class="metric-label">PREDICTED FLOWER</div>
                    <div class="metric-value">🌺 {flower}</div>
                    <div class="metric-label">Confidence: {confidence:.2f}%</div>
                    </div>""",
                    unsafe_allow_html=True
                )

                probs = result.get("all_probabilities", {})
                if probs:
                    st.markdown("#### 📊 Class probabilities")
                    for name, value in sorted(probs.items(), key=lambda x: float(x[1]), reverse=True):
                        score = float(value)
                        # API may return either 0-1 probabilities or percentages
                        fraction = score / 100 if score > 1 else score
                        st.write(f"**{str(name).title()}** — {score:.2f}" + ("%" if score > 1 else ""))
                        st.progress(max(0.0, min(1.0, fraction)))
            except requests.exceptions.RequestException as e:
                st.error(f"API request failed: {e}")
                st.info("Check that your FastAPI backend is running and that the URL is correct.")
            except Exception as e:
                st.error(f"Something went wrong: {e}")
    st.markdown('</div>', unsafe_allow_html=True)

st.markdown(
    '<div class="small-note">Built with Streamlit • FastAPI • TensorFlow / CNN</div>',
    unsafe_allow_html=True
)
