
import streamlit as st
import subprocess
import os
import tempfile
import textwrap

st.set_page_config(
    page_title="DANEW AI VIDEO",
    page_icon="🎬",
    layout="wide"
)

st.title("DANEW AI VIDEO")
st.subheader("DANEW VIDEO ENGINE")
st.write("Crie projetos de vídeo em formato horizontal ou vertical.")

ideia = st.text_area(
    "Descreva seu vídeo:",
    placeholder="Exemplo: A história dos dinossauros..."
)

formato = st.selectbox(
    "Formato:",
    ["YouTube 16:9", "Shorts 9:16"]
)

duracao = st.selectbox(
    "Duração:",
    ["30 segundos", "1 minuto", "3 minutos", "5 minutos"]
)


def criar_video(tema, formato, duracao):
    dimensoes = (
        "1280x720" if formato == "YouTube 16:9"
        else "720x1280"
    )

    largura, altura = map(int, dimensoes.split("x"))

    tempos = {
        "30 segundos": 30,
        "1 minuto": 60,
        "3 minutos": 180,
        "5 minutos": 300
    }

    total = tempos[duracao]
    cenas = [
        f"Descubra tudo sobre {tema}",
        f"Conheça os detalhes de {tema}",
        f"Veja o que torna {tema} interessante",
        f"Explore mais sobre {tema}",
        "Obrigado por assistir!"
    ]

    tempo_cena = total / len(cenas)

    with tempfile.TemporaryDirectory() as pasta:
        arquivos = []

        for i, texto in enumerate(cenas):
            imagem = os.path.join(pasta, f"cena_{i}.png")

            texto = texto.replace("'", "").replace(":", "")
            texto = textwrap.fill(texto, width=25)

            filtro = (
                f"color=c=0x101827:s={dimensoes}:d={tempo_cena},"
                f"drawtext=text='{texto}':"
                f"fontcolor=white:fontsize=42:"
                f"x=(w-text_w)/2:y=(h-text_h)/2:"
                f"box=1:boxcolor=0x00000099:boxborderw=20"
            )

            comando = [
                "ffmpeg", "-y",
                "-f", "lavfi",
                "-i", f"color=c=0x101827:s={dimensoes}:d={tempo_cena}",
                "-vf",
                f"drawtext=text='{texto}':fontcolor=white:"
                f"fontsize=42:x=(w-text_w)/2:y=(h-text_h)/2:"
                f"box=1:boxcolor=black@0.5:boxborderw=20",
                "-frames:v", "1",
                imagem
            ]

            resultado = subprocess.run(
                comando,
                capture_output=True,
                text=True
            )

            if resultado.returncode != 0:
                raise RuntimeError(resultado.stderr[-1500:])

            arquivos.append(imagem)

        lista = os.path.join(pasta, "lista.txt")

        with open(lista, "w", encoding="utf-8") as arquivo:
            for imagem in arquivos:
                arquivo.write(f"file '{imagem}'\n")
                arquivo.write(f"duration {tempo_cena}\n")

            arquivo.write(f"file '{arquivos[-1]}'\n")

        saida = os.path.join(pasta, "danew_video.mp4")

        comando_final = [
            "ffmpeg", "-y",
            "-f", "concat",
            "-safe", "0",
            "-i", lista,
            "-vf", "fps=24,format=yuv420p",
            "-c:v", "libx264",
            "-pix_fmt", "yuv420p",
            "-movflags", "+faststart",
            saida
        ]

        resultado = subprocess.run(
            comando_final,
            capture_output=True,
            text=True
        )

        if resultado.returncode != 0:
            raise RuntimeError(resultado.stderr[-1500:])

        with open(saida, "rb") as arquivo:
            return arquivo.read()


if st.button("GERAR VÍDEO MP4", type="primary"):
    if not ideia.strip():
        st.warning("Digite uma ideia primeiro.")
    else:
        try:
            with st.spinner("Montando seu vídeo..."):
                video = criar_video(
                    ideia.strip(),
                    formato,
                    duracao
                )

            st.success("Vídeo criado com sucesso!")
            st.video(video)

            st.download_button(
                "BAIXAR VÍDEO MP4",
                video,
                file_name="danew_video.mp4",
                mime="video/mp4"
            )

        except Exception as erro:
            st.error("Não foi possível criar o vídeo.")
            st.code(str(erro))
            
