import streamlit as st

st.set_page_config(page_title="Excel Copilot AI", page_icon="📊")

# HERO
st.title("📊 Excel Copilot AI")
st.markdown("### Scrivi in italiano. Ottieni formule Excel perfette in 1 secondo.")

st.success("👉 Niente più formule complicate. Basta descrivere il problema.")

st.markdown("---")

# PROBLEMA
st.header("❌ Il problema")

st.write("""
Ogni giorno migliaia di persone usano Excel ma:
- perdono tempo con formule complicate
- fanno errori (#N/D, #VALORE)
- cercano soluzioni su Google
""")

st.markdown("---")

# SOLUZIONE
st.header("✅ La soluzione")

st.write("""
Con Excel Copilot AI basta scrivere quello che vuoi ottenere.

Esempio:
""")

st.code("somma vendite a Roma", language="text")

st.write("Ottieni subito:")

st.code('=SOMMA.SE(B:B;"Roma";A:A)', language="excel")

st.markdown("---")

# COME FUNZIONA
st.header("⚙️ Come funziona")

st.write("""
1. Scrivi cosa vuoi fare
2. L’AI capisce il problema
3. Ricevi la formula pronta + spiegazione
""")

st.markdown("---")

# BENEFICI
st.header("🚀 Cosa ottieni")

st.markdown("""
- ⚡ Risparmi tempo
- ❌ Eviti errori
- 📊 Usi Excel come un esperto
- 🧠 Capisci anche le formule
""")

st.markdown("---")

# DEMO CTA
st.header("🔥 Provalo ora")

st.info("Vai nella versione app e genera la tua prima formula")

st.markdown("👉 Versione base gratuita disponibile")

st.markdown("---")

# FOMO / URGENZA (importante per vendere)
st.warning("💡 Migliora il tuo lavoro con Excel in pochi secondi, senza imparare formule complesse.")

# FOOTER
st.caption("Excel Copilot AI - Trasforma testo in formule Excel")