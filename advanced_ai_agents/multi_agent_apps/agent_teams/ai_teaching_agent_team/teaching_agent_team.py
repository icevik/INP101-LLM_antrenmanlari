import streamlit as st
from agno.agent import Agent, RunResponse
from agno.models.openai import OpenAIChat
from composio_phidata import Action, ComposioToolSet
import os
from agno.tools.arxiv import ArxivTools
from agno.utils.pprint import pprint_run_response
from agno.tools.serpapi import SerpApiTools

# Sayfa yapılandırması
st.set_page_config(page_title="👨‍🏫 AI Öğretim Ajan Ekibi", layout="centered")

# API anahtarları ve konu için oturum durumunu başlat
if 'openai_api_key' not in st.session_state:
    st.session_state['openai_api_key'] = ''
if 'composio_api_key' not in st.session_state:
    st.session_state['composio_api_key'] = ''
if 'serpapi_api_key' not in st.session_state:
    st.session_state['serpapi_api_key'] = ''
if 'topic' not in st.session_state:
    st.session_state['topic'] = ''

# API anahtarları için Streamlit kenar çubuğu
with st.sidebar:
    st.title("API Anahtarları Yapılandırması")
    st.session_state['openai_api_key'] = st.text_input("OpenAI API Anahtarınızı Girin", type="password").strip()
    st.session_state['composio_api_key'] = st.text_input("Composio API Anahtarınızı Girin", type="password").strip()
    st.session_state['serpapi_api_key'] = st.text_input("SerpAPI Anahtarınızı Girin", type="password").strip()
    
    # Terminal yanıtları hakkında bilgi
    st.info("Not: Ayrıca yürütme sonrasında ayrıntılı ajan yanıtlarını\nterminalinizde görüntüleyebilirsiniz.")

# API anahtarlarını doğrula
if not st.session_state['openai_api_key'] or not st.session_state['composio_api_key'] or not st.session_state['serpapi_api_key']:
    st.error("Lütfen kenar çubuğuna OpenAI, Composio ve SerpAPI anahtarlarını girin.")
    st.stop()

# OpenAI API anahtarını ve Composio API anahtarını oturum durumundan ayarla
os.environ["OPENAI_API_KEY"] = st.session_state['openai_api_key']

try:
    composio_toolset = ComposioToolSet(api_key=st.session_state['composio_api_key'])
    google_docs_tool = composio_toolset.get_tools(actions=[Action.GOOGLEDOCS_CREATE_DOCUMENT])[0]
    google_docs_tool_update = composio_toolset.get_tools(actions=[Action.GOOGLEDOCS_UPDATE_EXISTING_DOCUMENT])[0]
except Exception as e:
    st.error(f"ComposioToolSet başlatılırken hata oluştu: {e}")
    st.stop()

# Profesör ajanını oluştur (eski adıyla KnowledgeBuilder)
professor_agent = Agent(
    name="Profesör",
    role="Araştırma ve Bilgi Uzmanı", 
    model=OpenAIChat(id="gpt-4o-mini", api_key=st.session_state['openai_api_key']),
    tools=[google_docs_tool],
    instructions=[
        "Verilen konu için temel kavramları, ileri düzey konuları ve güncel gelişmeleri kapsayan kapsamlı bir bilgi tabanı oluştur.",
        "Önce konuyu temel prensiplerden açıkla. Anahtar terminolojiyi, temel prensipleri ve pratik uygulamaları içeren, başlangıç seviyesindeki herkesin okuyup maksimum değer alabileceği detaylı bir rapor hazırla.",
        "Okunması ve anlaşılması kolay bir formatta olduğundan emin ol. GOOGLE DOKÜMANI OLUŞTURMAYI UNUTMA.",
        "Yeni bir Google Dokümanı aç ve ajanın yanıtını düzenli bir şekilde, harika formatlama ve yapıyla yaz. **Yanıtınıza Google Doküman bağlantısını ekleyin.**",
    ],
    show_tool_calls=True,
    markdown=True,
)

