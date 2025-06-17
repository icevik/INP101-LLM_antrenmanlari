from typing import List, Dict, Optional, Tuple
import os
import tempfile
from datetime import datetime
import uuid
import asyncio

import streamlit as st
from dotenv import load_dotenv
from qdrant_client import QdrantClient
from qdrant_client.http import models
from qdrant_client.http.models import Distance, VectorParams
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_community.document_loaders import PyPDFLoader
from fastembed import TextEmbedding
from openai import AsyncOpenAI
from openai.helpers import LocalAudioPlayer
from agents import Agent, Runner

load_dotenv()

# Sabitler
COLLECTION_NAME = "voice-rag-agent"

def init_session_state() -> None:
    """Streamlit oturum durumunu varsayılan değerlerle başlatır."""
    defaults = {
        "initialized": False,
        "qdrant_url": "",
        "qdrant_api_key": "",
        "openai_api_key": "",
        "setup_complete": False,
        "client": None,
        "embedding_model": None,
        "processor_agent": None,
        "tts_agent": None,
        "selected_voice": "coral",
        "processed_documents": []
    }
    
    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value

def setup_sidebar() -> None:
    """Kenar çubuğunu API ayarları ve ses seçenekleriyle yapılandırır."""
    with st.sidebar:
        st.title("🔑 Yapılandırma")
        st.markdown("---")
        
        st.session_state.qdrant_url = st.text_input(
            "Qdrant URL",
            value=st.session_state.qdrant_url,
            type="password"
        )
        st.session_state.qdrant_api_key = st.text_input(
            "Qdrant API Anahtarı",
            value=st.session_state.qdrant_api_key,
            type="password"
        )
        st.session_state.openai_api_key = st.text_input(
            "OpenAI API Anahtarı",
            value=st.session_state.openai_api_key,
            type="password"
        )
        
        st.markdown("---")
        st.markdown("### 🎤 Ses Ayarları")
        voices = ["alloy", "ash", "ballad", "coral", "echo", "fable", "onyx", "nova", "sage", "shimmer", "verse"]
        st.session_state.selected_voice = st.selectbox(
            "Ses Seçin",
            options=voices,
            index=voices.index(st.session_state.selected_voice),
            help="Sesli yanıt için ses seçin"
        )

def setup_qdrant() -> Tuple[QdrantClient, TextEmbedding]:
    """Qdrant istemcisini ve embedding modelini başlatır."""
    if not all([st.session_state.qdrant_url, st.session_state.qdrant_api_key]):
        raise ValueError("Qdrant kimlik bilgileri sağlanmadı")
    
    client = QdrantClient(
        url=st.session_state.qdrant_url,
        api_key=st.session_state.qdrant_api_key
    )
    
    embedding_model = TextEmbedding()
    test_embedding = list(embedding_model.embed(["test"]))[0]
    embedding_dim = len(test_embedding)
    
    try:
        client.create_collection(
            collection_name=COLLECTION_NAME,
            vectors_config=VectorParams(
                size=embedding_dim,
                distance=Distance.COSINE
            )
        )
    except Exception as e:
        if "already exists" not in str(e):
            raise e
    
    return client, embedding_model

def process_pdf(file) -> List:
    """PDF dosyasını işler ve meta verilerle birlikte parçalara ayırır."""
    try:
        with tempfile.NamedTemporaryFile(delete=False, suffix='.pdf') as tmp_file:
            tmp_file.write(file.getvalue())
            loader = PyPDFLoader(tmp_file.name)
            documents = loader.load()
            
            # Kaynak meta verilerini ekle
            for doc in documents:
                doc.metadata.update({
                    "source_type": "pdf",
                    "file_name": file.name,
                    "timestamp": datetime.now().isoformat()
                })
            
            text_splitter = RecursiveCharacterTextSplitter(
                chunk_size=1000,
                chunk_overlap=200
            )
            return text_splitter.split_documents(documents)
    except Exception as e:
        st.error(f"📄 PDF işleme hatası: {str(e)}")
        return []

def store_embeddings(
    client: QdrantClient,
    embedding_model: TextEmbedding,
    documents: List,
    collection_name: str
) -> None:
    """Belge gömme işlemlerini Qdrant'a kaydeder."""
    for doc in documents:
        embedding = list(embedding_model.embed([doc.page_content]))[0]
        client.upsert(
            collection_name=collection_name,
            points=[
                models.PointStruct(
                    id=str(uuid.uuid4()),
                    vector=embedding.tolist(),
                    payload={
                        "content": doc.page_content,
                        **doc.metadata
                    }
                )
            ]
        )

