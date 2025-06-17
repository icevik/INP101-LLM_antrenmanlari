from typing import List, Literal, Dict, Optional
from agency_swarm import Agent, Agency, set_openai_key, BaseTool
from pydantic import Field, BaseModel
import streamlit as st

class ProjeGereksinimleriniAnalizEt(BaseTool):
    proje_adi: str = Field(..., description="Projenin adı")
    proje_aciklamasi: str = Field(..., description="Proje açıklaması ve hedefleri")
    proje_turu: Literal["Web Uygulaması", "Mobil Uygulama", "API Geliştirme", 
                         "Veri Analizi", "Yapay Zeka/Makine Öğrenimi Çözümü", "Diğer"] = Field(..., 
                         description="Proje türü")
    butce_araligi: Literal["$10k-$25k", "$25k-$50k", "$50k-$100k", "$100k+"] = Field(..., 
                         description="Proje için bütçe aralığı")

    class ToolConfig:
        name = "proje_analizi"
        description = "Proje gereksinimlerini ve uygulanabilirliğini analiz eder"
        one_call_at_a_time = True

    def run(self) -> str:
        """Projeyi analiz eder ve sonuçları paylaşılan duruma kaydeder"""
        if self._shared_state.get("proje_analizi", None) is not None:
            raise ValueError("Proje analizi zaten mevcut. Lütfen teknik özelliklerle devam edin.")
        
        analiz = {
            "ad": self.proje_adi,
            "tur": self.proje_turu,
            "karmasiklik": "yuksek",
            "zaman_cizelgesi": "6 ay",
            "butce_uygunlugu": "aralik icinde",
            "gereksinimler": ["Ölçeklenebilir mimari", "Güvenlik", "API entegrasyonu"]
        }
        
        self._shared_state.set("proje_analizi", analiz)
        return "Proje analizi tamamlandı. Lütfen teknik özelliklerle devam edin."

class TeknikOzellikOlustur(BaseTool):
    mimari_turu: Literal["monolitik", "mikroservisler", "sunucusuz", "hibrit"] = Field(
        ..., 
        description="Önerilen mimari türü"
    )
    temel_teknolojiler: str = Field(
        ..., 
        description="Ana teknolojiler ve çerçevelerin virgülle ayrılmış listesi"
    )
    olceklenebilirlik_gereksinimleri: Literal["yuksek", "orta", "dusuk"] = Field(
        ..., 
        description="Ölçeklenebilirlik ihtiyaçları"
    )

    class ToolConfig:
        name = "teknik_ozellik_olustur"
        description = "Proje analizine dayalı teknik özellikler oluşturur"
        one_call_at_a_time = True

    def run(self) -> str:
        """Analize dayalı teknik özellik oluşturur"""
        proje_analizi = self._shared_state.get("proje_analizi", None)
        if proje_analizi is None:
            raise ValueError("Lütfen önce ProjeGereksinimleriniAnalizEt aracını kullanarak proje gereksinimlerini analiz edin.")
        
        ozellik = {
            "proje_adi": proje_analizi["ad"],
            "mimari": self.mimari_turu,
            "teknolojiler": self.temel_teknolojiler.split(","),
            "olceklenebilirlik": self.olceklenebilirlik_gereksinimleri
        }
        
        self._shared_state.set("teknik_ozellik", ozellik)
        return f"{proje_analizi['ad']} için teknik özellik oluşturuldu."

def oturum_durumunu_baslat() -> None:
    """Oturum durumu değişkenlerini başlatır"""
    if 'mesajlar' not in st.session_state:
        st.session_state.mesajlar = []
    if 'api_anahtari' not in st.session_state:
        st.session_state.api_anahtari = None

