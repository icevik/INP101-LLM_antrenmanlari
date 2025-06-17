import streamlit as st
from agno.agent import Agent
from agno.knowledge.pdf import PDFKnowledgeBase, PDFReader
from agno.vectordb.qdrant import Qdrant
from agno.tools.duckduckgo import DuckDuckGoTools
from agno.models.openai import OpenAIChat
from agno.embedder.openai import OpenAIEmbedder
import tempfile
import os
from agno.document.chunking.document import DocumentChunking

def init_session_state():
    """Oturum durumu değişkenlerini başlat"""
    if 'openai_api_key' not in st.session_state:
        st.session_state.openai_api_key = None
    if 'qdrant_api_key' not in st.session_state:
        st.session_state.qdrant_api_key = None
    if 'qdrant_url' not in st.session_state:
        st.session_state.qdrant_url = None
    if 'vector_db' not in st.session_state:
        st.session_state.vector_db = None
    if 'legal_team' not in st.session_state:
        st.session_state.legal_team = None
    if 'knowledge_base' not in st.session_state:
        st.session_state.knowledge_base = None
    if 'processed_files' not in st.session_state:
        st.session_state.processed_files = set()

COLLECTION_NAME = "legal_documents"

def init_qdrant():
    """Qdrant istemcisini yapılandırılmış ayarlarla başlat"""
    if not all([st.session_state.qdrant_api_key, st.session_state.qdrant_url]):
        return None
    try:
        vector_db = Qdrant(
            collection=COLLECTION_NAME,
            url=st.session_state.qdrant_url,
            api_key=st.session_state.qdrant_api_key,
            embedder=OpenAIEmbedder(
                id="text-embedding-3-small", 
                api_key=st.session_state.openai_api_key
            )
        )
        return vector_db
    except Exception as e:
        st.error(f"🔴 Qdrant bağlantısı başarısız: {str(e)}")
        return None

def process_document(uploaded_file, vector_db: Qdrant):
    """
    Belgeyi işle, gömme oluştur ve Qdrant vektör veritabanında sakla
    
    Args:
        uploaded_file: Streamlit yüklenen dosya nesnesi
        vector_db (Qdrant): Agno'dan başlatılmış Qdrant örneği
    
    Returns:
        PDFKnowledgeBase: İşlenmiş belgelerle başlatılmış bilgi tabanı
    """
    if not st.session_state.openai_api_key:
        raise ValueError("OpenAI API anahtarı sağlanmadı")
        
    os.environ['OPENAI_API_KEY'] = st.session_state.openai_api_key
    
    try:
        with tempfile.NamedTemporaryFile(delete=False, suffix='.pdf') as temp_file:
            temp_file.write(uploaded_file.getvalue())
            temp_file_path = temp_file.name
        
        st.info("Belge yükleniyor ve işleniyor...")
        
        knowledge_base = PDFKnowledgeBase(
            path=temp_file_path,
            vector_db=vector_db,
            reader=PDFReader(),
            chunking_strategy=DocumentChunking(
                chunk_size=1000,
                overlap=200
            )
        )
        
        with st.spinner('📤 Belgeler bilgi tabanına yükleniyor...'):
            try:
                knowledge_base.load(recreate=True, upsert=True)
                st.success("✅ Belgeler başarıyla saklandı!")
            except Exception as e:
                st.error(f"Belge yükleme hatası: {str(e)}")
                raise
        
        try:
            os.unlink(temp_file_path)
        except Exception:
            pass
            
        return knowledge_base
            
    except Exception as e:
        st.error(f"Belge işleme hatası: {str(e)}")
        raise Exception(f"Belge işleme hatası: {str(e)}")