def setup_agents(openai_api_key: str) -> Tuple[Agent, Agent]:
    """İşlemci ve TTS ajanlarını başlatır."""
    os.environ["OPENAI_API_KEY"] = openai_api_key
    
    processor_agent = Agent(
        name="Dokümantasyon İşlemcisi",
        instructions="""Sen yardımcı bir dokümantasyon asistanısın. Görevin:
        1. Sağlanan dokümantasyon içeriğini analiz et
        2. Kullanıcının sorusunu net ve özlü bir şekilde yanıtla
        3. Mevcut olduğunda ilgili örnekleri dahil et
        4. Belirli içeriğe atıfta bulunurken kaynak dosyaları belirt
        5. Yanıtları doğal ve konuşma tarzında tut
        6. Yanıtını yüksek sesle okunması kolay bir şekilde biçimlendir""",
        model="gpt-4o"
    )

    tts_agent = Agent(
        name="Metin-Ses Dönüştürücü Ajan",
        instructions="""Sen bir metin-ses dönüştürücü ajanısın. Görevin:
        1. İşlenmiş dokümantasyon yanıtını doğal konuşmaya dönüştür
        2. Uygun tempo ve vurguyu koru
        3. Teknik terimleri net bir şekilde ele al
        4. Tonu profesyonel ama arkadaşça tut
        5. Daha iyi anlaşılma için uygun duraklamalar kullan
        6. Konuşmanın net ve iyi telaffuz edildiğinden emin ol""",
        model="gpt-4o"
    )
    
    return processor_agent, tts_agent

async def process_query(
    query: str,
    client: QdrantClient,
    embedding_model: TextEmbedding,
    collection_name: str,
    openai_api_key: str,
    voice: str
) -> Dict:
    """Kullanıcı sorgusunu işler ve ses yanıtı oluşturur."""
    try:
        st.info("🔄 Adım 1: Sorgu gömme işlemi oluşturuluyor ve belgeler aranıyor...")
        # Sorgu gömme işlemini al ve ara
        query_embedding = list(embedding_model.embed([query]))[0]
        st.write(f"Oluşturulan gömme boyutu: {len(query_embedding)}")
        
        search_response = client.query_points(
            collection_name=collection_name,
            query=query_embedding.tolist(),
            limit=3,
            with_payload=True
        )
        
        search_results = search_response.points if hasattr(search_response, 'points') else []
        st.write(f"{len(search_results)} ilgili belge bulundu")
        
        if not search_results:
            raise Exception("Vektör veritabanında ilgili belge bulunamadı")
        
        st.info("🔄 Adım 2: Arama sonuçlarından bağlam hazırlanıyor...")
        # Arama sonuçlarından bağlam hazırla
        context = "Aşağıdaki dokümantasyona göre:\n\n"
        for i, result in enumerate(search_results, 1):
            payload = result.payload
            if not payload:
                continue
            content = payload.get('content', '')
            source = payload.get('file_name', 'Bilinmeyen Kaynak')
            context += f"{source} dosyasından:\n{content}\n\n"
            st.write(f"Belge {i} kaynağı: {source}")
        
        context += f"\nKullanıcı Sorusu: {query}\n\n"
        context += "Lütfen yüksek sesle okunması kolay, net ve özlü bir yanıt verin."
        
        st.info("🔄 Adım 3: Ajanlar ayarlanıyor...")
        # Henüz yapılmadıysa ajanları ayarla
        if not st.session_state.processor_agent or not st.session_state.tts_agent:
            processor_agent, tts_agent = setup_agents(openai_api_key)
            st.session_state.processor_agent = processor_agent
            st.session_state.tts_agent = tts_agent
            st.write("Yeni işlemci ve TTS ajanları başlatıldı")
        else:
            st.write("Mevcut ajanlar kullanılıyor")
        
        st.info("🔄 Adım 4: Metin yanıtı oluşturuluyor...")
        # İşlemci ajanını kullanarak metin yanıtı oluştur
        processor_result = await Runner.run(st.session_state.processor_agent, context)
        text_response = processor_result.final_output
        st.write(f"Oluşturulan metin yanıtı uzunluğu: {len(text_response)}")
        
        st.info("🔄 Adım 5: Ses talimatları oluşturuluyor...")
        # TTS ajanını kullanarak ses talimatları oluştur
        tts_result = await Runner.run(st.session_state.tts_agent, text_response)
        voice_instructions = tts_result.final_output
        st.write(f"Oluşturulan ses talimatları uzunluğu: {len(voice_instructions)}")
        
        st.info("🔄 Adım 6: Ses oluşturuluyor ve çalınıyor...")
        # Ses oluştur ve akışla çal
        async_openai = AsyncOpenAI(api_key=openai_api_key)
        
        # Önce akış yanıtı oluştur
        async with async_openai.audio.speech.with_streaming_response.create(
            model="gpt-4o-mini-tts",
            voice=voice,
            input=text_response,
            instructions=voice_instructions,
            response_format="pcm",
        ) as stream_response:
            st.write("Ses çalma başlıyor...")
            # LocalAudioPlayer kullanarak sesi doğrudan çal
            await LocalAudioPlayer().play(stream_response)
            st.write("Ses çalma tamamlandı")
            
            st.write("İndirilebilir MP3 sürümü oluşturuluyor...")
            # İndirme için MP3 olarak da kaydet
            audio_response = await async_openai.audio.speech.create(
                model="gpt-4o-mini-tts",
                voice=voice,
                input=text_response,
                instructions=voice_instructions,
                response_format="mp3"
            )
            
            temp_dir = tempfile.gettempdir()
            audio_path = os.path.join(temp_dir, f"response_{uuid.uuid4()}.mp3")
            
            with open(audio_path, "wb") as f:
                f.write(audio_response.content)
            st.write(f"MP3 dosyası kaydedildi: {audio_path}")
        
        st.success("✅ Sorgu işleme tamamlandı!")
        return {
            "status": "success",
            "text_response": text_response,
            "voice_instructions": voice_instructions,
            "audio_path": audio_path,
            "sources": [r.payload.get('file_name', 'Bilinmeyen Kaynak') for r in search_results if r.payload]
        }
    
    except Exception as e:
        st.error(f"❌ Sorgu işleme sırasında hata: {str(e)}")
        return {
            "status": "error",
            "error": str(e),
            "query": query
        }

