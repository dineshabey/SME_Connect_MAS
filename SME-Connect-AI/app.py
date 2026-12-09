import streamlit as st
from advisor import build_graph, run_custom, neural_intent
st.set_page_config(page_title="SME Connect AI",layout="wide")
st.title("SME Connect AI")
st.caption("Ontology-driven neuro-symbolic advisory prototype")
mode=st.selectbox("Execution",["LangGraph","Custom harness"])
neural=st.checkbox("Use external LLM (question sent to configured provider)",value=False)
use_mcp=st.checkbox("Use MCP knowledge tools",value=False,disabled=mode!="LangGraph")
q=st.text_area("Business support request",max_chars=2000)
if st.button("Investigate"):
    try:
        from advisor import offline_intent
        classifier=neural_intent if neural else offline_intent
        result=build_graph(classifier=classifier,use_mcp=use_mcp).invoke({"question":q,"evidence":[],"trace":[]},{"recursion_limit":10}) if mode=="LangGraph" else run_custom(q,classifier)
        st.warning(result["report"]["notice"])
        st.json(result["report"])
        st.write("Execution trace",result["trace"])
    except Exception:
        st.error("Unable to complete the request. Check configuration or try offline mode.")
