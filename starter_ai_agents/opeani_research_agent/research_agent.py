import os
import uuid
import asyncio
import streamlit as st
from datetime import datetime
from dotenv import load_dotenv

from agents import (
    Agent, 
    Runner, 
    WebSearchTool, 
    function_tool, 
    handoff, 
    trace,
)

from pydantic import BaseModel

# Çevre değişkenlerini yükle
load_dotenv()

# Sayfa yapılandırmasını ayarla
st.set_page_config(
    page_title="OpenAI Araştırma Ajanı",
    page_icon="📰",
    layout="wide",
    initial_sidebar_state="expanded"
)

# API anahtarının ayarlandığından emin ol
if not os.environ.get("OPENAI_API_KEY"):
    st.error("Lütfen OPENAI_API_KEY çevre değişkenini ayarlayın")
    st.stop()

# Uygulama başlığı ve açıklaması
st.title("📰 OpenAI Araştırma Ajanı")
st.subheader("OpenAI Agents SDK ile Güçlendirilmiş")
st.markdown("""
Bu uygulama, OpenAI'nin Agents SDK'sının gücünü, haber konularını araştıran ve kapsamlı araştırma raporları oluşturan 
çoklu ajan sistemi oluşturarak gösterir.
""")

# Veri modellerini tanımla
class ResearchPlan(BaseModel):
    topic: str
    search_queries: list[str]
    focus_areas: list[str]

class ResearchReport(BaseModel):
    title: str
    outline: list[str]
    report: str
    sources: list[str]
    word_count: int

# Araştırma sırasında bulunan gerçekleri kaydetmek için özel araç
@function_tool
def save_important_fact(fact: str, source: str = None) -> str:
    """Araştırma sırasında keşfedilen önemli bir gerçeği kaydet.
    
    Args:
        fact: Kaydedilecek önemli gerçek
        source: Gerçeğin isteğe bağlı kaynağı
    
    Returns:
        Onay mesajı
    """
    if "collected_facts" not in st.session_state:
        st.session_state.collected_facts = []
    
    st.session_state.collected_facts.append({
        "fact": fact,
        "source": source or "Belirtilmedi",
        "timestamp": datetime.now().strftime("%H:%M:%S")
    })
    
    return f"Gerçek kaydedildi: {fact}"

# Ajanları tanımla
research_agent = Agent(
    name="Araştırma Ajanı",
    instructions="Sen bir araştırma asistanısın. Verilen bir arama terimi için web'de arama yap ve"
    "sonuçların kısa bir özetini oluştur. Özet 2-3 paragraf ve 300 kelimeden az olmalı."
    "Ana noktaları yakala. Kısa yaz, tam cümlelere veya iyi bir dilbilgisine gerek yok. Bu,"
    "bir rapor sentezleyen biri tarafından tüketilecek, bu yüzden özü yakalamak ve gereksiz"
    "şeyleri görmezden gelmek çok önemli. Özetin kendisi dışında herhangi bir ek yorum"
    "yapma.",
    model="gpt-4o-mini",
    tools=[
        WebSearchTool(),
        save_important_fact
    ],
)

editor_agent = Agent(
    name="Editör Ajanı",
    handoff_description="Kapsamlı araştırma raporları yazan kıdemli bir araştırmacı",
    instructions="Sen bir araştırma sorgusu için tutarlı bir rapor yazmakla görevli kıdemli bir araştırmacısın. "
    "Sana orijinal sorgu ve bir araştırma asistanı tarafından yapılan bazı başlangıç araştırmaları "
    "sağlanacak.\n"
    "Önce raporun yapısını ve akışını açıklayan bir taslak oluşturmalısın. Ardından, raporu "
    "oluştur ve bunu son çıktın olarak döndür.\n"
    "Son çıktı markdown formatında olmalı ve uzun ve detaylı olmalı. En az 1000 kelime, "
    "5-10 sayfa içerik hedefle.",
    model="gpt-4o-mini",
    output_type=ResearchReport,
)

