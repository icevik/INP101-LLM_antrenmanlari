import streamlit as st
from agno.agent import Agent
from agno.knowledge.pdf import PDFKnowledgeBase, PDFReader
from agno.vectordb.qdrant import Qdrant
from agno.models.ollama import Ollama
from agno.embedder.ollama import OllamaEmbedder
import tempfile
import os

def init_session_state():
    if 'vector_db' not in st.session_state:
        st.session_state.vector_db = None
    if 'legal_team' not in st.session_state:
        st.session_state.legal_team = None
    if 'knowledge_base' not in st.session_state:
        st.session_state.knowledge_base = None

def init_qdrant():
    """Yerel Qdrant vektör veritabanını başlat"""
    return Qdrant(
        collection="legal_knowledge",
        url="http://localhost:6333", 
        embedder=OllamaEmbedder(model="openhermes")
    )

def process_document(uploaded_file, vector_db: Qdrant):
    """Yerel kaynakları kullanarak belgeyi işle"""
    with tempfile.TemporaryDirectory() as temp_dir:
        temp_file_path = os.path.join(temp_dir, uploaded_file.name)
        with open(temp_file_path, "wb") as f:
            f.write(uploaded_file.getbuffer())

        try:
            st.write("Belge işleniyor...")
            # Yerel embedder ile bilgi tabanı oluştur
            knowledge_base = PDFKnowledgeBase(
                path=temp_dir,
                vector_db=vector_db,
                reader=PDFReader(chunk=True),
                recreate_vector_db=True
            )
            
            st.write("Bilgi tabanı yükleniyor...")
            knowledge_base.load()
            
            # Bilgi tabanını doğrula
            st.write("Bilgi tabanı doğrulanıyor...")
            test_results = knowledge_base.search("test")
            if not test_results:
                raise Exception("Bilgi tabanı doğrulaması başarısız")
                
            st.write("Bilgi tabanı hazır!")
            return knowledge_base
            
        except Exception as e:
            raise Exception(f"Belge işlenirken hata oluştu: {str(e)}")