# Akademik Danışman ajanını oluştur (eski adıyla RoadmapArchitect)
academic_advisor_agent = Agent(
    name="Akademik Danışman",
    role="Öğrenme Yolu Tasarımcısı",
    model=OpenAIChat(id="gpt-4o-mini", api_key=st.session_state['openai_api_key']),
    tools=[google_docs_tool],
    instructions=[
        "Verilen konu için bilgi tabanını kullanarak detaylı bir öğrenme yol haritası oluştur.",
        "Konuyu mantıksal alt konulara ayır ve ilerleme sırasına göre düzenle, bu konuda uzman olmak için tüm alt konuları içeren detaylı bir yol haritası raporu hazırla.",
        "Her bölüm için tahmini zaman taahhütlerini dahil et.",
        "Yol haritasını net, yapılandırılmış bir formatta sun. GOOGLE DOKÜMANI OLUŞTURMAYI UNUTMA.",
        "Yeni bir Google Dokümanı aç ve ajanın yanıtını düzenli bir şekilde, harika formatlama ve yapıyla yaz. **Yanıtınıza Google Doküman bağlantısını ekleyin.**",
    ],
    show_tool_calls=True,
    markdown=True
)

# Araştırma Kütüphanecisi ajanını oluştur (eski adıyla ResourceCurator)
research_librarian_agent = Agent(
    name="Araştırma Kütüphanecisi",
    role="Öğrenme Kaynağı Uzmanı",
    model=OpenAIChat(id="gpt-4o-mini", api_key=st.session_state['openai_api_key']),
    tools=[google_docs_tool, SerpApiTools(api_key=st.session_state['serpapi_api_key']) ],
    instructions=[
        "Verilen konu için yüksek kaliteli öğrenme kaynaklarının bir listesini oluştur.",
        "Güncel ve ilgili öğrenme materyallerini bulmak için SerpApi arama aracını kullan.",
        "SerpApi arama aracını kullanarak teknik blogları, GitHub depolarını, resmi dokümantasyonu, video eğitimlerini ve kursları dahil et.",
        "Kaynakları açıklamalar ve kalite değerlendirmeleriyle birlikte küratörlü bir listede sun. GOOGLE DOKÜMANI OLUŞTURMAYI UNUTMA.",
        "Yeni bir Google Dokümanı aç ve ajanın yanıtını düzenli bir şekilde, harika formatlama ve yapıyla yaz. **Yanıtınıza Google Doküman bağlantısını ekleyin.**",
    ],
    show_tool_calls=True,
    markdown=True,
)

# Öğretim Asistanı ajanını oluştur (eski adıyla PracticeDesigner)
teaching_assistant_agent = Agent(
    name="Öğretim Asistanı",
    role="Alıştırma Oluşturucu",
    model=OpenAIChat(id="gpt-4o-mini", api_key=st.session_state['openai_api_key']),
    tools=[google_docs_tool, SerpApiTools(api_key=st.session_state['serpapi_api_key'])],
    instructions=[
        "Verilen konu için kapsamlı uygulama materyalleri oluştur.",
        "Örnek problemleri ve gerçek dünya uygulamalarını bulmak için SerpApi arama aracını kullan.",
        "İlerleyici alıştırmalar, sınavlar, uygulamalı projeler ve gerçek dünya uygulama senaryolarını dahil et.",
        "Materyallerin yol haritası ilerlemesiyle uyumlu olduğundan emin ol.",
        "Tüm uygulama materyalleri için detaylı çözümler ve açıklamalar sağla. GOOGLE DOKÜMANI OLUŞTURMAYI UNUTMA.",
        "Yeni bir Google Dokümanı aç ve ajanın yanıtını düzenli bir şekilde, harika formatlama ve yapıyla yaz. **Yanıtınıza Google Doküman bağlantısını ekleyin.**",
    ],
    show_tool_calls=True,
    markdown=True,
)

# Streamlit ana arayüzü
st.title("👨‍🏫 AI Öğretim Ajan Ekibi")
st.markdown("Detaylı bir öğrenme yolu ve kaynaklar oluşturmak için bir konu girin")

# Google Dokümanlar hakkında bilgi mesajı
st.info("📝 Ajanlar her bölüm için detaylı Google Dokümanları oluşturacak (Profesör, Akademik Danışman, Araştırma Kütüphanecisi ve Öğretim Asistanı). Bu dokümanların bağlantıları işlem sonrasında aşağıda gösterilecektir.")

# Konu girişi için sorgu çubuğu
st.session_state['topic'] = st.text_input("Öğrenmek istediğiniz konuyu girin:", placeholder="örn. Makine Öğrenimi, LoRA, vb.")

