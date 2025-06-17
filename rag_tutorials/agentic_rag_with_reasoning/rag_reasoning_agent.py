import streamlit as st
from agno.agent import Agent, RunEvent
from agno.embedder.openai import OpenAIEmbedder
from agno.knowledge.url import UrlKnowledge
from agno.models.anthropic import Claude
from agno.tools.reasoning import ReasoningTools
from agno.vectordb.lancedb import LanceDb, SearchType
from dotenv import load_dotenv
import os

# Ortam değişkenlerini yükle
load_dotenv()

# Sayfa yapılandırması
st.set_page_config(
    page_title="Akıllı RAG ile Akıl Yürütme", 
    page_icon="🧐", 
    layout="wide"
)

# Ana başlık ve açıklama
st.title("🧐 Akıllı RAG ile Akıl Yürütme")
st.markdown("""
Bu uygulama şunları yapan bir yapay zeka ajanını gösterir:
1. **Bilgi Kaynaklarından** ilgili bilgileri **alır**
2. Bilgileri adım adım **akıl yürüterek** işler
3. Sorularınızı **kaynaklarla birlikte** yanıtlar

Başlamak için API anahtarlarınızı aşağıya girin!
""")

# API Anahtarları Bölümü
st.subheader("🔑 API Anahtarları")
col1, col2 = st.columns(2)
with col1:
    anthropic_key = st.text_input(
        "Anthropic API Anahtarı", 
        type="password",
        value=os.getenv("ANTHROPIC_API_KEY", ""),
        help="Anahtarınızı https://console.anthropic.com/ adresinden alın"
    )
with col2:
    openai_key = st.text_input(
        "OpenAI API Anahtarı", 
        type="password",
        value=os.getenv("OPENAI_API_KEY", ""),
        help="Anahtarınızı https://platform.openai.com/ adresinden alın"
    )

# API anahtarlarının girilip girilmediğini kontrol et
if anthropic_key and openai_key:
    
    # Bilgi tabanını başlat (yeniden yüklemeyi önlemek için önbelleğe alınır)
    @st.cache_resource(show_spinner="📚 Bilgi tabanı yükleniyor...")
    def load_knowledge() -> UrlKnowledge:
        """Vektör veritabanı ile bilgi tabanını yükle ve başlat"""
        kb = UrlKnowledge(
            urls=["https://docs.agno.com/introduction/agents.md"],  # Varsayılan URL
            vector_db=LanceDb(
                uri="tmp/lancedb",
                table_name="agno_docs",
                search_type=SearchType.vector,  # Vektör araması kullan
                embedder=OpenAIEmbedder(
                    api_key=openai_key
                ),
            ),
        )
        kb.load(recreate=True)  # Belgeleri vektör veritabanına yükle
        return kb

    # Ajanı başlat (yeniden yüklemeyi önlemek için önbelleğe alınır)
    @st.cache_resource(show_spinner="🤖 Ajan yükleniyor...")
    def load_agent(_kb: UrlKnowledge) -> Agent:
        """Akıl yürütme yetenekleriyle bir ajan oluştur"""
        return Agent(
            model=Claude(
                id="claude-sonnet-4-20250514", 
                api_key=anthropic_key
            ),
            knowledge=_kb,
            search_knowledge=True,  # Bilgi aramayı etkinleştir
            tools=[ReasoningTools(add_instructions=True)],  # Akıl yürütme araçlarını ekle
            instructions=[
                "Yanıtınızda kaynakları belirtin.",
                "Soruyu yanıtlamadan önce her zaman bilgilerinizi arayın.",
            ],
            markdown=True,  # Markdown biçimlendirmeyi etkinleştir
        )

    # Bilgi ve ajanı yükle
    knowledge = load_knowledge()
    agent = load_agent(knowledge)

    # Bilgi yönetimi için kenar çubuğu
    with st.sidebar:
        st.header("📚 Bilgi Kaynakları")
        st.markdown("Bilgi tabanını genişletmek için URL'ler ekleyin:")
        
        # Mevcut URL'leri göster
        st.write("**Mevcut kaynaklar:**")
        for i, url in enumerate(knowledge.urls):
            st.text(f"{i+1}. {url}")
        
        # Yeni URL ekle
        st.divider()
        new_url = st.text_input(
            "Yeni URL Ekle", 
            placeholder="https://example.com/docs",
            help="Bilgi tabanına eklenecek URL'yi girin"
        )
        
        if st.button("➕ URL Ekle", type="primary"):
            if new_url:
                with st.spinner("📥 Yeni belgeler yükleniyor..."):
                    knowledge.urls.append(new_url)
                    knowledge.load(
                        recreate=False,  # Veritabanını yeniden oluşturma
                        upsert=True,     # Mevcut belgeleri güncelle
                        skip_existing=True  # Zaten yüklenmiş belgeleri atla
                    )
                st.success(f"✅ Eklendi: {new_url}")
                st.rerun()  # Yeni URL'yi göstermek için yenile
            else:
                st.error("Lütfen bir URL girin")

    # Ana sorgu bölümü
    st.divider()
    st.subheader("🤔 Bir Soru Sorun")
    
    # Sorgu girişi
    query = st.text_area(
        "Sorunuz:",
        value="Ajanlar nedir?",
        height=100,
        help="Yüklenen bilgi kaynakları hakkında herhangi bir şey sorun"
    )
    
    # Çalıştır düğmesi
    if st.button("🚀 Akıl Yürütme ile Yanıt Al", type="primary"):
        if query:
            # Akış güncellemeleri için konteynerler oluştur
            col1, col2 = st.columns([1, 1])
            
            with col1:
                st.markdown("### 🧠 Akıl Yürütme Süreci")
                reasoning_container = st.container()
                reasoning_placeholder = reasoning_container.empty()
            
            with col2:
                st.markdown("### 💡 Yanıt")
                answer_container = st.container()
                answer_placeholder = answer_container.empty()
            
            # İçerik biriktirmek için değişkenler
            citations = []
            answer_text = ""
            reasoning_text = ""
            
            # Ajanın yanıtını akışla
            with st.spinner("🔍 Aranıyor ve akıl yürütülüyor..."):
                for chunk in agent.run(
                    query,
                    stream=True,  # Akışı etkinleştir
                    show_full_reasoning=True,  # Akıl yürütme adımlarını göster
                    stream_intermediate_steps=True,  # Ara güncellemeleri akışla
                ):
                    # Akıl yürütme görüntüsünü güncelle
                    if chunk.reasoning_content:
                        reasoning_text = chunk.reasoning_content
                        reasoning_placeholder.markdown(
                            reasoning_text, 
                            unsafe_allow_html=True
                        )
                    
                    # Yanıt görüntüsünü güncelle
                    if chunk.content and chunk.event in {RunEvent.run_response, RunEvent.run_completed}:
                        if isinstance(chunk.content, str):
                            answer_text += chunk.content
                            answer_placeholder.markdown(
                                answer_text, 
                                unsafe_allow_html=True
                            )
                    
                    # Kaynakları topla
                    if chunk.citations and chunk.citations.urls:
                        citations = chunk.citations.urls
            
            # Kaynakları göster (varsa)
            if citations:
                st.divider()
                st.subheader("📚 Kaynaklar")
                for cite in citations:
                    title = cite.title or cite.url
                    st.markdown(f"- [{title}]({cite.url})")
        else:
            st.error("Lütfen bir soru girin")