triage_agent = Agent(
    name="Triaj Ajanı",
    instructions="""Sen bu araştırma operasyonunun koordinatörüsün. Görevin:
    1. Kullanıcının araştırma konusunu anlamak
    2. Aşağıdaki öğeleri içeren bir araştırma planı oluşturmak:
       - topic: Araştırma konusunun net bir ifadesi
       - search_queries: Bilgi toplamaya yardımcı olacak 3-5 özel arama sorgusu listesi
       - focus_areas: Araştırılacak konunun 3-5 temel yönü listesi
    3. Bilgi toplamak için Araştırma Ajanına devretmek
    4. Araştırma tamamlandıktan sonra, kapsamlı bir rapor yazacak olan Editör Ajanına devretmek
    
    Planını topic, search_queries ve focus_areas ile beklenen yapılandırılmış formatta döndürdüğünden emin ol.
    """,
    handoffs=[
        handoff(research_agent),
        handoff(editor_agent)
    ],
    model="gpt-4o-mini",
    output_type=ResearchPlan,
)

# Giriş ve kontroller için kenar çubuğu oluştur
with st.sidebar:
    st.header("Araştırma Konusu")
    user_topic = st.text_input(
        "Araştırılacak bir konu girin:",
    )
    
    start_button = st.button("Araştırmayı Başlat", type="primary", disabled=not user_topic)
    
    st.divider()
    st.subheader("Örnek Konular")
    example_topics = [
        "ABD'de ilk kez gemi yolculuğu yapacaklar için en iyi gemi şirketleri nelerdir?",
        "Fransız presinden yükseltme yapan biri için en iyi uygun fiyatlı espresso makineleri nelerdir?",
        "Hindistan'da ilk kez yalnız seyahat eden biri için en iyi keşfedilmemiş destinasyonlar nelerdir?"
    ]
    
    for topic in example_topics:
        if st.button(topic):
            user_topic = topic
            start_button = True

# İki sekme ile ana içerik alanı
tab1, tab2 = st.tabs(["Araştırma Süreci", "Rapor"])

# Sonuçları saklamak için oturum durumunu başlat
if "conversation_id" not in st.session_state:
    st.session_state.conversation_id = str(uuid.uuid4().hex[:16])
if "collected_facts" not in st.session_state:
    st.session_state.collected_facts = []
if "research_done" not in st.session_state:
    st.session_state.research_done = False
if "report_result" not in st.session_state:
    st.session_state.report_result = None

# Ana araştırma fonksiyonu
async def run_research(topic):
    # Yeni araştırma için durumu sıfırla
    st.session_state.collected_facts = []
    st.session_state.research_done = False
    st.session_state.report_result = None
    
    with tab1:
        message_container = st.container()
        
    # Hata işleme konteynerı oluştur
    error_container = st.empty()
        
    # Tüm iş akışı için bir iz oluştur
    with trace("Haber Araştırması", group_id=st.session_state.conversation_id):
        # Triaj ajanı ile başla
        with message_container:
            st.write("🔍 **Triaj Ajanı**: Araştırma yaklaşımı planlanıyor...")
        
        triage_result = await Runner.run(
            triage_agent,
            f"Bu konuyu kapsamlı bir şekilde araştır: {topic}. Bu araştırma kapsamlı bir araştırma raporu oluşturmak için kullanılacak."
        )
        
        # Sonucun bir ResearchPlan nesnesi mi yoksa bir string mi olduğunu kontrol et
        if hasattr(triage_result.final_output, 'topic'):
            research_plan = triage_result.final_output
            plan_display = {
                "topic": research_plan.topic,
                "search_queries": research_plan.search_queries,
                "focus_areas": research_plan.focus_areas
            }
        else:
            # Beklenen çıktı türünü alamazsak yedek
            research_plan = {
                "topic": topic,
                "search_queries": [topic + " hakkında araştırma"],
                "focus_areas": [topic + " hakkında genel bilgi"]
            }
            plan_display = research_plan
        
        with message_container:
            st.write("📋 **Araştırma Planı**:")
            st.json(plan_display)
        
        # Gerçekler toplandıkça göster
        fact_placeholder = message_container.empty()
        
        # Yeni gerçekler için periyodik olarak kontrol et
        previous_fact_count = 0
        for i in range(15):  # Daha kapsamlı araştırma için daha fazla kez kontrol et
            current_facts = len(st.session_state.collected_facts)
            if current_facts > previous_fact_count:
                with fact_placeholder.container():
                    st.write("📚 **Toplanan Gerçekler**:")
                    for fact in st.session_state.collected_facts:
                        st.info(f"**Gerçek**: {fact['fact']}\n\n**Kaynak**: {fact['source']}")
                previous_fact_count = current_facts
            await asyncio.sleep(1)
        
        # Editör Ajanı aşaması
        with message_container:
            st.write("📝 **Editör Ajanı**: Kapsamlı araştırma raporu oluşturuluyor...")
        
        try:
            report_result = await Runner.run(
                editor_agent,
                triage_result.to_input_list()
            )
            
            st.session_state.report_result = report_result.final_output
            
            with message_container:
                st.write("✅ **Araştırma Tamamlandı! Rapor Oluşturuldu.**")
                
                # Raporun bir parçasını önizle
                if hasattr(report_result.final_output, 'report'):
                    report_preview = report_result.final_output.report[:300] + "..."
                else:
                    report_preview = str(report_result.final_output)[:300] + "..."
                    
                st.write("📄 **Rapor Önizlemesi**:")
                st.markdown(report_preview)
                st.write("*Tam belge için Rapor sekmesine bakın.*")
                
        except Exception as e:
            st.error(f"Rapor oluşturulurken hata: {str(e)}")
            # Ham ajan yanıtını göstermek için yedek
            if hasattr(triage_result, 'new_items'):
                messages = [item for item in triage_result.new_items if hasattr(item, 'content')]
                if messages:
                    raw_content = "\n\n".join([str(m.content) for m in messages if m.content])
                    st.session_state.report_result = raw_content
                    
                    with message_container:
                        st.write("⚠️ **Araştırma tamamlandı ancak yapılandırılmış rapor oluşturulurken bir sorun oluştu.**")
                        st.write("Ham araştırma sonuçları Rapor sekmesinde mevcut.")
    
    st.session_state.research_done = True

