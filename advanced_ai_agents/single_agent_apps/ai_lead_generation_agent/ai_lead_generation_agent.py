import streamlit as st
import requests
from agno.agent import Agent
from agno.tools.firecrawl import FirecrawlTools
from agno.models.openai import OpenAIChat
from firecrawl import FirecrawlApp
from pydantic import BaseModel, Field
from typing import List
from composio_phidata import Action, ComposioToolSet
import json

class QuoraKullaniciEtkilesimSema(BaseModel):
    kullanici_adi: str = Field(description="Soru veya cevap paylaşan kullanıcının kullanıcı adı")
    biyografi: str = Field(description="Kullanıcının biyografisi veya açıklaması")
    paylasim_turu: str = Field(description="Paylaşım türü, 'soru' veya 'cevap'")
    zaman_damgasi: str = Field(description="Soru veya cevabın paylaşıldığı zaman")
    begeni_sayisi: int = Field(default=0, description="Alınan beğeni sayısı")
    linkler: List[str] = Field(default_factory=list, description="Paylaşımda bulunan linkler")

class QuoraSayfaSema(BaseModel):
    etkilesimler: List[QuoraKullaniciEtkilesimSema] = Field(description="Sayfadaki tüm kullanıcı etkileşimlerinin (sorular ve cevaplar) listesi")

def url_ara(sirket_aciklamasi: str, firecrawl_api_key: str, link_sayisi: int) -> List[str]:
    url = "https://api.firecrawl.dev/v1/search"
    headers = {
        "Authorization": f"Bearer {firecrawl_api_key}",
        "Content-Type": "application/json"
    }
    sorgu1 = f"quora websites where people are looking for {sirket_aciklamasi} services"
    payload = {
        "query": sorgu1,
        "limit": link_sayisi,
        "lang": "en",
        "location": "United States",
        "timeout": 60000,
    }
    response = requests.post(url, json=payload, headers=headers)
    if response.status_code == 200:
        data = response.json()
        if data.get("success"):
            results = data.get("data", [])
            return [result["url"] for result in results]
    return []

def url_lerden_kullanici_bilgisi_cikar(urls: List[str], firecrawl_api_key: str) -> List[dict]:
    kullanici_bilgisi_listesi = []
    firecrawl_app = FirecrawlApp(api_key=firecrawl_api_key)
    
    try:
        for url in urls:
            response = firecrawl_app.extract(
                [url],
                {
                    'prompt': 'Quora gönderilerinden kullanıcı adı, biyografi, paylaşım türü (soru/cevap), zaman damgası, beğeni sayısı ve konuyla ilgili soru soran veya cevap veren potansiyel müşterileri belirlemeye odaklanarak tüm linkleri içeren kullanıcı bilgilerini çıkar.',
                    'schema': QuoraSayfaSema.model_json_schema(),
                }
            )
            
            if response.get('success') and response.get('status') == 'completed':
                etkilesimler = response.get('data', {}).get('etkilesimler', [])
                if etkilesimler:
                    kullanici_bilgisi_listesi.append({
                        "website_url": url,
                        "kullanici_bilgisi": etkilesimler
                    })
    except Exception:
        pass
    
    return kullanici_bilgisi_listesi

def kullanici_bilgisini_duz_json_formatina_donustur(kullanici_bilgisi_listesi: List[dict]) -> List[dict]:
    duz_veri = []
    
    for bilgi in kullanici_bilgisi_listesi:
        website_url = bilgi["website_url"]
        kullanici_bilgisi = bilgi["kullanici_bilgisi"]
        
        for etkilesim in kullanici_bilgisi:
            duz_etkilesim = {
                "Website URL": website_url,
                "Kullanıcı Adı": etkilesim.get("kullanici_adi", ""),
                "Biyografi": etkilesim.get("biyografi", ""),
                "Paylaşım Türü": etkilesim.get("paylasim_turu", ""),
                "Zaman Damgası": etkilesim.get("zaman_damgasi", ""),
                "Beğeni Sayısı": etkilesim.get("begeni_sayisi", 0),
                "Linkler": ", ".join(etkilesim.get("linkler", [])),
            }
            duz_veri.append(duz_etkilesim)
    
    return duz_veri

def google_sheets_ajan_olustur(composio_api_key: str, openai_api_key: str) -> Agent:
    composio_toolset = ComposioToolSet(api_key=composio_api_key)
    google_sheets_tool = composio_toolset.get_tools(actions=[Action.GOOGLESHEETS_SHEET_FROM_JSON])[0]
    
    google_sheets_ajan = Agent(
        model=OpenAIChat(id="gpt-4o-mini", api_key=openai_api_key),
        tools=[google_sheets_tool],
        show_tool_calls=True,
        instructions="Google Sheets oluşturma ve güncelleme konusunda uzmansınız. Size JSON formatında kullanıcı bilgileri verilecek ve bunları yeni bir Google Sheet'e yazmanız gerekecek.",
        markdown=True
    )
    return google_sheets_ajan

def google_sheets_e_yaz(duz_veri: List[dict], composio_api_key: str, openai_api_key: str) -> str:
    google_sheets_ajan = google_sheets_ajan_olustur(composio_api_key, openai_api_key)
    
    try:
        message = (
            "Bu verilerle yeni bir Google Sheet oluştur. "
            "Sayfanın şu sütunları olmalı: Website URL, Kullanıcı Adı, Biyografi, Paylaşım Türü, Zaman Damgası, Beğeni Sayısı ve Linkler, belirtildiği sırayla. "
            "İşte JSON formatındaki veriler:\n\n"
            f"{json.dumps(duz_veri, indent=2)}"
        )
        
        create_sheet_response = google_sheets_ajan.run(message)
        
        if "https://docs.google.com/spreadsheets/d/" in create_sheet_response.content:
            google_sheets_link = create_sheet_response.content.split("https://docs.google.com/spreadsheets/d/")[1].split(" ")[0]
            return f"https://docs.google.com/spreadsheets/d/{google_sheets_link}"
    except Exception:
        pass
    return None