# Başlat düğmesi
if st.button("Başlat"):
    if not st.session_state['topic']:
        st.error("Lütfen bir konu girin.")
    else:
        # Yanıtlar oluşturulurken yükleme animasyonlarını göster
        with st.spinner("Bilgi Tabanı Oluşturuluyor..."):
            professor_response: RunResponse = professor_agent.run(
                f"konu: {st.session_state['topic']}, Yanıtınıza Google Doküman bağlantısını eklemeyi unutmayın.",
                stream=False
            )
            
        with st.spinner("Öğrenme Yol Haritası Oluşturuluyor..."):
            academic_advisor_response: RunResponse = academic_advisor_agent.run(
                f"konu: {st.session_state['topic']}, Yanıtınıza Google Doküman bağlantısını eklemeyi unutmayın.",
                stream=False
            )
            
        with st.spinner("Öğrenme Kaynakları Küratörlüğü Yapılıyor..."):
            research_librarian_response: RunResponse = research_librarian_agent.run(
                f"konu: {st.session_state['topic']}, Yanıtınıza Google Doküman bağlantısını eklemeyi unutmayın.",
                stream=False
            )
            
        with st.spinner("Uygulama Materyalleri Oluşturuluyor..."):
            teaching_assistant_response: RunResponse = teaching_assistant_agent.run(
                f"konu: {st.session_state['topic']}, Yanıtınıza Google Doküman bağlantısını eklemeyi unutmayın.",
                stream=False
            )

        # Yanıtlardan Google Doküman bağlantılarını çıkar
        def extract_google_doc_link(response_content):
            # Google Doküman bağlantısının yanıt içeriğinde gömülü olduğunu varsayıyoruz
            # Gerçek yanıt formatına göre bu mantığı ayarlamanız gerekebilir
            if "https://docs.google.com" in response_content:
                return response_content.split("https://docs.google.com")[1].split()[0]
            return None

        professor_doc_link = extract_google_doc_link(professor_response.content)
        academic_advisor_doc_link = extract_google_doc_link(academic_advisor_response.content)
        research_librarian_doc_link = extract_google_doc_link(research_librarian_response.content)
        teaching_assistant_doc_link = extract_google_doc_link(teaching_assistant_response.content)

        # Google Doküman bağlantılarını Streamlit arayüzünün üst kısmında göster
        st.markdown("### Google Doküman Bağlantıları:")
        if professor_doc_link:
            st.markdown(f"- **Profesör Dokümanı:** [Dokümanı Görüntüle](https://docs.google.com{professor_doc_link})")
        if academic_advisor_doc_link:
            st.markdown(f"- **Akademik Danışman Dokümanı:** [Dokümanı Görüntüle](https://docs.google.com{academic_advisor_doc_link})")
        if research_librarian_doc_link:
            st.markdown(f"- **Araştırma Kütüphanecisi Dokümanı:** [Dokümanı Görüntüle](https://docs.google.com{research_librarian_doc_link})")
        if teaching_assistant_doc_link:
            st.markdown(f"- **Öğretim Asistanı Dokümanı:** [Dokümanı Görüntüle](https://docs.google.com{teaching_assistant_doc_link})")

        # Yanıtları pprint_run_response kullanarak Streamlit arayüzünde göster
        st.markdown("### Profesör Yanıtı:")
        st.markdown(professor_response.content)
        pprint_run_response(professor_response, markdown=True)
        st.divider()
        
        st.markdown("### Akademik Danışman Yanıtı:")
        st.markdown(academic_advisor_response.content)
        pprint_run_response(academic_advisor_response, markdown=True)
        st.divider()

        st.markdown("### Araştırma Kütüphanecisi Yanıtı:")
        st.markdown(research_librarian_response.content)
        pprint_run_response(research_librarian_response, markdown=True)
        st.divider()

        st.markdown("### Öğretim Asistanı Yanıtı:")
        st.markdown(teaching_assistant_response.content)
        pprint_run_response(teaching_assistant_response, markdown=True)
        st.divider()

# Ajanlar hakkında bilgi
st.markdown("---")
st.markdown("### Ajanlar Hakkında:")
st.markdown("""
- **Profesör**: Konuyu araştırır ve detaylı bir bilgi tabanı oluşturur.
- **Akademik Danışman**: Konu için yapılandırılmış bir öğrenme yol haritası tasarlar.
- **Araştırma Kütüphanecisi**: Yüksek kaliteli öğrenme kaynaklarını küratörlük eder.
- **Öğretim Asistanı**: Uygulama materyalleri, alıştırmalar ve projeler oluşturur.
""")
