import streamlit as st
from exa_py import Exa
from agno.agent import Agent
from agno.tools.firecrawl import FirecrawlTools
from agno.models.openai import OpenAIChat
from agno.tools.duckduckgo import DuckDuckGoTools
import pandas as pd
import requests
from firecrawl import FirecrawlApp
from pydantic import BaseModel, Field
from typing import List, Optional
import json

# Streamlit UI
st.set_page_config(page_title="AI Rakip İstihbarat Ajan Ekibi", layout="wide")

# Kenar çubuğu API anahtarları için
st.sidebar.title("API Anahtarları")
openai_api_key = st.sidebar.text_input("OpenAI API Anahtarı", type="password")
firecrawl_api_key = st.sidebar.text_input("Firecrawl API Anahtarı", type="password")

# API anahtarlarından önce arama motoru seçimi ekle
search_engine = st.sidebar.selectbox(
    "Arama Uç Noktası Seçin",
    options=["Perplexity AI - Sonar Pro", "Exa AI"],
    help="Rakip URL'lerini bulmak için hangi AI servisini kullanacağınızı seçin"
)

# Seçime göre ilgili API anahtarı girişini göster
if search_engine == "Perplexity AI - Sonar Pro":
    perplexity_api_key = st.sidebar.text_input("Perplexity API Anahtarı", type="password")
    # API anahtarlarını oturum durumunda sakla
    if openai_api_key and firecrawl_api_key and perplexity_api_key:
        st.session_state.openai_api_key = openai_api_key
        st.session_state.firecrawl_api_key = firecrawl_api_key
        st.session_state.perplexity_api_key = perplexity_api_key
    else:
        st.sidebar.warning("Lütfen devam etmek için tüm gerekli API anahtarlarını girin.")
else:  # Exa AI
    exa_api_key = st.sidebar.text_input("Exa API Anahtarı", type="password")
    # API anahtarlarını oturum durumunda sakla
    if openai_api_key and firecrawl_api_key and exa_api_key:
        st.session_state.openai_api_key = openai_api_key
        st.session_state.firecrawl_api_key = firecrawl_api_key
        st.session_state.exa_api_key = exa_api_key
    else:
        st.sidebar.warning("Lütfen devam etmek için tüm gerekli API anahtarlarını girin.")

# Ana UI
st.title("🧲 AI Rakip İstihbarat Ajan Ekibi")
st.info(
    """
    Bu uygulama, işletmelerin rakiplerini analiz etmelerine yardımcı olur. Rakip web sitelerinden yapılandırılmış veri çıkarır ve AI kullanarak içgörüler üretir.
    - Şirketinizin **URL**'sini veya **açıklamasını** girin.
    - Uygulama rakip URL'lerini alacak, ilgili bilgileri çıkaracak ve detaylı bir analiz raporu oluşturacaktır.
    """
)
st.success("Daha iyi sonuçlar için hem URL hem de şirketinizin 5-6 kelimelik bir açıklamasını girin!")

# URL ve açıklama için giriş alanları
url = st.text_input("Şirket URL'nizi girin:")
description = st.text_area("Şirketinizin açıklamasını girin (URL mevcut değilse):")