def main():
    st.set_page_config(page_title="Yerel Hukuki Belge Analizörü", layout="wide")
    init_session_state()

    st.title("Yerel Yapay Zeka Hukuk Ekibi")

    # Yerel Qdrant'ı başlat
    if not st.session_state.vector_db:
        try:
            st.session_state.vector_db = init_qdrant()
            st.success("Yerel Qdrant'a bağlandı!")
        except Exception as e:
            st.error(f"Qdrant'a bağlanılamadı: {str(e)}")
            return

    # Belge yükleme bölümü
    st.header("📄 Belge Yükleme")
    uploaded_file = st.file_uploader("Hukuki Belge Yükle", type=['pdf'])
    
    if uploaded_file:
        with st.spinner("Belge işleniyor..."):
            try:
                knowledge_base = process_document(uploaded_file, st.session_state.vector_db)
                st.session_state.knowledge_base = knowledge_base
                
                # Llama modeli ile ajanları başlat
                legal_researcher = Agent(
                    name="Hukuk Araştırmacısı",
                    role="Hukuk araştırma uzmanı",
                    model=Ollama(id="llama3.1:8b"),  
                    knowledge=st.session_state.knowledge_base,
                    search_knowledge=True,
                    instructions=[
                        "İlgili hukuki davaları ve emsal kararları bul ve alıntıla",
                        "Kaynaklarla birlikte detaylı araştırma özetleri sun",
                        "Yüklenen belgeden spesifik bölümlere referans ver"
                    ],
                    markdown=True
                )

                contract_analyst = Agent(
                    name="Sözleşme Analisti",
                    role="Sözleşme analiz uzmanı",
                    model=Ollama(id="llama3.1:8b"),
                    knowledge=knowledge_base,
                    search_knowledge=True,
                    instructions=[
                        "Sözleşmeleri detaylı incele",
                        "Temel şartları ve potansiyel sorunları belirle",
                        "Belgeden spesifik maddelere referans ver"
                    ],
                    markdown=True
                )

                legal_strategist = Agent(
                    name="Hukuk Stratejisti", 
                    role="Hukuk stratejisi uzmanı",
                    model=Ollama(id="llama3.1:8b"),
                    knowledge=knowledge_base,
                    search_knowledge=True,
                    instructions=[
                        "Kapsamlı hukuki stratejiler geliştir",
                        "Uygulanabilir öneriler sun",
                        "Hem riskleri hem de fırsatları değerlendir"
                    ],
                    markdown=True
                )

                # Hukuk Ajan Ekibi
                st.session_state.legal_team = Agent(
                    name="Hukuk Ekip Lideri",
                    role="Hukuk ekip koordinatörü",
                    model=Ollama(id="llama3.1:8b"),
                    team=[legal_researcher, contract_analyst, legal_strategist],
                    knowledge=st.session_state.knowledge_base,
                    search_knowledge=True,
                    instructions=[
                        "Ekip üyeleri arasında analiz koordinasyonu sağla",
                        "Kapsamlı yanıtlar sun",
                        "Tüm önerilerin uygun şekilde kaynaklandırılmasını sağla",
                        "Yüklenen belgenin spesifik bölümlerine referans ver"
                    ],
                    markdown=True
                )
                
                st.success("✅ Belge işlendi ve ekip başlatıldı!")
                    
            except Exception as e:
                st.error(f"Belge işlenirken hata oluştu: {str(e)}")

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

    # Ana içerik alanı
    if not st.session_state.vector_db:
        st.info("👈 Qdrant bağlantısı bekleniyor...")
    elif not uploaded_file:
        st.info("👈 Lütfen analiz başlatmak için bir hukuki belge yükleyin")
    elif st.session_state.legal_team:
        st.header("Belge Analizi")
  
        analysis_configs = {
            "Sözleşme İncelemesi": {
                "query": "Bu sözleşmeyi incele ve temel şartları, yükümlülükleri ve potansiyel sorunları belirle.",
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
        st.write(f"🤖 Aktif Ajanlar: {', '.join(analysis_configs[analysis_type]['agents'])}")

        user_query = st.text_area(
            "Spesifik sorgunuzu girin:",
            help="Analiz etmek istediğiniz özel soruları veya noktaları ekleyin"
        )

        if st.button("Analiz Et"):
            if user_query or analysis_type != "Özel Sorgu":
                with st.spinner("Belge analiz ediliyor..."):
                    try:
                        # Önceden tanımlanmış ve kullanıcı sorgularını birleştir
                        if analysis_type != "Özel Sorgu":
                            combined_query = f"""
                            Yüklenen belgeyi referans alarak:
                            
                            Birincil Analiz Görevi: {analysis_configs[analysis_type]['query']}
                            Ek Kullanıcı Sorgusu: {user_query if user_query else 'Yok'}
                            
                            Odak Alanları: {', '.join(analysis_configs[analysis_type]['agents'])}
                            
                            Lütfen bilgi tabanında arama yapın ve belgeden spesifik referanslar sağlayın.
                            """
                        else:
                            combined_query = user_query

                        response = st.session_state.legal_team.run(combined_query)
                        
                        # Sonuçları sekmelerde göster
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
                                Şu alanlardan gelen içgörülere odaklanın: {', '.join(analysis_configs[analysis_type]['agents'])}"""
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
                                
                                Analize dayalı olarak temel önerileriniz nelerdir, en iyi eylem planı nedir?
                                Şu alanlardan spesifik öneriler sunun: {', '.join(analysis_configs[analysis_type]['agents'])}"""
                            )
                            if recommendations_response.content:
                                st.markdown(recommendations_response.content)
                            else:
                                for message in recommendations_response.messages:
                                    if message.role == 'assistant' and message.content:
                                        st.markdown(message.content)

                    except Exception as e:
                        st.error(f"Analiz sırasında hata oluştu: {str(e)}")
            else:
                st.warning("Lütfen bir sorgu girin veya bir analiz türü seçin")
    else:
        st.info("Lütfen analiz başlatmak için bir hukuki belge yükleyin")

if __name__ == "__main__":
    main()
