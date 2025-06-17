import asyncio
import os
import streamlit as st
from textwrap import dedent
from agno.agent import Agent
from agno.tools.mcp import MCPTools
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

# Sayfa yapılandırması
st.set_page_config(page_title="🐙 GitHub MCP Ajanı", page_icon="🐙", layout="wide")

# Başlık ve açıklama
st.markdown("<h1 class='main-header'>🐙 GitHub MCP Ajanı</h1>", unsafe_allow_html=True)
st.markdown("Model Context Protocol kullanarak doğal dil ile GitHub depolarını keşfedin")

# API anahtarı için kenar çubuğu ayarları
with st.sidebar:
    st.header("🔑 Kimlik Doğrulama")
    github_token = st.text_input("GitHub Token", type="password", 
                                help="github.com/settings/tokens adresinden repo kapsamında bir token oluşturun")
    
    if github_token:
        os.environ["GITHUB_TOKEN"] = github_token
    
    st.markdown("---")
    st.markdown("### Örnek Sorgular")
    
    st.markdown("**Sorunlar**")
    st.markdown("- Etiketlere göre sorunları göster")
    st.markdown("- Hangi sorunlar aktif olarak tartışılıyor?")
    
    st.markdown("**Pull Requestler**")
    st.markdown("- Hangi PR'ların incelemeye ihtiyacı var?")
    st.markdown("- Son birleştirilen PR'ları göster")
    
    st.markdown("**Depo**")
    st.markdown("- Depo sağlık metriklerini göster")
    st.markdown("- Depo aktivite kalıplarını göster")
    
    st.markdown("---")
    st.caption("Not: Ana girişte seçilmediyse, sorgunuzda her zaman depoyu belirtin.")

# Sorgu girişi
col1, col2 = st.columns([3, 1])
with col1:
    repo = st.text_input("Depo", value="Shubhamsaboo/awesome-llm-apps", help="Format: sahip/depo")
with col2:
    query_type = st.selectbox("Sorgu Tipi", [
        "Sorunlar", "Pull Requestler", "Depo Aktivitesi", "Özel"
    ])

# Sorgu tipine göre önceden tanımlanmış sorgular oluştur
if query_type == "Sorunlar":
    query_template = f"{repo} deposundaki hata etiketli sorunları bul"
elif query_type == "Pull Requestler":
    query_template = f"{repo} deposundaki son birleştirilen PR'ları göster"
elif query_type == "Depo Aktivitesi":
    query_template = f"{repo} deposundaki kod kalitesi trendlerini analiz et"
else:
    query_template = ""

query = st.text_area("Sorgunuz", value=query_template, 
                     placeholder="Bu depo hakkında ne öğrenmek istersiniz?")

# Ajanı çalıştırmak için ana fonksiyon
async def run_github_agent(message):
    if not os.getenv("GITHUB_TOKEN"):
        return "Hata: GitHub token'ı sağlanmadı"
    
    try:
        server_params = StdioServerParameters(
            command="npx",
            args=["-y", "@modelcontextprotocol/server-github"],
        )
        
        # İstemci oturumu oluştur
        async with stdio_client(server_params) as (read, write):
            async with ClientSession(read, write) as session:
                # MCP araç setini başlat
                mcp_tools = MCPTools(session=session)
                await mcp_tools.initialize()
                
                # Ajan oluştur
                agent = Agent(
                    tools=[mcp_tools],
                    instructions=dedent("""\
                        Sen bir GitHub asistanısın. Kullanıcıların depoları ve aktivitelerini keşfetmelerine yardımcı ol.
                        - Depo hakkında düzenli, özlü bilgiler sağla
                        - GitHub API'den gelen gerçeklere ve verilere odaklan
                        - Daha iyi okunabilirlik için markdown formatını kullan
                        - Sayısal verileri uygun olduğunda tablolarda sun
                        - Yardımcı olduğunda ilgili GitHub sayfalarına bağlantılar ekle
                    """),
                    markdown=True,
                    show_tool_calls=True,
                )
                
                # Ajanı çalıştır
                response = await agent.arun(message)
                return response.content
    except Exception as e:
        return f"Hata: {str(e)}"

# Çalıştır düğmesi
if st.button("🚀 Sorguyu Çalıştır", type="primary", use_container_width=True):
    if not github_token:
        st.error("Lütfen kenar çubuğuna GitHub token'ınızı girin")
    elif not query:
        st.error("Lütfen bir sorgu girin")
    else:
        with st.spinner("GitHub deposu analiz ediliyor..."):
            # Sorguda deponun açıkça belirtildiğinden emin ol
            if repo and repo not in query:
                full_query = f"{query} in {repo}"
            else:
                full_query = query
                
            result = asyncio.run(run_github_agent(full_query))
        
        # Sonuçları güzel bir konteynerde göster
        st.markdown("### Sonuçlar")
        st.markdown(result)

# İlk kez kullananlar için yardım metni
if 'result' not in locals():
    st.markdown(
        """<div class='info-box'>
        <h4>Bu uygulamayı nasıl kullanılır:</h4>
        <ol>
            <li>Kenar çubuğuna GitHub token'ınızı girin</li>
            <li>Bir depo belirtin (örn., Shubhamsaboo/awesome-llm-apps)</li>
            <li>Bir sorgu tipi seçin veya kendiniz yazın</li>
            <li>Sonuçları görmek için 'Sorguyu Çalıştır'a tıklayın</li>
        </ol>
        <p><strong>Önemli Notlar:</strong></p>
        <ul>
            <li>Model Context Protocol (MCP) GitHub depolarına gerçek zamanlı erişim sağlar</li>
            <li>Sorgular, sorunlar, PR'lar veya depo bilgileri gibi belirli yönlere odaklandığında en iyi şekilde çalışır</li>
            <li>Daha spesifik sorgular daha iyi sonuçlar verir</li>
            <li>Bu uygulama Node.js'in yüklü olmasını gerektirir (npx komutu için)</li>
        </ul>
        </div>""", 
        unsafe_allow_html=True
    )

# Alt bilgi
st.markdown("---")
st.write("Streamlit, Agno ve Model Context Protocol ile oluşturuldu ❤️")