# API anahtarlarını ve araçları başlat
if "openai_api_key" in st.session_state and "firecrawl_api_key" in st.session_state:
    if (search_engine == "Perplexity AI - Sonar Pro" and "perplexity_api_key" in st.session_state) or \
       (search_engine == "Exa AI" and "exa_api_key" in st.session_state):
        
        # Sadece seçilirse Exa'yı başlat
        if search_engine == "Exa AI":
            exa = Exa(api_key=st.session_state.exa_api_key)

        firecrawl_tools = FirecrawlTools(
            api_key=st.session_state.firecrawl_api_key,
            scrape=False,
            crawl=True,
            limit=5
        )

        firecrawl_agent = Agent(
            model=OpenAIChat(id="gpt-4o", api_key=st.session_state.openai_api_key),
            tools=[firecrawl_tools, DuckDuckGoTools()],
            show_tool_calls=True,
            markdown=True
        )

        analysis_agent = Agent(
            model=OpenAIChat(id="gpt-4o", api_key=st.session_state.openai_api_key),
            show_tool_calls=True,
            markdown=True
        )

        # Rakip verilerini karşılaştırmak için yeni ajan
        comparison_agent = Agent(
            model=OpenAIChat(id="gpt-4o", api_key=st.session_state.openai_api_key),
            show_tool_calls=True,
            markdown=True
        )

        def get_competitor_urls(url: str = None, description: str = None) -> list[str]:
            if not url and not description:
                raise ValueError("Lütfen bir URL veya açıklama girin.")

            if search_engine == "Perplexity AI - Sonar Pro":
                perplexity_url = "https://api.perplexity.ai/chat/completions"
                
                content = "Bana şu şirkete benzer 3 rakip şirket URL'si bul: "
                if url and description:
                    content += f"URL: {url} ve açıklama: {description}"
                elif url:
                    content += f"URL: {url}"
                else:
                    content += f"açıklama: {description}"
                content += ". SADECE URL'LERİ DÖNDÜR, BAŞKA METİN YOK."

                payload = {
                    "model": "sonar-pro",
                    "messages": [
                        {
                            "role": "system",
                            "content": "Kesin ol ve sadece 3 şirket URL'si döndür."
                        },
                        {
                            "role": "user",
                            "content": content
                        }
                    ],
                    "max_tokens": 1000,
                    "temperature": 0.2,
                }
                
                headers = {
                    "Authorization": f"Bearer {st.session_state.perplexity_api_key}",
                    "Content-Type": "application/json"
                }

                try:
                    response = requests.post(perplexity_url, json=payload, headers=headers)
                    response.raise_for_status()
                    urls = response.json()['choices'][0]['message']['content'].strip().split('\n')
                    return [url.strip() for url in urls if url.strip()]
                except Exception as e:
                    st.error(f"Perplexity'den rakip URL'leri alınırken hata: {str(e)}")
                    return []

            else:  # Exa AI
                try:
                    if url:
                        result = exa.find_similar(
                            url=url,
                            num_results=3,
                            exclude_source_domain=True,
                            category="company"
                        )
                    else:
                        result = exa.search(
                            description,
                            type="neural",
                            category="company",
                            use_autoprompt=True,
                            num_results=3
                        )
                    return [item.url for item in result.results]
                except Exception as e:
                    st.error(f"Exa'dan rakip URL'leri alınırken hata: {str(e)}")
                    return []

        class CompetitorDataSchema(BaseModel):
            company_name: str = Field(description="Şirketin adı")
            pricing: str = Field(description="Fiyatlandırma detayları, kademeler ve planlar")
            key_features: List[str] = Field(description="Ürün/hizmetin ana özellikleri ve yetenekleri")
            tech_stack: List[str] = Field(description="Kullanılan teknolojiler, çerçeveler ve araçlar")
            marketing_focus: str = Field(description="Ana pazarlama açıları ve hedef kitle")
            customer_feedback: str = Field(description="Müşteri görüşleri, değerlendirmeleri ve geri bildirimleri")

        def extract_competitor_info(competitor_url: str) -> Optional[dict]:
            try:
                # API anahtarı ile FirecrawlApp'i başlat
                app = FirecrawlApp(api_key=st.session_state.firecrawl_api_key)
                
                # Alt sayfaları taramak için joker karakter ekle
                url_pattern = f"{competitor_url}/*"
                
                extraction_prompt = """
                Şirketin sunduğu hizmetler hakkında detaylı bilgi çıkarın:
                - Şirket adı ve temel bilgiler
                - Fiyatlandırma detayları, planlar ve kademeler
                - Ana özellikler ve temel yetenekler
                - Teknoloji yığını ve teknik detaylar
                - Pazarlama odağı ve hedef kitle
                - Müşteri geri bildirimleri ve görüşleri
                
                Her alan için kapsamlı bilgi sağlamak üzere tüm web sitesi içeriğini analiz edin.
                """
                
                response = app.extract(
                    [url_pattern],
                    {
                        'prompt': extraction_prompt,
                        'schema': CompetitorDataSchema.model_json_schema(),
                    }
                )
                
                if response.get('success') and response.get('data'):
                    extracted_info = response['data']
                    
                    # JSON yapısı oluştur
                    competitor_json = {
                        "competitor_url": competitor_url,
                        "company_name": extracted_info.get('company_name', 'N/A'),
                        "pricing": extracted_info.get('pricing', 'N/A'),
                        "key_features": extracted_info.get('key_features', [])[:5],  # İlk 5 özellik
                        "tech_stack": extracted_info.get('tech_stack', [])[:5],      # İlk 5 teknoloji
                        "marketing_focus": extracted_info.get('marketing_focus', 'N/A'),
                        "customer_feedback": extracted_info.get('customer_feedback', 'N/A')
                    }
                    
                    return competitor_json
                    
                else:
                    return None
                    
            except Exception as e:
                return None

        def generate_comparison_report(competitor_data: list) -> None:
            # Rakip verilerini prompt için formatla
            formatted_data = json.dumps(competitor_data, indent=2)
            print(formatted_data)
            
            # Daha yapılandırılmış çıktı için güncellenmiş sistem prompt'u
            system_prompt = f"""
            Uzman bir iş analisti olarak, aşağıdaki JSON formatındaki rakip verilerini analiz edin ve yapılandırılmış bir karşılaştırma oluşturun.
            Anahtar bilgileri özetleyin ve özlü noktalara dönüştürün.

            {formatted_data}

            Verileri TAM OLARAK bu sütunlarla yapılandırılmış formatta döndürün:
            Şirket, Fiyatlandırma, Ana Özellikler, Teknoloji Yığını, Pazarlama Odağı, Müşteri Geri Bildirimi

            Kurallar:
            1. Şirket için: Şirket adını ve URL'yi dahil edin
            2. Ana Özellikler için: Sadece en önemli 3 özelliği listeleyin
            3. Teknoloji Yığını için: Sadece en ilgili 3 teknolojiyi listeleyin
            4. Tüm girişleri net ve özlü tutun
            5. Geri bildirimleri kısa alıntılar olarak formatlayın
            6. SADECE yapılandırılmış verileri döndürün, ek metin yok
            """

            # Ajan'dan karşılaştırma verilerini al
            comparison_response = comparison_agent.run(system_prompt)
            
            try:
                # Yanıtı satırlara böl ve temizle
                table_lines = [
                    line.strip() 
                    for line in comparison_response.content.split('\n') 
                    if line.strip() and '|' in line
                ]
                
                # Başlıkları çıkar (ilk satır)
                headers = [
                    col.strip() 
                    for col in table_lines[0].split('|') 
                    if col.strip()
                ]
                
                # Veri satırlarını çıkar (başlık ve ayırıcı satırları atla)
                data_rows = []
                for line in table_lines[2:]:  # Başlık ve ayırıcı satırları atla
                    row_data = [
                        cell.strip() 
                        for cell in line.split('|') 
                        if cell.strip()
                    ]
                    if len(row_data) == len(headers):
                        data_rows.append(row_data)
                
                # DataFrame oluştur
                df = pd.DataFrame(
                    data_rows,
                    columns=headers
                )
                
                # Tabloyu göster
                st.subheader("Rakip Karşılaştırması")
                st.table(df)
                
            except Exception as e:
                st.error(f"Karşılaştırma tablosu oluşturulurken hata: {str(e)}")
                st.write("Hata ayıklama için ham karşılaştırma verileri:", comparison_response.content)

        def generate_analysis_report(competitor_data: list):
            # Rakip verilerini prompt için formatla
            formatted_data = json.dumps(competitor_data, indent=2)
            print("Analiz Verileri:", formatted_data)  # Hata ayıklama için
            
            report = analysis_agent.run(
                f"""Aşağıdaki JSON formatındaki rakip verilerini analiz edin ve kendi şirketimi geliştirmek için pazar fırsatlarını belirleyin:
                
                {formatted_data}

                Görevler:
                1. Rakip tekliflerine dayalı pazar boşluklarını ve fırsatlarını belirleyin
                2. Üzerine çıkabileceğimiz rakip zayıflıklarını analiz edin
                3. Geliştirmemiz gereken benzersiz özellikler veya yetenekler önerin
                4. Rekabet avantajı elde etmek için fiyatlandırma ve konumlandırma stratejileri önerin
                5. Az hizmet verilen pazar segmentlerinde spesifik büyüme fırsatlarını belirleyin
                6. Ürün geliştirme ve pazara giriş stratejisi için uygulanabilir öneriler sunun

                Rakiplerden farklılaşabileceğimiz ve daha iyi yapabileceğimiz fırsatlara odaklanın.
                Ele alabileceğimiz karşılanmamış müşteri ihtiyaçlarını veya sorunlarını vurgulayın.
                """
            )
            return report.content

        # Kullanıcı düğmeye tıkladığında analizi çalıştır
        if st.button("Rakipleri Analiz Et"):
            if url or description:
                with st.spinner("Rakip URL'leri alınıyor..."):
                    competitor_urls = get_competitor_urls(url=url, description=description)
                    st.write(f"Rakip URL'leri: {competitor_urls}")
                
                competitor_data = []
                for comp_url in competitor_urls:
                    with st.spinner(f"Rakip Analiz Ediliyor: {comp_url}..."):
                        competitor_info = extract_competitor_info(comp_url)
                        if competitor_info is not None:
                            competitor_data.append(competitor_info)
                
                if competitor_data:
                    # Karşılaştırma raporunu oluştur ve göster
                    with st.spinner("Karşılaştırma tablosu oluşturuluyor..."):
                        generate_comparison_report(competitor_data)
                    
                    # Son analiz raporunu oluştur ve göster
                    with st.spinner("Analiz raporu oluşturuluyor..."):
                        analysis_report = generate_analysis_report(competitor_data)
                        st.subheader("Rakip Analiz Raporu")
                        st.markdown(analysis_report)
                    
                    st.success("Analiz tamamlandı!")
                else:
                    st.error("Herhangi bir rakip URL'sinden veri çıkarılamadı")
            else:
                st.error("Lütfen bir URL veya açıklama girin.")