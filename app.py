import streamlit as st
from mvp.mvp_pipeline import SummarizationPipeline
from dotenv import load_dotenv
import os

try:
    import PyPDF2
except ImportError:
    st.warning("Install PyPDF2 for PDF support: pip install PyPDF2")

# ENV setup
load_dotenv()
hf_key = os.getenv("HF_API_KEY")
groq_key = os.getenv("GROQ_API_KEY")

st.set_page_config(
    page_title="TextMorph–Text Summarization and Paraphrasing",
    page_icon="🧠",
    layout="wide"
)

# Custom CSS (no input-card/output-card blocks)
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Poppins:wght@400;600;700&display=swap');
body {
    background: linear-gradient(120deg, #fdfbfb 0%, #ebedee 100%);
    font-family: 'Poppins',sans-serif;
}
.block-container {
    padding-top: 2.7rem !important;
}
.headline {
    font-size: 2.18rem;
    font-weight: 700;
    color: #00796b;
    text-align: center;
    margin: 32px 0 16px 0;
    letter-spacing: 1px;
    min-height: 60px;
    word-break: break-word;
    white-space: pre-line;
    line-height: 1.23;
}
.section-title {
    font-size: 1.45rem;
    font-weight: 700;
    color: #00897b;
    margin-top:0;
    margin-bottom: 0.8rem;
}
.stButton > button, .copy-btn {
    background: linear-gradient(91deg, #00796b 60%, #00bfae 100%);
    color: white;
    padding: 12px 32px;
    font-size: 1.1rem;
    border-radius: 9999px;
    border: none;
    font-weight: 600;
    margin: 0 12px 1.3rem 0;
    transition: background 0.22s, box-shadow 0.22s;
}
.stButton > button:hover, .copy-btn:hover {
    background: linear-gradient(89deg, #00bfae 60%, #00796b 100%);
    box-shadow: 0 4px 20px 0 rgba(0,100,100,0.10);
}
.stTextArea > div > textarea {
    border-radius: 14px !important;
    border: 1.5px solid #c9dee3 !important;
    font-size: 1.1rem !important;
    padding: 17px !important;
    min-height: 120px !important;
}
.wordcount {
    color: #21a098;
    font-size: 1rem;
    font-family: monospace;
    margin-top: -8px;
    margin-bottom: 8px;
}
.upload-note {
    color: #00897b;
    font-size: 16px;
    font-weight: 500;
    margin-bottom: 4px;
    margin-top: 12px;
}
.footer {
    color: #b2b2b2;
    font-size: 16px;
    text-align: center;
    margin-top: 25px;
    margin-bottom: 8px;
    letter-spacing: 0.03em;
}
</style>
""", unsafe_allow_html=True)

st.markdown('<div class="headline">🤖 TextMorph–Text Summarization and Paraphrasing 📝</div>', unsafe_allow_html=True)

# --- Sidebar options ---
st.sidebar.header("⚙️ Options")
method = st.sidebar.radio(
    "Summarization Method",
    ["Abstractive", "Extractive"],
    help="Choose summarization style."
)
length = st.sidebar.select_slider(
    "Summary Length",
    options=["short", "medium", "long"],
    value="medium",
    help="Length of generated summary"
)

input_col, output_col = st.columns([1, 1])

input_text = ""
file_uploaded = False

with input_col:
    st.markdown('<span class="section-title">✍️ Input</span>', unsafe_allow_html=True)

    # BUTTONS ROW
    btn_col1, btn_col2 = st.columns([1, 1])
    with btn_col1:
        summarize_btn = st.button("✨ Summarize")
    with btn_col2:
        paraphrase_btn = st.button("♻️ Paraphrase")

    # TEXT AREA
    text_input = st.text_area(
        "Enter text to summarize",
        placeholder="Paste your text here…",
        height=120
    )
    input_text = text_input  # No file upload yet

    st.markdown(f"<div class='wordcount'>Enhanced word count: {len(input_text.split()) if input_text else 0}</div>", unsafe_allow_html=True)

    # FILE UPLOAD BELOW TEXT
    st.markdown('<span class="upload-note">Upload a text or PDF file (optional):</span>', unsafe_allow_html=True)
    uploaded_file = st.file_uploader(
        "Upload a text (.txt) or PDF (.pdf) file",
        type=["txt", "pdf"],
        label_visibility="collapsed"
    )
    if uploaded_file is not None:
        file_uploaded = True
        if uploaded_file.type == "application/pdf":
            try:
                pdf = PyPDF2.PdfReader(uploaded_file)
                all_text = []
                for page in pdf.pages:
                    all_text.append(page.extract_text() or "")
                input_text = "\n".join(all_text)
                st.success(f"Loaded PDF: '{uploaded_file.name}', {len(input_text.split())} words")
            except Exception as e:
                st.error("Could not read PDF. Please ensure it is not protected and try again.")
                input_text = ""
        elif uploaded_file.type == "text/plain":
            input_text = uploaded_file.read().decode("utf-8")
            st.success(f"Loaded TXT: '{uploaded_file.name}', {len(input_text.split())} words")

with output_col:
    st.markdown('<span class="section-title">📄 Output</span>', unsafe_allow_html=True)
    if not hf_key or hf_key.strip() == "":
        st.error("❗ Hugging Face API key missing in environment. Please set HF_API_KEY in your .env file.")
    else:
        pipeline = SummarizationPipeline(hf_api_key=hf_key, groq_api_key=groq_key if groq_key else None)
        if summarize_btn and input_text and input_text.strip():
            with st.spinner("Generating summary..."):
                summary = pipeline.summarize(input_text, method=method.lower(), length=length)
            st.subheader("Summary")
            st.text_area("Summary output", summary, height=150)
            st.markdown(f"<div class='wordcount'>Summary word count: {len(summary.split()) if summary else 0}</div>", unsafe_allow_html=True)
            st.components.v1.html(
                f"""<button class="copy-btn" onclick="navigator.clipboard.writeText(`{summary}`)">📋 Copy Summary</button>""",
                height=48)
            st.download_button("💾 Download Summary", data=summary, file_name="summary.txt", mime="text/plain")
        if paraphrase_btn and input_text and input_text.strip():
            with st.spinner("Generating paraphrases..."):
                paraphrases_raw = pipeline.paraphrase(input_text)
            paraphrases_list = paraphrases_raw.split("\n\n")
            st.subheader("Paraphrased Versions")
            for i, p in enumerate(paraphrases_list, 1):
                st.markdown(f"**Version {i}:**")
                st.write(p)
            total_words = sum(len(p.split()) for p in paraphrases_list)
            st.markdown(f"<div class='wordcount'>Total paraphrase word count: {total_words}</div>", unsafe_allow_html=True)
            paraphrase_text_combined = "\n\n".join(paraphrases_list).replace("`", "'")
            st.components.v1.html(
                f"""<button class="copy-btn" onclick="navigator.clipboard.writeText(`{paraphrase_text_combined}`)">📋 Copy Paraphrases</button>""",
                height=48)
            st.download_button("💾 Download Paraphrases", data=paraphrases_raw, file_name="paraphrases.txt", mime="text/plain")

st.markdown('<div class="footer">Powered by Streamlit · 2025</div>', unsafe_allow_html=True)
