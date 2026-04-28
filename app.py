import streamlit as st
from openai_client import generate_formula
from classifier import classify_prompt

st.set_page_config(page_title="Excel Copilot AI", page_icon="📊")

# INIT CHAT HISTORY
if "messages" not in st.session_state:
    st.session_state.messages = []

if "count" not in st.session_state:
    st.session_state.count = 0

# TITLE
st.title("📊 Excel Copilot AI")
st.caption("Scrivi il tuo problema Excel come in chat")

# SHOW HISTORY
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])

# INPUT CHAT
user_input = st.chat_input("Es: somma vendite a Roma")

if user_input:

    # add user message
    st.session_state.messages.append({
        "role": "user",
        "content": user_input
    })

    with st.chat_message("user"):
        st.write(user_input)

    # LIMIT FREE
    if st.session_state.count >= 5:
        st.error("Limite gratuito raggiunto. Passa a Pro.")
        st.stop()

    st.session_state.count += 1

    category = classify_prompt(user_input)

    with st.chat_message("assistant"):
        with st.spinner("Sto generando la formula..."):

            result = generate_formula(user_input, "Italiano", category)

            # separa formula e spiegazione
            if "SPIEGAZIONE:" in result:
                formula, explanation = result.split("SPIEGAZIONE:")
            else:
                formula = result
                explanation = ""

            st.markdown("### 📌 Formula")
            st.code(formula, language="excel")

            if explanation:
                st.markdown("### 📘 Spiegazione")
                st.write(explanation)

    # save assistant message
    st.session_state.messages.append({
        "role": "assistant",
        "content": result
    })