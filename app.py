import streamlit as st
from core import calcular_plano

st.set_page_config(layout="wide")

st.title("📊 Otimizador de Corte de Bobina")

# =========================
# ENTRADAS DO USUÁRIO
# =========================

st.sidebar.header("Parâmetros")

principal = st.sidebar.number_input("Largura principal (cm)", value=54)
bobina = st.sidebar.number_input("Bobina alternativa (cm)", value=79)
comprimento = st.sidebar.number_input("Comprimento (cm)", value=96)
folhas = st.sidebar.number_input("Quantidade de folhas", value=3500)

# =========================
# EXECUÇÃO
# =========================

if st.sidebar.button("🔍 Calcular"):

    resultado = calcular_plano(principal, bobina, comprimento, folhas)

    st.subheader("✅ Resultado")

    if resultado["melhor"]:
        st.write(f"**Ponta:** {resultado['melhor']['nome']}")
        st.write(f"**Peças da ponta:** {resultado['melhor']['total']}")
        st.write(f"**Perda:** {resultado['melhor']['perda_percentual']:.2f}%")
        st.write(f"**Passadas:** {resultado['passadas']}")

    st.subheader("⚖️ Pesos")
    st.write(f"Peso Líquido Original: {resultado['peso_liq_original']:.2f} kg")
    st.write(f"Peso Bruto Original: {resultado['peso_bruto_original']:.2f} kg")
    st.write(f"Peso Líquido Alternativo: {resultado['peso_liq_alt']:.2f} kg")
    st.write(f"Peso Bruto Alternativo: {resultado['peso_bruto_alt']:.2f} kg")

    st.subheader("📐 Layout de Corte")
    st.pyplot(resultado["figura"])
