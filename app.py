
import streamlit as st
import subprocess
import os
import tempfile
import textwrap
from gtts import gTTS

st.set_page_config(
    page_title="DANEW AI VIDEO",
    page_icon="🎬",
    layout="wide"
)

st.title("DANEW AI VIDEO")
st.subheader("DANEW VIDEO ENGINE")
st.write("Crie vídeos com narração automática em português.")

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

    tempos = {
        "30 segundos": 30,
        "1 minuto": 60,
        "3 minutos": 180,
        "5 minutos": 300
    }

    total = tempos[duracao]

    narracoes = [
        f"Você já conhece a história de {tema}?",
        f"Hoje vamos explorar esse assunto incrível: {tema}.",
        f"Existem muitos detalhes interessantes que precisamos conhecer.",
        f"Cada descoberta torna essa história ainda mais fascinante.",
        "Obrigado por assistir! Até o próximo vídeo."
    ]

    texto_completo = " ".join(narracoes)

    with tempfile.TemporaryDirectory() as pasta:

        audio = os.path.join(pasta, "narracao.mp3")
        saida = os.path.join(pasta, "danew_video.mp4")
        lista = os.path.join(pasta, "lista.txt")

        voz = gTTS(
            text=texto_completo,
            lang="pt",
            slow=False
        )

        voz.save(audio)

        duracao_audio = float(subprocess.check_output([
            "ffprobe",
            "-v", "error",
            "-show_entries", "format=duration",
            "-of", "default=noprint_wrappers=1:nokey=1",
            audio
        ]).decode().strip())

        quantidade = len(narracoes)
        tempo_cena = total / quantidade

        imagens = []

        for i, texto in enumerate(narracoes):

            imagem = os.path.join(pasta, f"cena_{i}.png")
            texto = texto.replace("'", "").replace(":", "")
            texto = textwrap.fill(texto, width=25)

            comando = [
                "ffmpeg", "-y",
                "-f", "lavfi",
                "-i", f"color=c=0x101827:s={dimensoes}:d=1",
                "-vf",
                f"drawtext=text='{texto}':fontcolor=white:"
                f"fontsize=42:x=(w-text_w)/2:y=(h-text_h)/2:"
                f"box=1:boxcolor=black@0.5:boxborderw=20",
                "-frames:v", "1",
                imagem
            ]

            subprocess.run(
                comando,
                check=True,
                capture_output=True
            )

            imagens.append(imagem)

        with open(lista, "w", encoding="utf-8") as arquivo:
            for imagem in imagens:
                arquivo.write(f"file '{imagem}'\n")
                arquivo.write(f"duration {tempo_cena}\n")

            arquivo.write(f"file '{imagens[-1]}'\n")

        video_sem_audio = os.path.join(pasta, "video.mp4")

        subprocess.run([
            "ffmpeg", "-y",
            "-f", "concat",
            "-safe", "0",
            "-i", lista,
            "-vf", "fps=24,format=yuv420p",
            "-c:v", "libx264",
            "-pix_fmt", "yuv420p",
            video_sem_audio
        ], check=True, capture_output=True)

        subprocess.run([
            "ffmpeg", "-y",
            "-i", video_sem_audio,
            "-i", audio,
            "-map", "0:v:0",
            "-map", "1:a:0",
            "-c:v", "copy",
            "-c:a", "aac",
            "-t", str(total),
            "-shortest",
            "-movflags", "+faststart",
            saida
        ], check=True, capture_output=True)

        with open(saida, "rb") as arquivo:
            return arquivo.read(), audio


if st.button("GERAR VÍDEO COM VOZ", type="primary"):

    if not ideia.strip():
        st.warning("Digite uma ideia primeiro.")

    else:
        try:
            with st.spinner("Gerando narração e montando o vídeo..."):
                video, audio = criar_video(
                    ideia.strip(),
                    formato,
                    duracao
                )

            st.success("Vídeo com narração criado!")
            st.video(video)

            st.download_button(
                "BAIXAR VÍDEO MP4",
                video,
                file_name="danew_video.mp4",
                mime="video/mp4"
            )

        except Exception as erro:
            st.error("Ocorreu um erro na geração.")
            st.code(str(erro))
        
