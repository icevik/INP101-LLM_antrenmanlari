import asyncio
import os
import streamlit as st
from textwrap import dedent

from mcp_agent.app import MCPApp
from mcp_agent.agents.agent import Agent
from mcp_agent.workflows.llm.augmented_llm_openai import OpenAIAugmentedLLM
from mcp_agent.workflows.llm.augmented_llm import RequestParams

# Sayfa yapılandırması
st.set_page_config(page_title="Tarayıcı MCP Ajanı", page_icon="🌐", layout="wide")

# Başlık ve açıklama
st.markdown("<h1 class='main-header'>🌐 Tarayıcı MCP Ajanı</h1>", unsafe_allow_html=True)
st.markdown("Web sitelerinde gezinme ve etkileşimde bulunabilen güçlü bir web tarayıcı ajanı ile etkileşime geçin")

# Örnek komutlarla kenar çubuğu ayarları
with st.sidebar:
    st.markdown("### Örnek Komutlar")
    
    st.markdown("**Gezinme**")
    st.markdown("- wikipedia.org/wiki/computer_vision adresine git")
    
    st.markdown("**Etkileşimler**")
    st.markdown("- Nesne algılama bağlantısına tıkla ve ekran görüntüsü al")
    st.markdown("- Daha fazla içerik görmek için aşağı kaydır")
    
    st.markdown("**Çok Adımlı Görevler**")
    st.markdown("- wikipedia.org/wiki/computer_vision adresine git, aşağı kaydır ve detayları raporla")
    st.markdown("- Aşağı kaydır ve wikipedia sayfasını özetle")
    
    st.markdown("---")
    st.caption("Not: Ajan, gerçek bir tarayıcıyı kontrol etmek için Puppeteer kullanır.")

# Sorgu girişi
query = st.text_area("Komutunuz", 
                   placeholder="Ajanı web sitelerinde gezinmek ve etkileşimde bulunmak için yönlendirin")

# Uygulama ve ajanı başlat
if 'initialized' not in st.session_state:
    st.session_state.initialized = False
    st.session_state.mcp_app = MCPApp(name="streamlit_mcp_agent")
    st.session_state.mcp_context = None
    st.session_state.mcp_agent_app = None
    st.session_state.browser_agent = None
    st.session_state.llm = None
    st.session_state.loop = asyncio.new_event_loop()
    asyncio.set_event_loop(st.session_state.loop)

# Sadece bir kez çalışan kurulum fonksiyonu
async def setup_agent():
    if not st.session_state.initialized:
        try:
            # Bağlam yöneticisini oluştur ve oturum durumunda sakla
            st.session_state.mcp_context = st.session_state.mcp_app.run()
            st.session_state.mcp_agent_app = await st.session_state.mcp_context.__aenter__()
            
            # Ajanı oluştur ve başlat
            st.session_state.browser_agent = Agent(
                name="browser",
                instruction="""Puppeteer kullanarak web siteleriyle etkileşimde bulunabilen yardımcı bir web tarayıcı asistanısınız.
                    - Web sitelerinde gezinin ve tarayıcı eylemlerini gerçekleştirin (tıklama, kaydırma, yazma)
                    - Web sayfalarından bilgi çıkarın 
                    - Yararlı olduğunda sayfa öğelerinin ekran görüntülerini alın
                    - Web içeriğini markdown kullanarak özlü bir şekilde özetleyin
                    - Görevleri tamamlamak için çok adımlı tarama dizilerini takip edin
                    
                    Gezinirken, aksi belirtilmedikçe "www.lastmileai.dev" ile başlayın.""",
                server_names=["puppeteer"],
            )
            
            # Ajanı başlat ve LLM'yi ekle
            await st.session_state.browser_agent.initialize()
            st.session_state.llm = await st.session_state.browser_agent.attach_llm(OpenAIAugmentedLLM)
            
            # Araçları bir kez listele
            logger = st.session_state.mcp_agent_app.logger
            tools = await st.session_state.browser_agent.list_tools()
            logger.info("Kullanılabilir araçlar:", data=tools)
            
            # Başlatıldı olarak işaretle
            st.session_state.initialized = True
        except Exception as e:
            return f"Başlatma sırasında hata: {str(e)}"
    return None

# Ajanı çalıştırmak için ana fonksiyon
async def run_mcp_agent(message):
    if not os.getenv("OPENAI_API_KEY"):
        return "Hata: OpenAI API anahtarı sağlanmadı"
    
    try:
        # Ajanın başlatıldığından emin ol
        error = await setup_agent()
        if error:
            return error
        
        # Ajanları yeniden oluşturmadan yanıt oluştur
        # Geçirilen bağlamı azaltmak için use_history'yi False olarak değiştir
        result = await st.session_state.llm.generate_str(
            message=message, 
            request_params=RequestParams(use_history=True)
            )
        return result
    except Exception as e:
        return f"Hata: {str(e)}"

# Çalıştır düğmesi
if st.button("🚀 Komutu Çalıştır", type="primary", use_container_width=True):
    with st.spinner("İsteğiniz işleniyor..."):
        result = st.session_state.loop.run_until_complete(run_mcp_agent(query))
    
    # Sonuçları göster
    st.markdown("### Yanıt")
    st.markdown(result)

# İlk kez kullananlar için yardım metni göster
if 'result' not in locals():
    st.markdown(
        """<div style='padding: 20px; background-color: #f0f2f6; border-radius: 10px;'>
        <h4>Bu uygulamayı nasıl kullanılır:</h4>
        <ol>
            <li>mcp_agent.secrets.yaml dosyanıza OpenAI API anahtarınızı girin</li>
            <li>Ajanın web sitelerinde gezinmesi ve etkileşimde bulunması için bir komut yazın</li>
            <li>Sonuçları görmek için 'Komutu Çalıştır' düğmesine tıklayın</li>
        </ol>
        <p><strong>Yetenekler:</strong></p>
        <ul>
            <li>Puppeteer kullanarak web sitelerinde gezinme</li>
            <li>Öğelere tıklama, kaydırma ve metin yazma</li>
            <li>Belirli öğelerin ekran görüntülerini alma</li>
            <li>Web sayfalarından bilgi çıkarma</li>
            <li>Çok adımlı tarama görevlerini gerçekleştirme</li>
        </ul>
        </div>""", 
        unsafe_allow_html=True
    )

# Alt bilgi
st.markdown("---")
st.write("Streamlit, Puppeteer ve MCP-Agent Framework ile inşa edilmiştir ❤️")
