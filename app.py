
import streamlit as st

st.set_page_config(
    page_title="DANEW AI VIDEO",
    page_icon="🎬",
    layout="wide"
)

st.title("DANEW AI VIDEO")
st.subheader("Sua inteligência artificial de criação de vídeos")

st.write("Transforme suas ideias em projetos de vídeo.")

ideia = st.text_area(
    "Descreva o vídeo que deseja criar:",
    placeholder="Exemplo: 5 curiosidades sobre o universo..."
)

formato = st.selectbox(
    "Formato do vídeo:",
    ["YouTube 16:9", "Shorts 9:16"]
)

duracao = st.selectbox(
    "Duração:",
    ["30 segundos", "1 minuto", "3 minutos", "5 minutos", "10 minutos"]
)


def criar_cenas(tema, formato, duracao):

    tempos = {
        "30 segundos": 30,
        "1 minuto": 60,
        "3 minutos": 180,
        "5 minutos": 300,
        "10 minutos": 600
    }

    total = tempos[duracao]

    quantidade = max(3, min(10, total // 10))

    cenas = [
        ("ABERTURA", f"Você já imaginou descobrir algo incrível sobre {tema}?", 
         f"Imagem cinematográfica relacionada a {tema}, com visual impactante.",
         "Você não vai acreditar nisso!"),
        ("APRESENTAÇÃO", f"Hoje vamos explorar {tema} e entender por que esse assunto é tão interessante.",
         f"Apresentação visual de {tema}, com movimento suave de câmera.",
         "Vamos descobrir juntos!"),
        ("DESENVOLVIMENTO", f"Vamos conhecer os principais detalhes e curiosidades sobre {tema}.",
         f"Imagens detalhadas e ilustrativas mostrando {tema}.",
         "Preste atenção nestes detalhes."),
        ("CURIOSIDADE", f"Existe muito mais para descobrir quando analisamos {tema} com atenção.",
         f"Sequência de imagens interessantes sobre {tema}.",
         "Essa parte é surpreendente!"),
        ("ENCERRAMENTO", f"Agora você conhece um pouco mais sobre {tema}.",
         f"Imagem final cinematográfica de {tema}, com encerramento visual.",
         "Gostou? Deixe seu comentário!")
    ]

    tempo_cena = total // len(cenas)

    return cenas, tempo_cena


if st.button("GERAR PROJETO DE VÍDEO", type="primary"):

    if ideia.strip():

        cenas, tempo = criar_cenas(
            ideia.strip(),
            formato,
            duracao
        )

        st.success("Projeto de vídeo criado!")

        st.write("**Formato:**", formato)
        st.write("**Duração total:**", duracao)
        st.write("**Quantidade de cenas:**", len(cenas))

        for i, cena in enumerate(cenas, start=1):

            titulo, narracao, imagem, legenda = cena

            st.divider()
            st.subheader(f"CENA {i} — {titulo}")

            st.write(f"**Tempo estimado:** {tempo} segundos")
            st.write("**Narração:**")
            st.write(narracao)

            st.write("**Descrição visual:**")
            st.write(imagem)

            st.write("**Legenda na tela:**")
            st.info(legenda)

        texto = f"PROJETO DANEW AI VIDEO\n\nTema: {ideia}\nFormato: {formato}\nDuração: {duracao}\n\n"

        for i, cena in enumerate(cenas, start=1):
            titulo, narracao, imagem, legenda = cena

            texto += f"""
CENA {i} - {titulo}
Tempo: {tempo} segundos
Narração: {narracao}
Visual: {imagem}
Legenda: {legenda}

"""

        st.download_button(
            "BAIXAR PROJETO COMPLETO",
            texto,
            file_name="projeto_danew.txt",
            mime="text/plain"
        )

    else:
        st.warning("Digite uma ideia para continuar.")
        
