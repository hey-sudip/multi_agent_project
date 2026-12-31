import streamlit as st
from src.pipelines.pipeline import run_research_pipeline

# ---------------- Page Config ----------------
st.set_page_config(
    page_title="AI Research Agent",
    page_icon="🔎",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ---------------- Custom CSS ----------------
st.markdown("""
<style>
    .stApp {
        background: linear-gradient(135deg, #0f0f1a 0%, #16162e 50%, #0f0f1a 100%);
    }
    .main-title {
        font-size: 3rem;
        font-weight: 800;
        background: linear-gradient(90deg, #a78bfa, #60a5fa, #34d399);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 0;
        line-height: 1.2;
    }
    .subtitle {
        color: #9ca3af;
        font-size: 1.05rem;
        margin-bottom: 2rem;
    }
    div[data-testid="stTextInput"] input {
        background-color: #1e1e35;
        border: 1px solid #3b3b5c;
        border-radius: 12px;
        color: white;
        padding: 14px;
    }
    div[data-testid="stButton"] button {
        border-radius: 12px;
        font-weight: 700;
    }
    button[kind="primary"] {
        background: linear-gradient(90deg, #7c3aed, #2563eb) !important;
        border: none !important;
        color: white !important;
    }
    .creator {
        text-align: center;
        color: #9ca3af;
        font-size: 0.9rem;
        margin-top: 3rem;
        padding-top: 1.5rem;
        border-top: 1px solid #2e2e4a;
    }
    .creator b {
        background: linear-gradient(90deg, #a78bfa, #60a5fa);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
    }
    .sidebar-creator {
        text-align: center;
        color: #9ca3af;
        font-size: 0.85rem;
        line-height: 1.6;
    }
    .sidebar-creator b {
        color: #e5e7eb;
        font-size: 0.95rem;
    }
    .social-links {
        margin-top: 10px;
        display: flex;
        justify-content: center;
        gap: 10px;
    }
    .social-links a {
        text-decoration: none;
        color: #e5e7eb;
        background: #1e1e35;
        border: 1px solid #3b3b5c;
        border-radius: 10px;
        padding: 7px 14px;
        font-size: 0.85rem;
        font-weight: 600;
        transition: all 0.2s ease;
    }
    .social-links a:hover {
        background: linear-gradient(90deg, #7c3aed, #2563eb);
        border-color: transparent;
        color: white;
    }
</style>
""", unsafe_allow_html=True)

# ---------------- Session State ----------------
if "topic" not in st.session_state:
    st.session_state.topic = ""

if "result" not in st.session_state:
    st.session_state.result = None

if "result_topic" not in st.session_state:
    st.session_state.result_topic = ""

# ---------------- Sidebar ----------------
with st.sidebar:
    st.markdown("## 🔎 AI Research Agent")
    st.caption("Search → Scrape → Write → Critique")
    st.divider()

    st.markdown("### 🔑 API Keys")

    gemini_key = st.text_input(
        "Gemini API Key",
        type="password",
        placeholder="AIza...",
        help="Get it free from aistudio.google.com/apikey",
    )

    tavily_key = st.text_input(
        "Tavily API Key",
        type="password",
        placeholder="tvly-...",
        help="Get it free from tavily.com",
    )

    if gemini_key and tavily_key:
        st.success("Both keys entered ✅")
    else:
        st.warning("Enter both keys to start")

    st.caption("Keys are used only for this session and never stored.")
    st.divider()

    st.markdown("### How it works")
    st.markdown("""
    **1. Search Agent**  
    Finds recent and reliable sources

    **2. Reader Agent**  
    Scrapes the most relevant URL

    **3. Writer Chain**  
    Drafts a detailed report

    **4. Critic Chain**  
    Reviews and gives feedback
    """)

    st.divider()
    st.markdown("### Try an example")

    examples = [
        "Impact of AI on Jobs in 2026",
        "Latest developments in LangGraph",
        "Future of RAG systems",
        "AI Agents vs Traditional Chatbots",
    ]

    for ex in examples:
        if st.button(ex, use_container_width=True):
            st.session_state.topic = ex
            st.rerun()

    st.divider()
    st.markdown("""
    <div class="sidebar-creator">
        Created by<br>
        <b>Sudip Pradhan</b><br>
        Data Scientist
        <div class="social-links">
            <a href="https://www.linkedin.com/in/sudip-pradhan-0238532b6/" target="_blank">in LinkedIn</a>
            <a href="https://github.com/hey-sudip" target="_blank">⌘ GitHub</a>
        </div>
    </div>
    """, unsafe_allow_html=True)

# ---------------- Header ----------------
st.markdown('<p class="main-title">AI Research Agent</p>', unsafe_allow_html=True)
st.markdown(
    '<p class="subtitle">Enter any topic. Four AI agents will research, scrape, write, and review a full report for you.</p>',
    unsafe_allow_html=True,
)

# ---------------- Input ----------------
col1, col2 = st.columns([5, 1])

with col1:
    topic = st.text_input(
        "Research Topic",
        value=st.session_state.topic,
        placeholder="e.g. Impact of AI on Jobs in 2026",
        label_visibility="collapsed",
    )

with col2:
    run_clicked = st.button(
        "🚀 Research",
        type="primary",
        use_container_width=True,
    )

# ---------------- Run Pipeline ----------------
if run_clicked:
    if not gemini_key or not tavily_key:
        st.error("Please enter both Gemini and Tavily API keys in the sidebar.")
    elif not topic.strip():
        st.warning("Please enter a topic first.")
    else:
        st.session_state.topic = topic.strip()
        st.session_state.result = None

        with st.status("Running research pipeline...", expanded=True) as status:
            st.write("🔍 Step 1: Search agent is finding sources...")
            st.write("🌐 Step 2: Reader agent is scraping top resources...")
            st.write("✍️ Step 3: Writer is drafting the report...")
            st.write("🧐 Step 4: Critic is reviewing the report...")

            try:
                result = run_research_pipeline(
                    topic.strip(),
                    gemini_api_key=gemini_key.strip(),
                    tavily_api_key=tavily_key.strip(),
                )
                st.session_state.result = result
                st.session_state.result_topic = topic.strip()
                status.update(
                    label="✅ Research complete!",
                    state="complete",
                    expanded=False,
                )
            except Exception as e:
                status.update(label="❌ Pipeline failed", state="error")
                st.error("Something went wrong. Check your API keys and try again.")
                st.exception(e)

# ---------------- Results ----------------
result = st.session_state.result

if result:
    st.divider()
    st.markdown(f"## 📌 {st.session_state.result_topic}")

    tab1, tab2, tab3, tab4 = st.tabs([
        "📄 Final Report",
        "🧐 Critic Feedback",
        "🔍 Search Results",
        "🌐 Scraped Content",
    ])

    with tab1:
        st.markdown(result.get("report", "No report generated."))
        st.download_button(
            label="⬇️ Download Report (.md)",
            data=result.get("report", ""),
            file_name=f"{st.session_state.result_topic.replace(' ', '_')}_report.md",
            mime="text/markdown",
        )

    with tab2:
        st.markdown(result.get("feedback", "No feedback generated."))

    with tab3:
        st.markdown(result.get("search_results", "No search results."))

    with tab4:
        st.markdown(result.get("scraped_content", "No scraped content."))

    if st.button("🗑️ Clear Result"):
        st.session_state.result = None
        st.session_state.result_topic = ""
        st.rerun()

else:
    st.info("👈 Enter your Gemini + Tavily keys in the sidebar, then enter a topic and click **Research**.")

# ---------------- Footer ----------------
st.markdown("""
<div class="creator">
    Created by <b>Sudip Pradhan</b> &nbsp;•&nbsp; Data Scientist
    <div class="social-links">
        <a href="https://www.linkedin.com/in/sudip-pradhan-0238532b6/" target="_blank">in LinkedIn</a>
        <a href="https://github.com/hey-sudip" target="_blank">⌘ GitHub</a>
    </div>
</div>
""", unsafe_allow_html=True)