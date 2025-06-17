from firecrawl import FirecrawlApp
import streamlit as st
import os
import json
from agno.agent import Agent
from agno.models.openai import OpenAIChat

st.set_page_config(
    page_title="Girişim Bilgi Çıkarma",
    page_icon="🔍",
    layout="wide"
)

st.title("Firecrawl FIRE-1 Ajanı ile Yapay Zeka Girişim Analizi")

# Sidebar for API key
with st.sidebar:
    st.header("API Yapılandırması")
    firecrawl_api_key = st.text_input("Firecrawl API Anahtarı", type="password")
    openai_api_key = st.text_input("OpenAI API Anahtarı", type="password")
    st.caption("API anahtarlarınız güvenli bir şekilde saklanır ve paylaşılmaz.")
    
    st.markdown("---")
    st.markdown("### Hakkında")
    st.markdown("Bu araç, Firecrawl'un FIRE-1 ajanını kullanarak web sitelerinden şirket bilgilerini çıkarır ve yapay zeka destekli iş analizi sağlar.")
    
    st.markdown("### Nasıl Çalışır")
    st.markdown("1. 🔍 **FIRE - 1 Ajanı** web sitelerinden yapılandırılmış veri çıkarır")
    st.markdown("2. 🧠 **Agno Ajanı** verileri iş analizi için inceler")
    st.markdown("3. 📊 **Sonuçlar** düzenli bir formatta sunulur")
    

# Main content
# Add information about Firecrawl's capabilities
st.markdown("## 🔥 Firecrawl FIRE 1 Ajanı Yetenekleri")

col1, col2 = st.columns(2)

with col1:
    st.info("**Gelişmiş Web Çıkarma**\n\nFirecrawl'un FIRE 1 ajanı, çıkarma uç noktası ile birleştirildiğinde, karmaşık düzenlerden ve dinamik içerikten bile yapılandırılmış veri çıkarmak için web sitelerini akıllıca gezinebilir.")
    
    st.success("**Etkileşimli Gezinme**\n\nAjan, gizli bilgilere erişmek için düğmeler, bağlantılar, giriş alanları ve diğer dinamik öğelerle etkileşime girebilir.")

with col2:
    st.warning("**Çok Sayfalı İşleme**\n\nFIRE, sayfalama ve çok adımlı süreçleri yönetebilir, böylece tüm web siteleri genelinde kapsamlı veri toplayabilir.")
    
    st.error("**Akıllı Veri Yapılandırma**\n\nAjan, çıkarılan bilgileri belirttiğiniz şemaya göre otomatik olarak yapılandırır, böylece hemen kullanılabilir hale getirir.")

st.markdown("---")

st.markdown("### 🌐 Web Sitesi URL'lerini Girin")
st.markdown("Bilgi çıkarmak için bir veya daha fazla şirket web sitesi URL'si girin (her satıra bir tane).")

website_urls = st.text_area("Web Sitesi URL'leri (her satıra bir tane)", placeholder="https://example.com\nhttps://another-company.com")

# Define a JSON schema directly without Pydantic
extraction_schema = {
    "type": "object",
    "properties": {
        "company_name": {
            "type": "string",
            "description": "Şirketin veya girişimin resmi adı"
        },
        "company_description": {
            "type": "string",
            "description": "Şirketin ne yaptığına ve değer önerisine dair bir açıklama"
        },
        "company_mission": {
            "type": "string",
            "description": "Şirketin misyon bildirimi veya amacı"
        },
        "product_features": {
            "type": "array",
            "items": {
                "type": "string"
            },
            "description": "Şirketin ürünlerinin/hizmetlerinin temel özellikleri veya yetenekleri"
        },
        "contact_phone": {
            "type": "string",
            "description": "Şirketin iletişim telefon numarası (varsa)"
        }
    },
    "required": ["company_name", "company_description", "product_features"]
}



# Custom CSS for better UI
st.markdown("""
<style>
.stButton button {
    background-color: #FF4B4B;
    color: white;
    font-weight: bold;
    border-radius: 10px;
    padding: 0.5rem 1rem;
    border: none;
    box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
    transition: all 0.3s ease;
}
.stButton button:hover {
    background-color: #FF2B2B;
    box-shadow: 0 6px 8px rgba(0, 0, 0, 0.15);
    transform: translateY(-2px);
}
.css-1r6slb0 {
    border-radius: 10px;
    box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
}
</style>
""", unsafe_allow_html=True)

