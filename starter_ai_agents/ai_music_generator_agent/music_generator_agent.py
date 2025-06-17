import os
from uuid import uuid4

import requests
from agno.agent import Agent, RunResponse
from agno.models.openai import OpenAIChat
from agno.tools.models_labs import FileType, ModelsLabTools
from agno.utils.log import logger
import streamlit as st

# Sidebar: User enters the API keys
st.sidebar.title("API Anahtarı Yapılandırması")

openai_api_key = st.sidebar.text_input("OpenAI API Anahtarınızı Girin", type="password")
models_lab_api_key = st.sidebar.text_input("ModelsLab API Anahtarınızı Girin", type="password")

# Streamlit App UI
st.title("🎶 ModelsLab Müzik Üreteci")
prompt = st.text_area("Müzik üretme isteğini girin:", "30 saniyelik klasik bir müzik parçası üret", height=100)

# Initialize agent only if both API keys are provided
if openai_api_key and models_lab_api_key:
    agent = Agent(
        name="ModelsLab Müzik Ajanı",
        agent_id="ml_music_agent",
        model=OpenAIChat(id="gpt-4o", api_key=openai_api_key),  # Pass OpenAI API key here
        show_tool_calls=True,
        tools=[ModelsLabTools(api_key=models_lab_api_key, wait_for_completion=True, file_type=FileType.MP3)],  # Pass ModelsLab API key here
        description="ModelsLabs API kullanarak müzik üretebilen bir yapay zeka ajanısınız.",
        instructions=[
            "Müzik üretirken, `generate_media` aracını kullanarak şunları belirten detaylı istekler yapın:",
            "- Müziğin türü ve stili (örn. klasik, caz, elektronik)",
            "- Dahil edilecek enstrümanlar ve sesler",
            "- Tempo, ruh hali ve duygusal özellikler",
            "- Yapı (giriş, nakarat, köprü vb.)",
            "İstenen müzikal öğeleri yakalayan zengin, açıklayıcı istekler oluşturun.",
            "Yüksek kaliteli, tam enstrümantal parçalar üretmeye odaklanın.",
        ],
        markdown=True,
        debug_mode=True,
    )

    # Disable the button if either API key is missing
    disable_button = not openai_api_key or not models_lab_api_key

    if st.button("Müzik Üret", disabled=disable_button):
        if prompt.strip() == "":
            st.warning("Lütfen önce bir istek girin.")
        else:
            with st.spinner("Müzik üretiliyor... 🎵"):
                try:
                    music: RunResponse = agent.run(prompt)

                    if music.audio and len(music.audio) > 0:
                        save_dir = "audio_generations"
                        os.makedirs(save_dir, exist_ok=True)

                        # Download the generated audio
                        url = music.audio[0].url
                        response = requests.get(url)
                        filename = f"{save_dir}/music_{uuid4()}.mp3"
                        with open(filename, "wb") as f:
                            f.write(response.content)

                        # Streamlit audio player
                        st.success("Müzik başarıyla üretildi! 🎶")
                        audio_bytes = open(filename, "rb").read()
                        st.audio(audio_bytes, format="audio/mp3")

                        # Optional download button
                        st.download_button(
                            label="Müziği İndir",
                            data=audio_bytes,
                            file_name="generated_music.mp3",
                            mime="audio/mp3"
                        )
                    else:
                        st.error("Müzik üretilemedi. Lütfen tekrar deneyin.")

                except Exception as e:
                    st.error(f"Bir hata oluştu: {e}")
                    logger.error(f"Streamlit uygulama hatası: {e}")
else:
    # Show warning if keys are not entered
    st.sidebar.warning("Uygulamayı kullanmak için lütfen hem OpenAI hem de ModelsLab API anahtarlarını girin.")