def prompt_donusum_ajan_olustur(openai_api_key: str) -> Agent:
    return Agent(
        model=OpenAIChat(id="gpt-4o-mini", api_key=openai_api_key),
        instructions="""Detaylı kullanıcı sorgularını özlü şirket açıklamalarına dönüştürme konusunda uzmansınız.
Göreviniz, temel iş/ürün odağını 3-4 kelimede çıkarmaktır.

Örnekler:
Girdi: "E-ticaret mağazaları için yapay zeka destekli müşteri hizmetleri sohbet botları arayan müşteriler oluştur."
Çıktı: "E-ticaret için yapay zeka destekli müşteri hizmetleri sohbet botları"

Girdi: "Sesli kitaplar ve podcastler oluşturmak için ses klonlama teknolojisiyle ilgilenen kişileri bul"
Çıktı: "ses klonlama teknolojisi"

Girdi: "Yapay zeka özelliklerine sahip otomatik video düzenleme yazılımına ihtiyaç duyan kullanıcıları arıyorum"
Çıktı: "yapay zeka video düzenleme yazılımı"

Girdi: "Dolandırıcılık tespiti için makine öğrenimi çözümleri uygulamak isteyen işletmeleri bulmam gerekiyor"
Çıktı: "makine öğrenimi dolandırıcılık tespiti"

Her zaman temel ürün/hizmete odaklanın ve özlü ama net olun.""",
        markdown=True
    )

def main():
    st.title("🎯 Yapay Zeka Müşteri Adayı Oluşturma Ajanı")
    st.info("Bu firecrawl destekli ajan, Quora'dan ilgili gönderileri arayarak ve kullanıcı bilgilerini çıkararak müşteri adayları oluşturmanıza yardımcı olur.")

    with st.sidebar:
        st.header("API Anahtarları")
        firecrawl_api_key = st.text_input("Firecrawl API Anahtarı", type="password")
        st.caption(" Firecrawl API anahtarınızı [Firecrawl'un web sitesinden](https://www.firecrawl.dev/app/api-keys) alın")
        openai_api_key = st.text_input("OpenAI API Anahtarı", type="password")
        st.caption(" OpenAI API anahtarınızı [OpenAI'nin web sitesinden](https://platform.openai.com/api-keys) alın")
        composio_api_key = st.text_input("Composio API Anahtarı", type="password")
        st.caption(" Composio API anahtarınızı [Composio'nun web sitesinden](https://composio.ai) alın")
        
        link_sayisi = st.number_input("Aranacak link sayısı", min_value=1, max_value=10, value=3)
        
        if st.button("Sıfırla"):
            st.session_state.clear()
            st.experimental_rerun()

    kullanici_sorgusu = st.text_area(
        "Ne tür müşteri adayları aradığınızı açıklayın:",
        placeholder="örn., Yapay zeka özelliklerine sahip otomatik video düzenleme yazılımına ihtiyaç duyan kullanıcıları arıyorum",
        help="Ürün/hizmet ve hedef kitle hakkında spesifik olun. Yapay zeka bunu odaklanmış bir arama sorgusuna dönüştürecek."
    )

    if st.button("Müşteri Adayları Oluştur"):
        if not all([firecrawl_api_key, openai_api_key, composio_api_key, kullanici_sorgusu]):
            st.error("Lütfen tüm API anahtarlarını doldurun ve ne tür müşteri adayları aradığınızı açıklayın.")
        else:
            with st.spinner("Sorgunuz işleniyor..."):
                donusum_ajan = prompt_donusum_ajan_olustur(openai_api_key)
                sirket_aciklamasi = donusum_ajan.run(f"Bu sorguyu özlü 3-4 kelimelik bir şirket açıklamasına dönüştür: {kullanici_sorgusu}")
                st.write("🎯 Aranıyor:", sirket_aciklamasi.content)
            
            with st.spinner("İlgili URL'ler aranıyor..."):
                urls = url_ara(sirket_aciklamasi.content, firecrawl_api_key, link_sayisi)
            
            if urls:
                st.subheader("Kullanılan Quora Linkleri:")
                for url in urls:
                    st.write(url)
                
                with st.spinner("URL'lerden kullanıcı bilgisi çıkarılıyor..."):
                    kullanici_bilgisi_listesi = url_lerden_kullanici_bilgisi_cikar(urls, firecrawl_api_key)
                
                with st.spinner("Kullanıcı bilgisi formatlanıyor..."):
                    duz_veri = kullanici_bilgisini_duz_json_formatina_donustur(kullanici_bilgisi_listesi)
                
                with st.spinner("Google Sheets'e yazılıyor..."):
                    google_sheets_link = google_sheets_e_yaz(duz_veri, composio_api_key, openai_api_key)
                
                if google_sheets_link:
                    st.success("Müşteri adayı oluşturma ve Google Sheets'e veri yazma başarıyla tamamlandı!")
                    st.subheader("Google Sheets Linki:")
                    st.markdown(f"[Google Sheet'i Görüntüle]({google_sheets_link})")
                else:
                    st.error("Google Sheets linki alınamadı.")
            else:
                st.warning("İlgili URL bulunamadı.")

if __name__ == "__main__":
    main()