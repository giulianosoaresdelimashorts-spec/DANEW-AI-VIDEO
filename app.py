
import streamlit as st

st.set_page_config(
    page_title="DANEW AI VIDEO",
    page_icon="🎬",
    layout="wide"
)

st.title("DANEW AI VIDEO")
st.subheader("Sua inteligência artificial de criação de vídeos")

st.write("Transforme suas ideias em vídeos.")

ideia = st.text_area(
    "Descreva o vídeo que deseja criar:",
    placeholder="Exemplo: Crie um vídeo sobre o universo..."
)

formato = st.selectbox(
    "Escolha o formato:",
    ["YouTube 16:9", "Shorts 9:16"]
)

duracao = st.selectbox(
    "Duração do vídeo:",
    ["30 segundos", "1 minuto", "3 minutos", "5 minutos", "10 minutos"]
)

if st.button("GERAR VÍDEO"):
    if ideia.strip():
        st.success("Ideia recebida! O sistema está preparado para a próxima etapa.")
        st.write("Formato:", formato)
        st.write("Duração:", duracao)
    else:
        st.warning("Digite uma ideia para continuar.")
      