def main():
    st.set_page_config(page_title="Hukuki Belge Analizörü", layout="wide")
    init_session_state()

    st.title("Yapay Zeka Hukuk Ekibi 👨‍⚖️")

    with st.sidebar:
        st.header("🔑 API Yapılandırması")
   
        openai_key = st.text_input(
            "OpenAI API Anahtarı",
            type="password",
            value=st.session_state.openai_api_key if st.session_state.openai_api_key else "",
            help="OpenAI API anahtarınızı girin"
        )
        if openai_key:
            st.session_state.openai_api_key = openai_key

        qdrant_key = st.text_input(
            "Qdrant API Anahtarı",
            type="password",
            value=st.session_state.qdrant_api_key if st.session_state.qdrant_api_key else "",
            help="Qdrant API anahtarınızı girin"
        )
        if qdrant_key:
            st.session_state.qdrant_api_key = qdrant_key

        qdrant_url = st.text_input(
            "Qdrant URL",
            value=st.session_state.qdrant_url if st.session_state.qdrant_url else "",
            help="Qdrant örneği URL'nizi girin"
        )
        if qdrant_url:
            st.session_state.qdrant_url = qdrant_url

        if all([st.session_state.qdrant_api_key, st.session_state.qdrant_url]):
            try:
                if not st.session_state.vector_db:
                    st.session_state.vector_db = init_qdrant()
                    if st.session_state.vector_db:
                        st.success("Qdrant'a başarıyla bağlanıldı!")
            except Exception as e:
                st.error(f"Qdrant'a bağlanma başarısız: {str(e)}")

        st.divider()

        if all([st.session_state.openai_api_key, st.session_state.vector_db]):
            st.header("📄 Belge Yükleme")
            uploaded_file = st.file_uploader("Hukuki Belge Yükle", type=['pdf'])
            
            if uploaded_file:
                if uploaded_file.name not in st.session_state.processed_files:
                    with st.spinner("Belge işleniyor..."):
                        try:
                            knowledge_base = process_document(uploaded_file, st.session_state.vector_db)
                            
                            if knowledge_base:
                                st.session_state.knowledge_base = knowledge_base
                                st.session_state.processed_files.add(uploaded_file.name)
                                
                                legal_researcher = Agent(
                                    name="Hukuk Araştırmacısı",
                                    role="Hukuk araştırma uzmanı",
                                    model=OpenAIChat(id="gpt-4.1"),
                                    tools=[DuckDuckGoTools()],
                                    knowledge=st.session_state.knowledge_base,
                                    search_knowledge=True,
                                    instructions=[
                                        "İlgili hukuki davaları ve emsal kararları bul ve alıntıla",
                                        "Kaynaklarla birlikte detaylı araştırma özetleri sun",
                                        "Yüklenen belgeden spesifik bölümlere referans ver",
                                        "Her zaman bilgi tabanında ilgili bilgileri ara"
                                    ],
                                    show_tool_calls=True,
                                    markdown=True
                                )

                                contract_analyst = Agent(
                                    name="Sözleşme Analisti",
                                    role="Sözleşme analiz uzmanı",
                                    model=OpenAIChat(id="gpt-4.1"),
                                    knowledge=st.session_state.knowledge_base,
                                    search_knowledge=True,
                                    instructions=[
                                        "Sözleşmeleri detaylı incele",
                                        "Önemli şartları ve potansiyel sorunları belirle",
                                        "Belgeden spesifik maddelere referans ver"
                                    ],
                                    markdown=True
                                )

                                legal_strategist = Agent(
                                    name="Hukuk Stratejisti", 
                                    role="Hukuk stratejisi uzmanı",
                                    model=OpenAIChat(id="gpt-4.1"),
                                    knowledge=st.session_state.knowledge_base,
                                    search_knowledge=True,
                                    instructions=[
                                        "Kapsamlı hukuki stratejiler geliştir",
                                        "Uygulanabilir öneriler sun",
                                        "Hem riskleri hem de fırsatları değerlendir"
                                    ],
                                    markdown=True
                                )

                                st.session_state.legal_team = Agent(
                                    name="Hukuk Ekibi Lideri",
                                    role="Hukuk ekibi koordinatörü",
                                    model=OpenAIChat(id="gpt-4.1"),
                                    team=[legal_researcher, contract_analyst, legal_strategist],
                                    knowledge=st.session_state.knowledge_base,
                                    search_knowledge=True,
                                    instructions=[
                                        "Ekip üyeleri arasında analiz koordinasyonu sağla",
                                        "Kapsamlı yanıtlar sun",
                                        "Tüm önerilerin uygun şekilde kaynaklandırıldığından emin ol",
                                        "Yüklenen belgenin spesifik bölümlerine referans ver",
                                        "Görevleri devretmeden önce her zaman bilgi tabanında ara"
                                    ],
                                    show_tool_calls=True,
                                    markdown=True
                                )
                                
                                st.success("✅ Belge işlendi ve ekip başlatıldı!")
                                
                        except Exception as e:
                            st.error(f"Belge işleme hatası: {str(e)}")
                else:
                    st.success("✅ Belge zaten işlendi ve ekip hazır!")

            st.divider()
            st.header("🔍 Analiz Seçenekleri")
            analysis_type = st.selectbox(
                "Analiz Türünü Seçin",
                [
                    "Sözleşme İncelemesi",
                    "Hukuk Araştırması",
                    "Risk Değerlendirmesi",
                    "Uyumluluk Kontrolü",
                    "Özel Sorgu"
                ]
            )
        else:
            st.warning("Lütfen devam etmek için tüm API kimlik bilgilerini yapılandırın")

    if not all([st.session_state.openai_api_key, st.session_state.vector_db]):
        st.info("👈 Başlamak için lütfen yan menüden API kimlik bilgilerinizi yapılandırın")
    elif not uploaded_file:
        st.info("👈 Analiz başlatmak için lütfen bir hukuki belge yükleyin")
    elif st.session_state.legal_team:
        analysis_icons = {
            "Sözleşme İncelemesi": "📑",
            "Hukuk Araştırması": "🔍",
            "Risk Değerlendirmesi": "⚠️",
            "Uyumluluk Kontrolü": "✅",
            "Özel Sorgu": "💭"
        }

        st.header(f"{analysis_icons[analysis_type]} {analysis_type} Analizi")
  
        analysis_configs = {
            "Sözleşme İncelemesi": {
                "query": "Bu sözleşmeyi incele ve önemli şartları, yükümlülükleri ve potansiyel sorunları belirle.",
                "agents": ["Sözleşme Analisti"],
                "description": "Şartlar ve yükümlülüklere odaklanan detaylı sözleşme analizi"
            },
            "Hukuk Araştırması": {
                "query": "Bu belgeyle ilgili ilgili davaları ve emsal kararları araştır.",
                "agents": ["Hukuk Araştırmacısı"],
                "description": "İlgili hukuki davalar ve emsal kararlar üzerine araştırma"
            },
            "Risk Değerlendirmesi": {
                "query": "Bu belgedeki potansiyel hukuki riskleri ve sorumlulukları analiz et.",
                "agents": ["Sözleşme Analisti", "Hukuk Stratejisti"],
                "description": "Birleşik risk analizi ve stratejik değerlendirme"
            },
            "Uyumluluk Kontrolü": {
                "query": "Bu belgeyi düzenleyici uyumluluk sorunları açısından kontrol et.",
                "agents": ["Hukuk Araştırmacısı", "Sözleşme Analisti", "Hukuk Stratejisti"],
                "description": "Kapsamlı uyumluluk analizi"
            },
            "Özel Sorgu": {
                "query": None,
                "agents": ["Hukuk Araştırmacısı", "Sözleşme Analisti", "Hukuk Stratejisti"],
                "description": "Tüm mevcut ajanları kullanan özel analiz"
            }
        }

        st.info(f"📋 {analysis_configs[analysis_type]['description']}")
        st.write(f"🤖 Aktif Hukuk Yapay Zeka Ajanları: {', '.join(analysis_configs[analysis_type]['agents'])}")

        if analysis_type == "Özel Sorgu":
            user_query = st.text_area(
                "Spesifik sorgunuzu girin:",
                help="Analiz etmek istediğiniz özel soruları veya noktaları ekleyin"
            )
        else:
            user_query = None

        if st.button("Analiz Et"):
            if analysis_type == "Özel Sorgu" and not user_query:
                st.warning("Lütfen bir sorgu girin")
            else:
                with st.spinner("Belge analiz ediliyor..."):
                    try:
                        os.environ['OPENAI_API_KEY'] = st.session_state.openai_api_key
                        
                        if analysis_type != "Özel Sorgu":
                            combined_query = f"""
                            Yüklenen belgeyi referans alarak:
                            
                            Birincil Analiz Görevi: {analysis_configs[analysis_type]['query']}
                            Odak Alanları: {', '.join(analysis_configs[analysis_type]['agents'])}
                            
                            Lütfen bilgi tabanında ara ve belgeden spesifik referanslar sağla.
                            """
                        else:
                            combined_query = f"""
                            Yüklenen belgeyi referans alarak:
                            
                            {user_query}
                            
                            Lütfen bilgi tabanında ara ve belgeden spesifik referanslar sağla.
                            Odak Alanları: {', '.join(analysis_configs[analysis_type]['agents'])}
                            """

                        response = st.session_state.legal_team.run(combined_query)
                        
                        tabs = st.tabs(["Analiz", "Önemli Noktalar", "Öneriler"])
                        
                        with tabs[0]:
                            st.markdown("### Detaylı Analiz")
                            if response.content:
                                st.markdown(response.content)
                            else:
                                for message in response.messages:
                                    if message.role == 'assistant' and message.content:
                                        st.markdown(message.content)
                        
                        with tabs[1]:
                            st.markdown("### Önemli Noktalar")
                            key_points_response = st.session_state.legal_team.run(
                                f"""Bu önceki analize dayanarak:    
                                {response.content}
                                
                                Lütfen önemli noktaları maddeler halinde özetleyin.
                                Şu alanlardaki içgörülere odaklanın: {', '.join(analysis_configs[analysis_type]['agents'])}"""
                            )
                            if key_points_response.content:
                                st.markdown(key_points_response.content)
                            else:
                                for message in key_points_response.messages:
                                    if message.role == 'assistant' and message.content:
                                        st.markdown(message.content)
                        
                        with tabs[2]:
                            st.markdown("### Öneriler")
                            recommendations_response = st.session_state.legal_team.run(
                                f"""Bu önceki analize dayanarak:
                                {response.content}
                                
                                Analize dayalı olarak önemli önerileriniz nelerdir, en iyi eylem planı nedir?
                                Şu alanlardan spesifik öneriler sunun: {', '.join(analysis_configs[analysis_type]['agents'])}"""
                            )
                            if recommendations_response.content:
                                st.markdown(recommendations_response.content)
                            else:
                                for message in recommendations_response.messages:
                                    if message.role == 'assistant' and message.content:
                                        st.markdown(message.content)

                    except Exception as e:
                        st.error(f"Analiz sırasında hata: {str(e)}")
    else:
        st.info("Lütfen analiz başlatmak için bir hukuki belge yükleyin")

if __name__ == "__main__":
    main() 