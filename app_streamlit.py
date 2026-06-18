import streamlit as st
from config import OLLAMA_API_URL, OLLAMA_MODEL
from fact_checker import FactChecker, ModelError
from web_searcher import SearchError, search_claim


checker = FactChecker()

st.set_page_config(
    page_title="FactGPT",
    page_icon="🔍",
    layout="wide",
    initial_sidebar_state="expanded"
)

with st.sidebar:
    st.title("🔍 FactGPT")

    if st.button("➕ New Verification"):
        st.session_state.messages = []
        st.rerun()

    st.divider()
    st.markdown("### System")
    st.caption(f"Model: {OLLAMA_MODEL}")
    st.markdown("### Pipeline")
    st.caption("Web Search")
    st.caption("Evidence Retrieval")
    st.caption("Fact Analysis")

if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:
    if msg["role"] == "user":
        with st.chat_message("user"):
            st.write(msg["content"])
    else:
        with st.chat_message("assistant"):
            st.markdown(msg["content"], unsafe_allow_html=True)


prompt = st.chat_input("Ask me to verify a claim...")

if prompt:
    st.session_state.messages.append({
        "role": "user",
        "content": prompt
    })
    st.rerun()

if len(st.session_state.messages) > 0 and st.session_state.messages[-1]["role"] == "user":
    claim = st.session_state.messages[-1]["content"]

    with st.spinner("Analyzing claim and retrieving evidence..."):
        try:
            search_results = search_claim(claim)
            report = checker.analyze_claim(claim, search_results)

            verdict = report.get("verdict", "Insufficient Evidence")
            confidence = report.get("confidence", 0)
            evidence = report.get("formatted_evidence", "No evidence available.")
            sources = report.get("sources", [])

            # Verdict Badge
            verdict_lower = verdict.lower()
            if "true" in verdict_lower:
                badge = f'<span style="background:#16a34a; color:white; padding:6px 12px; border-radius:999px; display:inline-block; font-weight:600;">✅ VERDICT: {verdict}</span>'
            elif "false" in verdict_lower:
                badge = f'<span style="background:#dc2626; color:white; padding:6px 12px; border-radius:999px; display:inline-block; font-weight:600;">❌ VERDICT: {verdict}</span>'
            else:
                badge = f'<span style="background:#f59e0b; color:black; padding:6px 12px; border-radius:999px; display:inline-block; font-weight:600;">⚠️ VERDICT: {verdict}</span>'

            
            response = f"""
{badge}

<br>

<b>📊 CONFIDENCE SCORE</b><br>
{confidence}%

<br>

<b>📝 EVIDENCE SUMMARY</b><br>
{evidence}

<br><br>




<hr style="border:1px solid #334155; margin:10px 0;">

<small style="color:#94a3b8;">
Model: {OLLAMA_MODEL}<br>
API: {OLLAMA_API_URL}
</small>
"""

            st.session_state.messages.append({
                "role": "assistant",
                "content": response
            })
            st.rerun()

        except Exception as e:
            st.session_state.messages.append({
                "role": "assistant",
                "content": f"❌ Error: {e}"
            })
            st.rerun()

st.markdown("""
<div style="text-align:center; color:#94a3b8; padding:15px; margin-top:20px;">
FactGPT • DuckDuckGo Search • Llama 3 • Real-Time Fact Verification
</div>
""", unsafe_allow_html=True)