# Start extraction when button is clicked
if st.button("🚀 Analizi Başlat", type="primary"):
    if not website_urls.strip():
        st.error("Lütfen en az bir web sitesi URL'si girin")
    else:
        try:
            with st.spinner("Web sitesinden bilgi çıkarılıyor..."):
                # Initialize the FirecrawlApp with the API key
                app = FirecrawlApp(api_key=firecrawl_api_key)
                
                # Parse the input URLs more robustly
                # Split by newline, strip whitespace from each line, and filter out empty lines
                urls = [url.strip() for url in website_urls.split('\n') if url.strip()]
                
                # Debug: Show the parsed URLs
                st.info(f"Bu URL'ler işlenmeye çalışılıyor: {urls}")
                
                if not urls:
                    st.error("Ayrıştırma sonrası geçerli URL bulunamadı. Lütfen girişinizi kontrol edin.")
                elif not openai_api_key:
                    st.warning("Lütfen yapay zeka analizi için kenar çubuğunda bir OpenAI API anahtarı sağlayın.")
                else:
                    # Create tabs for each URL
                    tabs = st.tabs([f"Web Sitesi {i+1}: {url}" for i, url in enumerate(urls)])
                    
                    # Initialize the Agno agent once (outside the loop)
                    if openai_api_key:
                        agno_agent = Agent(
                            model=OpenAIChat(id="gpt-4o", api_key=openai_api_key),
                            instructions="""Sen, şirketlerin özlü, içgörülü özetlerini sağlayan uzman bir iş analistisin.
                            Sana bir şirketin adı, açıklaması, misyonu ve ürün özellikleri dahil olmak üzere yapılandırılmış veriler verilecek.
                            Görevin, bu bilgileri analiz etmek ve şunları vurgulayan kısa, etkileyici bir özet sağlamak:
                            1. Bu şirketi benzersiz veya yenilikçi yapan şey
                            2. Müşteriler için temel değer önerisi
                            3. Potansiyel pazar etkisi veya büyüme fırsatları
                            
                            Yanıtını 150 kelimenin altında tut, spesifik ol ve eyleme geçirilebilir içgörülere odaklan.
                            """,
                            markdown=True
                        )
                    
                    # Process each URL one at a time
                    for i, (url, tab) in enumerate(zip(urls, tabs)):
                        with tab:
                            st.markdown(f"### 🔍 Analiz Ediliyor: {url}")
                            st.markdown("<hr style='border: 2px solid #FF4B4B; border-radius: 5px;'>", unsafe_allow_html=True)
                            
                            with st.spinner(f"FIRE ajanı {url} adresinden bilgi çıkarıyor..."):
                                try:
                                    # Extract data for this single URL
                                    data = app.extract(
                                        [url],  # Pass as a list with a single URL
                                        params={
                                            'prompt': '''
Bu şirket web sitesini kapsamlı bir şekilde analiz edin ve kapsamlı bilgiler çıkarın.

1. Şirket Bilgileri:
   - Resmi şirket adını belirleyin
     Açıklama: Bu, şirketin faaliyet gösterdiği yasal isimdir.
   - Şirketin ne yaptığına dair detaylı ancak özlü bir açıklama çıkarın
   - Şirketin misyon bildirimini veya amacını bulun
     Açıklama: Şirket hangi sorunu çözmeye çalışıyor? Nasıl bir fark yaratmayı hedefliyor?

2. Ürün/Hizmet Bilgileri:
   - 3-5 spesifik ürün özelliği veya hizmet sunumunu belirleyin
     Açıklama: Ürünlerinin veya hizmetlerinin yapabileceği temel şeyler nelerdir? Uzman olmayan birine açıklar gibi anlatın.
   - Pazarlama iddiaları yerine somut yeteneklere odaklanın
     Açıklama: Ürünün nasıl reklamı yapıldığı yerine, basit terimlerle gerçekte ne yaptığını açıklayın.
   - Ürünün/hizmetin gerçekte ne yaptığı konusunda spesifik olun
     Açıklama: Bir müşterinin bu ürünü veya hizmeti günlük hayatında nasıl kullanabileceğine dair örnekler verin.

3. İletişim Bilgileri:
   - Doğrudan iletişim yöntemlerini bulun (telefon numaraları)
     Açıklama: Potansiyel bir müşteri şirketteki biriyle konuşmak için nasıl iletişime geçebilir?
   - Sadece açıkça sağlanan iletişim bilgilerini çıkarın
     Açıklama: Tahmin etme veya varsayımda bulunma yerine resmi iletişim detaylarını arıyoruz.

Önemli yönergeler:
- Açıklamalarınızda kapsamlı ancak özlü olun
- Pazarlama dilini değil, gerçek bilgileri çıkarın
- Bilgi mevcut değilse, varsayımlarda bulunmayın
- Her bilgi parçası için, ne anlama geldiğini ve neden önemli olduğunu açıklayan kısa, basit bir açıklama sağlayın
- Şirketin ne yaptığını, sektör veya teknoloji hakkında önceden bilgisi olmayan birine açıklar gibi, sade bir açıklama ekleyin
''',
                                            'schema': extraction_schema,
                                            'agent': {"model": "FIRE-1"}
                                        }
                                    )
                                    
                                    # Check if extraction was successful
                                    if data and data.get('data'):
                                        # Display extracted data
                                        st.subheader("📊 Çıkarılan Bilgiler")
                                        company_data = data.get('data')
                                        
                                        # Display company name prominently
                                        if 'company_name' in company_data:
                                            st.markdown(f"{company_data['company_name']}")
                                            
                                        
                                        # Display other extracted fields
                                        for key, value in company_data.items():
                                            if key == 'company_name':
                                                continue  # Already displayed above
                                                
                                            display_key = key.replace('_', ' ').capitalize()
                                            
                                            if value:  # Only display if there's a value
                                                if isinstance(value, list):
                                                    st.markdown(f"**{display_key}:**")
                                                    for item in value:
                                                        st.markdown(f"- {item}")
                                                elif isinstance(value, str):
                                                    st.markdown(f"**{display_key}:** {value}")
                                                elif isinstance(value, bool):
                                                    st.markdown(f"**{display_key}:** {str(value)}")
                                                else:
                                                    st.write(f"**{display_key}:**", value)
                                        
                                        # Process with Agno agent
                                        if openai_api_key:
                                            with st.spinner("Yapay zeka analizi oluşturuluyor..."):
                                                # Run the agent with the extracted data
                                                agent_response = agno_agent.run(f"Bu şirket verilerini analiz et ve içgörüler sağla: {json.dumps(company_data)}")
                                                
                                                # Display the agent's analysis in a highlighted box
                                                st.subheader("🧠 Yapay Zeka İş Analizi")
                                                st.markdown(agent_response.content)
                                        
                                        # Show raw data in expander
                                        with st.expander("🔍 Ham API Yanıtını Görüntüle"):
                                            st.json(data)
                                            
                                        # Add processing details
                                        with st.expander("ℹ️ İşleme Detayları"):
                                            st.markdown("**FIRE Ajanı Eylemleri:**")
                                            st.markdown("- 🔍 Web sitesi içeriğini ve yapısını taradı")
                                            st.markdown("- 🖱️ Gerekli sayfa öğeleriyle etkileşime geçti")
                                            st.markdown("- 📊 Verileri şemaya göre çıkardı ve yapılandırdı")
                                            st.markdown("- 🧠 İlgili bilgileri belirlemek için yapay zeka mantığını uyguladı")
                                            
                                            if 'status' in data:
                                                st.markdown(f"**Durum:** {data['status']}")
                                            if 'expiresAt' in data:
                                                st.markdown(f"**Veri Son Kullanma Tarihi:** {data['expiresAt']}")
                                    else:
                                        st.error(f"{url} adresinden veri çıkarılamadı. Web sitesi erişilemez olabilir veya içerik yapısı beklenen formata uymayabilir.")
                                        
                                except Exception as e:
                                    st.error(f"{url} işlenirken hata oluştu: {str(e)}")
        except Exception as e:
            st.error(f"Çıkarma sırasında hata oluştu: {str(e)}")

