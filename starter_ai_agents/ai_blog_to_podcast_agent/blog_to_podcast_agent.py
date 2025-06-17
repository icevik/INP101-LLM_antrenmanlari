import os
from uuid import uuid4
from agno.agent import Agent
from agno.models.openai import OpenAIChat
from agno.tools.eleven_labs import ElevenLabsTools
from agno.tools.firecrawl import FirecrawlTools
from agno.agent import Agent, RunResponse
from agno.utils.audio import write_audio_to_file
from agno.utils.log import logger
import streamlit as st

# Streamlit Sayfa Kurulumu
st.set_page_config(page_title="📰 ➡️ 🎙️ Blog'dan Podcast'e Dönüştürücü", page_icon="🎙️")
st.title("📰 ➡️ 🎙️ Blog'dan Podcast'e Dönüştürücü")

# Kenar Çubuğu: API Anahtarları
st.sidebar.header("🔑 API Anahtarları")

openai_api_key = st.sidebar.text_input("OpenAI API Anahtarı", type="password")
elevenlabs_api_key = st.sidebar.text_input("ElevenLabs API Anahtarı", type="password")
firecrawl_api_key = st.sidebar.text_input("Firecrawl API Anahtarı", type="password")

# Tüm anahtarların girilip girilmediğini kontrol et
keys_provided = all([openai_api_key, elevenlabs_api_key, firecrawl_api_key])

# Giriş: Blog URL'si
url = st.text_input("Blog URL'sini Girin:", "")

# Düğme: Podcast Oluştur
generate_button = st.button("🎙️ Podcast Oluştur", disabled=not keys_provided)

if not keys_provided:
    st.warning("Lütfen podcast oluşturmayı etkinleştirmek için tüm gerekli API anahtarlarını girin.")

if generate_button:
    if url.strip() == "":
        st.warning("Lütfen önce bir blog URL'si girin.")
    else:
        # API anahtarlarını Agno ve Araçlar için ortam değişkenleri olarak ayarla
        os.environ["OPENAI_API_KEY"] = openai_api_key
        os.environ["ELEVEN_LABS_API_KEY"] = elevenlabs_api_key
        os.environ["FIRECRAWL_API_KEY"] = firecrawl_api_key

        with st.spinner("İşleniyor... Blog içeriği alınıyor, özetleniyor ve podcast oluşturuluyor 🎶"):
            try:
                blog_to_podcast_agent = Agent(
                    name="Blog'dan Podcast'e Dönüştürücü",
                    agent_id="blog_to_podcast_agent",
                    model=OpenAIChat(id="gpt-4o"),
                    tools=[
                        ElevenLabsTools(
                            voice_id="JBFqnCBsd6RMkjVDRZzb",
                            model_id="eleven_multilingual_v2",
                            target_directory="audio_generations",
                        ),
                        FirecrawlTools(),
                    ],
                    description="ElevenLabs API'sini kullanarak ses oluşturabilen bir yapay zeka ajanısınız.",
                    instructions=[
                        "Kullanıcı bir blog URL'si sağladığında:",
                        "1. Blog içeriğini almak için FirecrawlTools'u kullanın",
                        "2. Blog içeriğinin 2000 karakterden fazla olmayan kısa bir özetini oluşturun",
                        "3. Özet, ana noktaları yakalarken ilgi çekici ve sohbet eder gibi olmalı",
                        "4. Özeti sese dönüştürmek için ElevenLabsTools'u kullanın",
                        "ElevenLabs API limitlerini aşmamak için özetin 2000 karakter sınırı içinde olduğundan emin olun",
                    ],
                    markdown=True,
                    debug_mode=True,
                )

                podcast: RunResponse = blog_to_podcast_agent.run(
                    f"Blog içeriğini podcast'e dönüştür: {url}"
                )

                save_dir = "audio_generations"
                os.makedirs(save_dir, exist_ok=True)

                if podcast.audio and len(podcast.audio) > 0:
                    filename = f"{save_dir}/podcast_{uuid4()}.wav"
                    write_audio_to_file(
                        audio=podcast.audio[0].base64_audio,
                        filename=filename
                    )

                    st.success("Podcast başarıyla oluşturuldu! 🎧")
                    audio_bytes = open(filename, "rb").read()
                    st.audio(audio_bytes, format="audio/wav")

                    st.download_button(
                        label="Podcast'i İndir",
                        data=audio_bytes,
                        file_name="generated_podcast.wav",
                        mime="audio/wav"
                    )
                else:
                    st.error("Ses oluşturulamadı. Lütfen tekrar deneyin.")

            except Exception as e:
                st.error(f"Bir hata oluştu: {e}")
                logger.error(f"Streamlit uygulama hatası: {e}")