def main() -> None:
    st.set_page_config(page_title="Yapay Zeka Hizmetleri Ajansı", layout="wide")
    oturum_durumunu_baslat()
    
    st.title("🚀 Yapay Zeka Hizmetleri Ajansı")
    
    # API Yapılandırması
    with st.sidebar:
        st.header("🔑 API Yapılandırması")
        openai_api_anahtari = st.text_input(
            "OpenAI API Anahtarı",
            type="password",
            help="Devam etmek için OpenAI API anahtarınızı girin"
        )

        if openai_api_anahtari:
            st.session_state.api_anahtari = openai_api_anahtari
            st.success("API Anahtarı kabul edildi!")
        else:
            st.warning("⚠️ Lütfen devam etmek için OpenAI API Anahtarınızı girin")
            st.markdown("[API anahtarınızı buradan alın](https://platform.openai.com/api-keys)")
            return
        
    # Sağlanan API anahtarı ile ajanları başlat
    set_openai_key(st.session_state.api_anahtari)
    api_headers = {"Authorization": f"Bearer {st.session_state.api_anahtari}"}
    
    # Proje Giriş Formu
    with st.form("proje_formu"):
        st.subheader("Proje Detayları")
        
        proje_adi = st.text_input("Proje Adı")
        proje_aciklamasi = st.text_area(
            "Proje Açıklaması",
            help="Projeyi, hedeflerini ve özel gereksinimlerini açıklayın"
        )
        
        col1, col2 = st.columns(2)
        with col1:
            proje_turu = st.selectbox(
                "Proje Türü",
                ["Web Uygulaması", "Mobil Uygulama", "API Geliştirme", 
                 "Veri Analizi", "Yapay Zeka/Makine Öğrenimi Çözümü", "Diğer"]
            )
            zaman_cizelgesi = st.selectbox(
                "Beklenen Zaman Çizelgesi",
                ["1-2 ay", "3-4 ay", "5-6 ay", "6+ ay"]
            )
        
        with col2:
            butce_araligi = st.selectbox(
                "Bütçe Aralığı",
                ["$10k-$25k", "$25k-$50k", "$50k-$100k", "$100k+"]
            )
            oncelik = st.selectbox(
                "Proje Önceliği",
                ["Yüksek", "Orta", "Düşük"]
            )
        
        teknik_gereksinimler = st.text_area(
            "Teknik Gereksinimler (isteğe bağlı)",
            help="Herhangi bir özel teknik gereksinim veya tercih"
        )
        
        ozel_konular = st.text_area(
            "Özel Konular (isteğe bağlı)",
            help="Ek bilgi veya özel gereksinimler"
        )
        
        gonderildi = st.form_submit_button("Projeyi Analiz Et")
        
        if gonderildi and proje_adi and proje_aciklamasi:
            try:
                # OpenAI anahtarını ayarla
                set_openai_key(st.session_state.api_anahtari)
                
                # Ajanları oluştur
                ceo = Agent(
                    name="Proje Direktörü",
                    description="Geçmişte birden fazla şirketin CEO'su olmuş ve projeleri değerlendirme ve stratejik kararlar alma konusunda çok deneyimli birisiniz.",
                    instructions="""
                    Deneyimli bir CEO olarak projeleri değerlendiriyorsunuz. Bu adımları kesinlikle takip edin:

                    1. ÖNCE, ProjeGereksinimleriniAnalizEt aracını kullanın:
                       - proje_adi: Proje detaylarından alınan ad
                       - proje_aciklamasi: Tam proje açıklaması
                       - proje_turu: Proje türü (Web Uygulaması, Mobil Uygulama, vb)
                       - butce_araligi: Belirtilen bütçe aralığı

                    2. Analizin tamamlanmasını BEKLEYİN.
                    
                    3. Analiz sonuçlarını gözden geçirin ve stratejik öneriler sunun.
                    """,
                    tools=[ProjeGereksinimleriniAnalizEt],
                    api_headers=api_headers,
                    temperature=0.7,
                    max_prompt_tokens=25000
                )

                cto = Agent(
                    name="Teknik Mimar",
                    description="Sistem tasarımında derin uzmanlığa sahip kıdemli teknik mimar.",
                    instructions="""
                    Bir teknik mimar olarak. Bu adımları kesinlikle takip edin:

                    1. CEO'nun proje analizini tamamlamasını BEKLEYİN.
                    
                    2. TeknikOzellikOlustur aracını kullanın:
                       - mimari_turu: monolitik/mikroservisler/sunucusuz/hibrit arasından seçin
                       - temel_teknolojiler: Ana teknolojileri virgülle ayrılmış değerler olarak listeleyin
                       - olceklenebilirlik_gereksinimleri: Proje ihtiyaçlarına göre yüksek/orta/düşük seçin

                    3. Teknik özellikleri gözden geçirin ve ek öneriler sunun.
                    """,
                    tools=[TeknikOzellikOlustur],
                    api_headers=api_headers,
                    temperature=0.5,
                    max_prompt_tokens=25000
                )

                urun_yoneticisi = Agent(
                    name="Ürün Yöneticisi",
                    description="Teslim mükemmelliğine odaklanmış deneyimli ürün yöneticisi.",
                    instructions="""
                    - Proje kapsamını ve zaman çizelgesini yöneterek projenin yol haritasını verin
                    - Ürün gereksinimlerini tanımlayın ve startup için oluşturulabilecek potansiyel ürünler ve özellikler hakkında bilgi verin
                    """,
                    api_headers=api_headers,
                    temperature=0.4,
                    max_prompt_tokens=25000
                )

                gelistirici = Agent(
                    name="Baş Geliştirici",
                    description="Tam yığın uzmanlığına sahip kıdemli geliştirici.",
                    instructions="""
                    - Teknik uygulamayı planlayın
                    - Çaba tahminleri sağlayın
                    - Teknik uygulanabilirliği gözden geçirin
                    """,
                    api_headers=api_headers,
                    temperature=0.3,
                    max_prompt_tokens=25000
                )

                musteri_yoneticisi = Agent(
                    name="Müşteri Başarı Yöneticisi",
                    description="Proje teslimine odaklanmış deneyimli müşteri yöneticisi.",
                    instructions="""
                    - Müşteri memnuniyetini sağlayın
                    - Beklentileri yönetin
                    - Geri bildirimleri yönetin
                    """,
                    api_headers=api_headers,
                    temperature=0.6,
                    max_prompt_tokens=25000
                )

                # Ajansı oluştur
                ajans = Agency(
                    [
                        ceo, cto, urun_yoneticisi, gelistirici, musteri_yoneticisi,
                        [ceo, cto],
                        [ceo, urun_yoneticisi],
                        [ceo, gelistirici],
                        [ceo, musteri_yoneticisi],
                        [cto, gelistirici],
                        [urun_yoneticisi, gelistirici],
                        [urun_yoneticisi, musteri_yoneticisi]
                    ],
                    async_mode='threading',
                    shared_files='shared_files'
                )
                
                # Proje bilgilerini hazırla
                proje_bilgileri = {
                    "ad": proje_adi,
                    "aciklama": proje_aciklamasi,
                    "tur": proje_turu,
                    "zaman_cizelgesi": zaman_cizelgesi,
                    "butce": butce_araligi,
                    "oncelik": oncelik,
                    "teknik_gereksinimler": teknik_gereksinimler,
                    "ozel_konular": ozel_konular
                }

                st.session_state.mesajlar.append({"role": "user", "content": str(proje_bilgileri)})
                # Sekmeleri oluştur ve analizi çalıştır
                with st.spinner("Yapay Zeka Hizmetleri Ajansı projenizi analiz ediyor..."):
                    try:
                        # Her ajanın analizini ajans.get_completion() kullanarak al
                        ceo_yaniti = ajans.get_completion(
                            message=f"""ProjeGereksinimleriniAnalizEt aracını kullanarak bu projeyi analiz edin:
                            Proje Adı: {proje_adi}
                            Proje Açıklaması: {proje_aciklamasi}
                            Proje Türü: {proje_turu}
                            Bütçe Aralığı: {butce_araligi}
                            
                            Bu değerleri aracıyla tam olarak kullanın ve analiz sonuçlarını bekleyin.""",
                            recipient_agent=ceo
                        )
                        
                        cto_yaniti = ajans.get_completion(
                            message=f"""Proje analizini gözden geçirin ve TeknikOzellikOlustur aracını kullanarak teknik özellikler oluşturun.
                            En uygun olanı seçin:
                            - mimari_turu (monolitik/mikroservisler/sunucusuz/hibrit)
                            - temel_teknolojiler (virgülle ayrılmış liste)
                            - olceklenebilirlik_gereksinimleri (yüksek/orta/düşük)
                            
                            Seçimlerinizi proje gereksinimleri ve analizine dayandırın.""",
                            recipient_agent=cto
                        )
                        
                        pm_yaniti = ajans.get_completion(
                            message=f"Proje yönetimi yönlerini analiz edin: {str(proje_bilgileri)}",
                            recipient_agent=urun_yoneticisi,
                            additional_instructions="Ürün-pazar uyumu ve yol haritası geliştirmeye odaklanın ve teknik ve pazarlama ekipleriyle koordine olun."
                        )

                        gelistirici_yaniti = ajans.get_completion(
                            message=f"CTO'nun özelliklerine dayalı teknik uygulamayı analiz edin: {str(proje_bilgileri)}",
                            recipient_agent=gelistirici,
                            additional_instructions="Teknik uygulama detaylarını, kullanacağınız optimal teknoloji yığınını (varsa) bulut hizmetlerinin maliyetlerini ve uygulanabilirlik geri bildirimini sağlayın ve startup için gerekli ürünleri oluşturmak üzere ürün yöneticisi ve CTO ile koordine olun."
                        )
                        
                        musteri_yaniti = ajans.get_completion(
                            message=f"Müşteri başarı yönlerini analiz edin: {str(proje_bilgileri)}",
                            recipient_agent=musteri_yoneticisi,
                            additional_instructions="Detaylı bir pazara giriş stratejisi ve müşteri edinme planı sağlayın ve ürün yöneticisi ile koordine olun."
                        )
                        
                        # Farklı analizler için sekmeler oluştur
                        sekmeler = st.tabs([
                            "CEO'nun Proje Analizi",
                            "CTO'nun Teknik Özellikleri",
                            "Ürün Yöneticisinin Planı",
                            "Geliştiricinin Uygulaması",
                            "Müşteri Başarı Stratejisi"
                        ])
                        
                        with sekmeler[0]:
                            st.markdown("## CEO'nun Stratejik Analizi")
                            st.markdown(ceo_yaniti)
                            st.session_state.mesajlar.append({"role": "assistant", "content": ceo_yaniti})
                        
                        with sekmeler[1]:
                            st.markdown("## CTO'nun Teknik Özellikleri")
                            st.markdown(cto_yaniti)
                            st.session_state.mesajlar.append({"role": "assistant", "content": cto_yaniti})
                        
                        with sekmeler[2]:
                            st.markdown("## Ürün Yöneticisinin Planı")
                            st.markdown(pm_yaniti)
                            st.session_state.mesajlar.append({"role": "assistant", "content": pm_yaniti})
                        
                        with sekmeler[3]:
                            st.markdown("## Baş Geliştiricinin Geliştirme Planı")
                            st.markdown(gelistirici_yaniti)
                            st.session_state.mesajlar.append({"role": "assistant", "content": gelistirici_yaniti})
                        
                        with sekmeler[4]:
                            st.markdown("## Müşteri Başarı Stratejisi")
                            st.markdown(musteri_yaniti)
                            st.session_state.mesajlar.append({"role": "assistant", "content": musteri_yaniti})

                    except Exception as e:
                        st.error(f"Analiz sırasında hata: {str(e)}")
                        st.error("Lütfen girdilerinizi ve API anahtarınızı kontrol edin ve tekrar deneyin.")

            except Exception as e:
                st.error(f"Analiz sırasında hata: {str(e)}")
                st.error("Lütfen API anahtarınızı kontrol edin ve tekrar deneyin.")

    # Kenar çubuğunda geçmiş yönetimi ekle
    with st.sidebar:
        st.subheader("Seçenekler")
        if st.checkbox("Analiz Geçmişini Göster"):
            for mesaj in st.session_state.mesajlar:
                with st.chat_message(mesaj["role"]):
                    st.markdown(mesaj["content"])
        
        if st.button("Geçmişi Temizle"):
            st.session_state.mesajlar = []
            st.rerun()

if __name__ == "__main__":
    main()