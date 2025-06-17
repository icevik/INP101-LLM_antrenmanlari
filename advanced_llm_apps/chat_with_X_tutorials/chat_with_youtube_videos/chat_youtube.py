import tempfile
import streamlit as st
from embedchain import App
from youtube_transcript_api import YouTubeTranscriptApi
from typing import Tuple

def embedchain_bot(db_path: str, api_key: str) -> App:
    return App.from_config(
        config={
            "llm": {"provider": "openai", "config": {"model": "gpt-4", "temperature": 0.5, "api_key": api_key}},
            "vectordb": {"provider": "chroma", "config": {"dir": db_path}},
            "embedder": {"provider": "openai", "config": {"api_key": api_key}},
        }
    )

def extract_video_id(video_url: str) -> str:
    if "youtube.com/watch?v=" in video_url:
        return video_url.split("v=")[-1].split("&")[0]
    elif "youtube.com/shorts/" in video_url:
        return video_url.split("/shorts/")[-1].split("?")[0]
    else:
        raise ValueError("Geçersiz YouTube URL'si")

def fetch_video_data(video_url: str) -> Tuple[str, str]:
    try:
        video_id = extract_video_id(video_url)
        transcript = YouTubeTranscriptApi.get_transcript(video_id)
        transcript_text = " ".join([entry["text"] for entry in transcript])
        return "Bilinmiyor", transcript_text  # Başlık alınmadığı için "Bilinmiyor" olarak ayarlandı
    except Exception as e:
        st.error(f"Altyazı alınırken hata oluştu: {e}")
        return "Bilinmiyor", "Bu video için altyazı mevcut değil."

# Streamlit uygulamasını oluştur
st.title("YouTube Videosu ile Sohbet 📺")
st.caption("Bu uygulama, OpenAI API kullanarak bir YouTube videosu ile sohbet etmenizi sağlar")

# Kullanıcıdan OpenAI API anahtarını al
openai_access_token = st.text_input("OpenAI API Anahtarı", type="password")

# OpenAI API anahtarı sağlandıysa, App örneği oluştur
if openai_access_token:
    # Veritabanını saklamak için geçici bir dizin oluştur
    db_path = tempfile.mkdtemp()
    # Embedchain App örneği oluştur
    app = embedchain_bot(db_path, openai_access_token)
    # Kullanıcıdan YouTube video URL'sini al
    video_url = st.text_input("YouTube Video URL'sini Girin", type="default")
    # Videoyu bilgi tabanına ekle
    if video_url:
        try:
            title, transcript = fetch_video_data(video_url)
            if transcript != "Bu video için altyazı mevcut değil.":
                app.add(transcript, data_type="text", metadata={"title": title, "url": video_url})
                st.success(f"'{title}' videosu bilgi tabanına eklendi!")
            else:
                st.warning(f"'{title}' videosu için altyazı mevcut değil. Bilgi tabanına eklenemiyor.")
        except Exception as e:
            st.error(f"Video eklenirken hata oluştu: {e}")
        # Video hakkında bir soru sor
        prompt = st.text_input("YouTube Videosu hakkında bir soru sorun")
        # Video ile sohbet et
        if prompt:
            try:
                answer = app.chat(prompt)
                st.write(answer)
            except Exception as e:
                st.error(f"Video ile sohbet ederken hata oluştu: {e}")