# Düğmeye tıklandığında araştırmayı çalıştır
if start_button:
    with st.spinner(f"Araştırılıyor: {user_topic}"):
        try:
            asyncio.run(run_research(user_topic))
        except Exception as e:
            st.error(f"Araştırma sırasında bir hata oluştu: {str(e)}")
            # Kullanıcı bir şeyler alsın diye temel bir rapor sonucu ayarla
            st.session_state.report_result = f"# {user_topic} Üzerine Araştırma\n\nMaalesef araştırma süreci sırasında bir hata oluştu. Lütfen daha sonra veya farklı bir konu ile tekrar deneyin.\n\nHata detayları: {str(e)}"
            st.session_state.research_done = True

# Rapor sekmesinde sonuçları göster
with tab2:
    if st.session_state.research_done and st.session_state.report_result:
        report = st.session_state.report_result
        
        # Farklı olası rapor sonuç türlerini işle
        if hasattr(report, 'title'):
            # Düzgün yapılandırılmış bir ResearchReport nesnesi var
            title = report.title
            
            # Varsa taslağı göster
            if hasattr(report, 'outline') and report.outline:
                with st.expander("Rapor Taslağı", expanded=True):
                    for i, section in enumerate(report.outline):
                        st.markdown(f"{i+1}. {section}")
            
            # Varsa kelime sayısını göster
            if hasattr(report, 'word_count'):
                st.info(f"Kelime Sayısı: {report.word_count}")
            
            # Tam raporu markdown olarak göster
            if hasattr(report, 'report'):
                report_content = report.report
                st.markdown(report_content)
            else:
                report_content = str(report)
                st.markdown(report_content)
            
            # Varsa kaynakları göster
            if hasattr(report, 'sources') and report.sources:
                with st.expander("Kaynaklar"):
                    for i, source in enumerate(report.sources):
                        st.markdown(f"{i+1}. {source}")
            
            # Rapor için indirme düğmesi ekle
            st.download_button(
                label="Raporu İndir",
                data=report_content,
                file_name=f"{title.replace(' ', '_')}.md",
                mime="text/markdown"
            )
        else:
            # String veya başka bir yanıt türünü işle
            report_content = str(report)
            title = user_topic.title()
            
            st.title(f"{title}")
            st.markdown(report_content)
            
            # Rapor için indirme düğmesi ekle
            st.download_button(
                label="Raporu İndir",
                data=report_content,
                file_name=f"{title.replace(' ', '_')}.md",
                mime="text/markdown"
            )