def main() -> None:
    """Ana uygulama işlevi."""
    st.set_page_config(
        page_title="Sesli RAG Ajanı",
        page_icon="🎙️",
        layout="wide"
    )
    
    init_session_state()
    setup_sidebar()
    
    st.title("🎙️ Sesli RAG Ajanı")
    st.info("API anahtarlarınızı yapılandırın ve PDF belgelerini yükleyin. Ardından, hem metin hem de sesli yanıtlar almak için sorularınızı sorun!")
    
    # Dosya yükleme bölümü
    uploaded_file = st.file_uploader("PDF Yükle", type=["pdf"])
    
    if uploaded_file:
        file_name = uploaded_file.name
        if file_name not in st.session_state.processed_documents:
            with st.spinner('PDF işleniyor...'):
                try:
                    # Henüz yapılmadıysa Qdrant'ı ayarla
                    if not st.session_state.client:
                        client, embedding_model = setup_qdrant()
                        st.session_state.client = client
                        st.session_state.embedding_model = embedding_model
                    
                    # Belgeyi işle ve kaydet
                    documents = process_pdf(uploaded_file)
                    if documents:
                        store_embeddings(
                            st.session_state.client,
                            st.session_state.embedding_model,
                            documents,
                            COLLECTION_NAME
                        )
                        st.session_state.processed_documents.append(file_name)
                        st.success(f"✅ PDF eklendi: {file_name}")
                        st.session_state.setup_complete = True
                except Exception as e:
                    st.error(f"Belge işleme hatası: {str(e)}")
    
    # İşlenmiş belgeleri göster
    if st.session_state.processed_documents:
        st.sidebar.header("📚 İşlenmiş Belgeler")
        for doc in st.session_state.processed_documents:
            st.sidebar.text(f"📄 {doc}")
    
    # Sorgu arayüzü
    query = st.text_input(
        "Dokümantasyon hakkında ne öğrenmek istersiniz?",
        placeholder="Örn: API isteklerini nasıl doğrularım?",
        disabled=not st.session_state.setup_complete
    )
    
    if query and st.session_state.setup_complete:
        with st.status("Sorgunuz işleniyor...", expanded=True) as status:
            try:
                result = asyncio.run(process_query(
                    query,
                    st.session_state.client,
                    st.session_state.embedding_model,
                    COLLECTION_NAME,
                    st.session_state.openai_api_key,
                    st.session_state.selected_voice
                ))
                
                if result["status"] == "success":
                    status.update(label="✅ Sorgu işlendi!", state="complete")
                    
                    st.markdown("### Yanıt:")
                    st.write(result["text_response"])
                    
                    if "audio_path" in result:
                        st.markdown(f"### 🔊 Sesli Yanıt (Ses: {st.session_state.selected_voice})")
                        st.audio(result["audio_path"], format="audio/mp3", start_time=0)
                        
                        with open(result["audio_path"], "rb") as audio_file:
                            audio_bytes = audio_file.read()
                            st.download_button(
                                label="📥 Sesli Yanıtı İndir",
                                data=audio_bytes,
                                file_name=f"voice_response_{st.session_state.selected_voice}.mp3",
                                mime="audio/mp3"
                            )
                    
                    st.markdown("### Kaynaklar:")
                    for source in result["sources"]:
                        st.markdown(f"- {source}")
                else:
                    status.update(label="❌ Sorgu işleme hatası", state="error")
                    st.error(f"Hata: {result.get('error', 'Bilinmeyen bir hata oluştu')}")
            
            except Exception as e:
                status.update(label="❌ Sorgu işleme hatası", state="error")
                st.error(f"Sorgu işleme hatası: {str(e)}")
    
    elif not st.session_state.setup_complete:
        st.info("👈 Lütfen önce sistemi yapılandırın ve belgeleri yükleyin!")

if __name__ == "__main__":
    main()