else:
    # API anahtarları eksikse talimatları göster
    st.info("""
    👋 **Hoş geldiniz! Bu uygulamayı kullanmak için şunlara ihtiyacınız var:**
    
    1. **Anthropic API Anahtarı** - Claude AI modeli için
       - [console.anthropic.com](https://console.anthropic.com/) adresinden kaydolun
    
    2. **OpenAI API Anahtarı** - Gömme işlemleri için
       - [platform.openai.com](https://platform.openai.com/) adresinden kaydolun
    
    Her iki anahtara da sahip olduğunuzda, başlamak için yukarıya girin!
    """)

# Açıklama ile altbilgi
st.divider()
with st.expander("📖 Nasıl Çalışır"):
    st.markdown("""
    **Bu uygulama, akıllı bir soru-cevap sistemi oluşturmak için Agno çerçevesini kullanır:**
    
    1. **Bilgi Yükleme**: URL'ler işlenir ve bir vektör veritabanında (LanceDB) saklanır
    2. **Vektör Araması**: İlgili bilgileri bulmak için OpenAI'nin gömme işlemlerini kullanır
    3. **Akıl Yürütme Araçları**: Ajan, sorunları adım adım düşünmek için özel araçlar kullanır
    4. **Claude AI**: Anthropic'in Claude modeli bilgileri işler ve yanıtlar oluşturur
    
    **Temel Bileşenler:**
    - `UrlKnowledge`: URL'lerden belge yüklemeyi yönetir
    - `LanceDb`: Verimli benzerlik araması için vektör veritabanı
    - `OpenAIEmbedder`: OpenAI'nin gömme modelini kullanarak metni gömme işlemlerine dönüştürür
    - `ReasoningTools`: Adım adım akıl yürütmeyi sağlar
    - `Agent`: Soruları yanıtlamak için her şeyi düzenler
    """)