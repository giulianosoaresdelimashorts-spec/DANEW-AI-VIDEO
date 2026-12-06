import streamlit as st

st.set_page_config(
    page_title="DANEW AI VIDEO",
    page_icon="🎬",
    layout="wide"
)

st.title("DANEW AI VIDEO")
st.subheader("Sua inteligência artificial de criação de vídeos")

st.write("Transforme suas ideias em roteiros para vídeos.")

ideia = st.text_area(
    "Descreva o vídeo que deseja criar:",
    placeholder="Exemplo: Os mistérios do universo..."
)

formato = st.selectbox(
    "Escolha o formato:",
    ["YouTube 16:9", "Shorts 9:16"]
)

duracao = st.selectbox(
    "Duração do vídeo:",
    ["30 segundos", "1 minuto", "3 minutos", "5 minutos", "10 minutos"]
)


def gerar_roteiro(tema, formato, duracao):
    roteiros = {
        "30 segundos": 65,
        "1 minuto": 130,
        "3 minutos": 390,
        "5 minutos": 650,
        "10 minutos": 1300
    }

    roteiro = f"""
# ROTEIRO DANEW AI VIDEO

## TEMA
{tema}

## ABERTURA
Você já se perguntou sobre {tema}?
Hoje você vai descobrir algo surpreendente!

## DESENVOLVIMENTO
Vamos explorar esse assunto.

Primeiro, entenda os principais detalhes.
Depois, descubra fatos interessantes e informações importantes.
Continue acompanhando para não perder nenhum detalhe.

## ENCERRAMENTO
Gostou do conteúdo?
Deixe seu comentário e acompanhe o canal para mais vídeos!

## FORMATO
{formato}

## DURAÇÃO
{duracao}

## ORIENTAÇÕES
- Narração clara e envolvente.
- Cenas organizadas.
- Legendas sincronizadas.
- Edição adequada ao formato escolhido.
"""

    return roteiro, roteiros[duracao]


if st.button("GERAR ROTEIRO", type="primary"):
    if ideia.strip():
        roteiro, palavras = gerar_roteiro(
            ideia.strip(),
            formato,
            duracao
        )

        st.success("Roteiro criado com sucesso!")

        st.markdown(roteiro)

        st.download_button(
            "BAIXAR ROTEIRO",
            roteiro,
            file_name="roteiro_danew.txt",
            mime="text/plain"
        )

    else:
        st.warning("Digite uma ideia para continuar.")
        
