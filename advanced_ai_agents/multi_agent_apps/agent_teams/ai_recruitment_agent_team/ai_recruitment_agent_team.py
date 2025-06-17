from typing import Literal, Tuple, Dict, Optional
import os
import time
import json
import requests
import PyPDF2
from datetime import datetime, timedelta
import pytz

import streamlit as st
from agno.agent import Agent
from agno.models.openai import OpenAIChat
from agno.tools.email import EmailTools
from phi.tools.zoom import ZoomTool
from phi.utils.log import logger
from streamlit_pdf_viewer import pdf_viewer



class CustomZoomTool(ZoomTool):
    def __init__(self, *, account_id: Optional[str] = None, client_id: Optional[str] = None, client_secret: Optional[str] = None, name: str = "zoom_tool"):
        super().__init__(account_id=account_id, client_id=client_id, client_secret=client_secret, name=name)
        self.token_url = "https://zoom.us/oauth/token"
        self.access_token = None
        self.token_expires_at = 0

    def get_access_token(self) -> str:
        if self.access_token and time.time() < self.token_expires_at:
            return str(self.access_token)
            
        headers = {"Content-Type": "application/x-www-form-urlencoded"}
        data = {"grant_type": "account_credentials", "account_id": self.account_id}

        try:
            response = requests.post(self.token_url, headers=headers, data=data, auth=(self.client_id, self.client_secret))
            response.raise_for_status()

            token_info = response.json()
            self.access_token = token_info["access_token"]
            expires_in = token_info["expires_in"]
            self.token_expires_at = time.time() + expires_in - 60

            self._set_parent_token(str(self.access_token))
            return str(self.access_token)

        except requests.RequestException as e:
            logger.error(f"Erişim tokeni alınırken hata oluştu: {e}")
            return ""

    def _set_parent_token(self, token: str) -> None:
        """Ana ZoomTool sınıfında token'ı ayarlamak için yardımcı metod"""
        if token:
            self._ZoomTool__access_token = token


# Rol gereksinimleri sabit sözlük olarak tanımlanmıştır
ROLE_REQUIREMENTS: Dict[str, str] = {
    "ai_ml_engineer": """
        Gerekli Beceriler:
        - Python, PyTorch/TensorFlow
        - Makine Öğrenmesi algoritmaları ve çerçeveleri
        - Derin Öğrenme ve Sinir Ağları
        - Veri ön işleme ve analizi
        - MLOps ve model dağıtımı
        - RAG, LLM, İnce Ayar ve Prompt Mühendisliği
    """,

    "frontend_engineer": """
        Gerekli Beceriler:
        - React/Vue.js/Angular
        - HTML5, CSS3, JavaScript/TypeScript
        - Duyarlı tasarım
        - Durum yönetimi
        - Frontend testi
    """,

    "backend_engineer": """
        Gerekli Beceriler:
        - Python/Java/Node.js
        - REST API'leri
        - Veritabanı tasarımı ve yönetimi
        - Sistem mimarisi
        - Bulut hizmetleri (AWS/GCP/Azure)
        - Kubernetes, Docker, CI/CD
    """
}


def init_session_state() -> None:
    """Sadece gerekli oturum durumu değişkenlerini başlatır."""
    defaults = {
        'candidate_email': "", 'openai_api_key': "", 'resume_text': "", 'analysis_complete': False,
        'is_selected': False, 'zoom_account_id': "", 'zoom_client_id': "", 'zoom_client_secret': "",
        'email_sender': "", 'email_passkey': "", 'company_name': "", 'current_pdf': None
    }
    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value


def create_resume_analyzer() -> Agent:
    """Özgeçmiş analiz ajanını oluşturur ve döndürür."""
    if not st.session_state.openai_api_key:
        st.error("Lütfen önce OpenAI API anahtarınızı girin.")
        return None

    return Agent(
        model=OpenAIChat(
            id="gpt-4o",
            api_key=st.session_state.openai_api_key
        ),
        description="Siz özgeçmişleri analiz eden uzman bir teknik işe alım uzmanısınız.",
        instructions=[
            "Özgeçmişi verilen iş gereksinimlerine göre analiz edin",
            "Güçlü potansiyel gösteren AI/ML adaylarına karşı esnek olun",
            "Proje deneyimini geçerli deneyim olarak değerlendirin",
            "Temel teknolojilerle pratik deneyime değer verin",
            "Seçim kararı ve geri bildirimle JSON yanıtı döndürün"
        ],
        markdown=True
    )

def create_email_agent() -> Agent:
    return Agent(
        model=OpenAIChat(
            id="gpt-4o",
            api_key=st.session_state.openai_api_key
        ),
        tools=[EmailTools(
            receiver_email=st.session_state.candidate_email,
            sender_email=st.session_state.email_sender,
            sender_name=st.session_state.company_name,
            sender_passkey=st.session_state.email_passkey
        )],
        description="Siz e-posta iletişimlerini yöneten profesyonel bir işe alım koordinatörüsünüz.",
        instructions=[
            "Profesyonel işe alım e-postaları tasarlayın ve gönderin",
            "İnsan gibi e-posta yazın ve tüm harfleri küçük kullanın",
            "Dostça ama profesyonel bir ton koruyun",
            "E-postaları her zaman şununla bitirin: 'saygılarımızla,\nai işe alım ekibi'",
            "İmzada gönderenin veya alıcının adını asla dahil etmeyin",
            f"Şirketin adı '{st.session_state.company_name}'"
        ],
        markdown=True,
        show_tool_calls=True
    )


def create_scheduler_agent() -> Agent:
    zoom_tools = CustomZoomTool(
        account_id=st.session_state.zoom_account_id,
        client_id=st.session_state.zoom_client_id,
        client_secret=st.session_state.zoom_client_secret
    )

    return Agent(
        name="Mülakat Planlayıcı",
        model=OpenAIChat(
            id="gpt-4o",
            api_key=st.session_state.openai_api_key
        ),
        tools=[zoom_tools],
        description="Siz bir mülakat planlama koordinatörüsünüz.",
        instructions=[
            "Zoom kullanarak teknik mülakatları planlamada uzmansınız",
            "Mülakatları iş saatleri içinde planlayın (9:00 - 17:00 EST)",
            "Uygun başlıklar ve açıklamalarla toplantılar oluşturun",
            "Tüm toplantı detaylarını yanıtlara dahil edin",
            "Tarihler için ISO 8601 formatını kullanın",
            "Planlama hatalarını zarifçe ele alın"
        ],
        markdown=True,
        show_tool_calls=True
    )


def extract_text_from_pdf(pdf_file) -> str:
    try:
        pdf_reader = PyPDF2.PdfReader(pdf_file)
        text = ""
        for page in pdf_reader.pages:
            text += page.extract_text()
        return text
    except Exception as e:
        st.error(f"PDF metni çıkarılırken hata oluştu: {str(e)}")
        return ""


def analyze_resume(
    resume_text: str,
    role: Literal["ai_ml_engineer", "frontend_engineer", "backend_engineer"],
    analyzer: Agent
) -> Tuple[bool, str]:
    try:
        response = analyzer.run(
            f"""Lütfen bu özgeçmişi aşağıdaki gereksinimlere göre analiz edin ve yanıtınızı geçerli JSON formatında verin:
            Rol Gereksinimleri:
            {ROLE_REQUIREMENTS[role]}
            Özgeçmiş Metni:
            {resume_text}
            Yanıtınız şu formatta geçerli bir JSON nesnesi olmalıdır:
            {{
                "selected": true/false,
                "feedback": "Kararı açıklayan detaylı geri bildirim",
                "matching_skills": ["beceri1", "beceri2"],
                "missing_skills": ["beceri3", "beceri4"],
                "experience_level": "junior/mid/senior"
            }}
            Değerlendirme kriterleri:
            1. Gerekli becerilerin en az %70'ini karşılamalı
            2. Hem teorik bilgi hem de pratik deneyimi göz önünde bulundurun
            3. Proje deneyimine ve gerçek dünya uygulamalarına değer verin
            4. Benzer teknolojilerden aktarılabilir becerileri düşünün
            5. Sürekli öğrenme ve uyarlanabilirlik kanıtı arayın
            Önemli: Sadece JSON nesnesini döndürün, markdown biçimlendirmesi veya geri tırnak işaretleri olmadan.
            """
        )

        assistant_message = next((msg.content for msg in response.messages if msg.role == 'assistant'), None)
        if not assistant_message:
            raise ValueError("Yanıtta asistan mesajı bulunamadı.")

        result = json.loads(assistant_message.strip())
        if not isinstance(result, dict) or not all(k in result for k in ["selected", "feedback"]):
            raise ValueError("Geçersiz yanıt formatı")

        return result["selected"], result["feedback"]

    except (json.JSONDecodeError, ValueError) as e:
        st.error(f"Yanıt işlenirken hata oluştu: {str(e)}")
        return False, f"Özgeçmiş analiz edilirken hata oluştu: {str(e)}"


def send_selection_email(email_agent: Agent, to_email: str, role: str) -> None:
    email_agent.run(
        f"""
        {to_email} adresine {role} pozisyonu için seçimleri hakkında bir e-posta gönderin.
        E-posta şunları içermelidir:
        1. Seçildikleri için tebrik edin
        2. Süreçteki sonraki adımları açıklayın
        3. Yakında mülakat detaylarını alacaklarını belirtin
        4. Şirketin adı 'AI İşe Alım Ekibi'
        """
    )


def send_rejection_email(email_agent: Agent, to_email: str, role: str, feedback: str) -> None:
    """
    Yapıcı geri bildirimle red e-postası gönderir.
    """
    email_agent.run(
        f"""
        {to_email} adresine {role} pozisyonu için başvuruları hakkında bir e-posta gönderin.
        Bu özel stili kullanın:
        1. tüm harfleri küçük kullanın
        2. empatik ve insancıl olun
        3. şu geri bildirimden spesifik noktaları belirtin: {feedback}
        4. becerilerini geliştirmeye ve tekrar denemeye teşvik edin
        5. eksik becerilere dayalı bazı öğrenme kaynakları önerin
        6. e-postayı tam olarak şununla bitirin:
           saygılarımızla,
           ai işe alım ekibi
        
        İmzada hiçbir isim dahil etmeyin.
        Ton, hızlı ama düşünceli bir e-posta yazan bir insan gibi olmalı.
        """
    )


def schedule_interview(scheduler: Agent, candidate_email: str, email_agent: Agent, role: str) -> None:
    """
    İş saatleri içinde mülakatları planlar (9:00 - 17:00 IST).
    """
    try:
        # IST'deki mevcut zamanı al
        ist_tz = pytz.timezone('Asia/Kolkata')
        current_time_ist = datetime.now(ist_tz)

        tomorrow_ist = current_time_ist + timedelta(days=1)
        interview_time = tomorrow_ist.replace(hour=11, minute=0, second=0, microsecond=0)
        formatted_time = interview_time.strftime('%Y-%m-%dT%H:%M:%S')

        meeting_response = scheduler.run(
            f"""Bu özelliklerle 60 dakikalık teknik mülakat planlayın:
            - Başlık: '{role} Teknik Mülakatı'
            - Tarih: {formatted_time}
            - Saat Dilimi: IST (Hindistan Standart Saati)
            - Katılımcı: {candidate_email}
            
            Önemli Notlar:
            - Toplantı 9:00 - 17:00 IST arasında olmalı
            - Tüm iletişimler için IST (UTC+5:30) saat dilimini kullanın
            - Toplantı detaylarında saat dilimi bilgisini dahil edin
            """
        )

        email_agent.run(
            f"""Bu detaylarla bir mülakat onay e-postası gönderin:
            - Rol: {role} pozisyonu
            - Toplantı Detayları: {meeting_response}
            
            Önemli:
            - Zamanın IST (Hindistan Standart Saati) olduğunu açıkça belirtin
            - Adaydan 5 dakika erken katılmasını isteyin
            - Mümkünse saat dilimi dönüşüm bağlantısını dahil edin
            - Mülakata iyi hazırlanmasını ve çok gergin olmamasını söyleyin
            """
        )
        
        st.success("Mülakat başarıyla planlandı! Detaylar için e-postanızı kontrol edin.")
        
    except Exception as e:
        logger.error(f"Mülakat planlanırken hata oluştu: {str(e)}")
        st.error("Mülakat planlanamadı. Lütfen tekrar deneyin.")


def main() -> None:
    st.title("AI İşe Alım Sistemi")

    init_session_state()
    with st.sidebar:
        st.header("Yapılandırma")
        
        # OpenAI Yapılandırması
        st.subheader("OpenAI Ayarları")
        api_key = st.text_input("OpenAI API Anahtarı", type="password", value=st.session_state.openai_api_key, help="API anahtarınızı platform.openai.com adresinden alın")
        if api_key: st.session_state.openai_api_key = api_key

        st.subheader("Zoom Ayarları")
        zoom_account_id = st.text_input("Zoom Hesap ID", type="password", value=st.session_state.zoom_account_id)
        zoom_client_id = st.text_input("Zoom İstemci ID", type="password", value=st.session_state.zoom_client_id)
        zoom_client_secret = st.text_input("Zoom İstemci Gizli Anahtarı", type="password", value=st.session_state.zoom_client_secret)
        
        st.subheader("E-posta Ayarları")
        email_sender = st.text_input("Gönderen E-posta", value=st.session_state.email_sender, help="Gönderilecek e-posta adresi")
        email_passkey = st.text_input("E-posta Uygulama Şifresi", type="password", value=st.session_state.email_passkey, help="E-posta için uygulamaya özel şifre")
        company_name = st.text_input("Şirket Adı", value=st.session_state.company_name, help="E-posta iletişimlerinde kullanılacak isim")

        if zoom_account_id: st.session_state.zoom_account_id = zoom_account_id
        if zoom_client_id: st.session_state.zoom_client_id = zoom_client_id
        if zoom_client_secret: st.session_state.zoom_client_secret = zoom_client_secret
        if email_sender: st.session_state.email_sender = email_sender
        if email_passkey: st.session_state.email_passkey = email_passkey
        if company_name: st.session_state.company_name = company_name

        required_configs = {'OpenAI API Anahtarı': st.session_state.openai_api_key, 'Zoom Hesap ID': st.session_state.zoom_account_id,
                          'Zoom İstemci ID': st.session_state.zoom_client_id, 'Zoom İstemci Gizli Anahtarı': st.session_state.zoom_client_secret,
                          'Gönderen E-posta': st.session_state.email_sender, 'E-posta Şifresi': st.session_state.email_passkey,
                          'Şirket Adı': st.session_state.company_name}

    missing_configs = [k for k, v in required_configs.items() if not v]
    if missing_configs:
        st.warning(f"Lütfen kenar çubuğunda şunları yapılandırın: {', '.join(missing_configs)}")
        return

    if not st.session_state.openai_api_key:
        st.warning("Devam etmek için lütfen kenar çubuğuna OpenAI API anahtarınızı girin.")
        return

    role = st.selectbox("Başvurmak istediğiniz rolü seçin:", ["ai_ml_engineer", "frontend_engineer", "backend_engineer"])
    with st.expander("Gerekli Becerileri Görüntüle", expanded=True): st.markdown(ROLE_REQUIREMENTS[role])

    # Özgeçmiş yüklemeden önce "Yeni Başvuru" düğmesi ekle
    if st.button("📝 Yeni Başvuru"):
        # Sadece başvuruyla ilgili durumları temizle
        keys_to_clear = ['resume_text', 'analysis_complete', 'is_selected', 'candidate_email', 'current_pdf']
        for key in keys_to_clear:
            if key in st.session_state:
                st.session_state[key] = None if key == 'current_pdf' else ""
        st.rerun()

    resume_file = st.file_uploader("Özgeçmişinizi yükleyin (PDF)", type=["pdf"], key="resume_uploader")
    if resume_file is not None and resume_file != st.session_state.get('current_pdf'):
        st.session_state.current_pdf = resume_file
        st.session_state.resume_text = ""
        st.session_state.analysis_complete = False
        st.session_state.is_selected = False
        st.rerun()

    if resume_file:
        st.subheader("Yüklenen Özgeçmiş")
        col1, col2 = st.columns([4, 1])
        
        with col1:
            import tempfile, os
            with tempfile.NamedTemporaryFile(delete=False, suffix='.pdf') as tmp_file:
                tmp_file.write(resume_file.read())
                tmp_file_path = tmp_file.name
            resume_file.seek(0)
            try: pdf_viewer(tmp_file_path)
            finally: os.unlink(tmp_file_path)
        
        with col2:
            st.download_button(label="📥 İndir", data=resume_file, file_name=resume_file.name, mime="application/pdf")
        # Özgeçmiş metnini işle
        if not st.session_state.resume_text:
            with st.spinner("Özgeçmişiniz işleniyor..."):
                resume_text = extract_text_from_pdf(resume_file)
                if resume_text:
                    st.session_state.resume_text = resume_text
                    st.success("Özgeçmiş başarıyla işlendi!")
                else:
                    st.error("PDF işlenemedi. Lütfen tekrar deneyin.")

    # Oturum durumuyla e-posta girişi
    email = st.text_input(
        "Adayın e-posta adresi",
        value=st.session_state.candidate_email,
        key="email_input"
    )
    st.session_state.candidate_email = email

    # Analiz ve sonraki adımlar
    if st.session_state.resume_text and email and not st.session_state.analysis_complete:
        if st.button("Özgeçmişi Analiz Et"):
            with st.spinner("Özgeçmişiniz analiz ediliyor..."):
                resume_analyzer = create_resume_analyzer()
                email_agent = create_email_agent()  # E-posta ajanını burada oluştur
                
                if resume_analyzer and email_agent:
                    print("DEBUG: Özgeçmiş analizi başlıyor")
                    is_selected, feedback = analyze_resume(
                        st.session_state.resume_text,
                        role,
                        resume_analyzer
                    )
                    print(f"DEBUG: Analiz tamamlandı - Seçildi: {is_selected}, Geri Bildirim: {feedback}")

                    if is_selected:
                        st.success("Tebrikler! Becerileriniz gereksinimlerimizle eşleşiyor.")
                        st.session_state.analysis_complete = True
                        st.session_state.is_selected = True
                        st.rerun()
                    else:
                        st.warning("Maalesef, becerileriniz gereksinimlerimizle eşleşmiyor.")
                        st.write(f"Geri Bildirim: {feedback}")
                        
                        # Red e-postası gönder
                        with st.spinner("Geri bildirim e-postası gönderiliyor..."):
                            try:
                                send_rejection_email(
                                    email_agent=email_agent,
                                    to_email=email,
                                    role=role,
                                    feedback=feedback
                                )
                                st.info("Size detaylı geri bildirim içeren bir e-posta gönderdik.")
                            except Exception as e:
                                logger.error(f"Red e-postası gönderilirken hata oluştu: {e}")
                                st.error("Geri bildirim e-postası gönderilemedi. Lütfen tekrar deneyin.")

    if st.session_state.get('analysis_complete') and st.session_state.get('is_selected', False):
        st.success("Tebrikler! Becerileriniz gereksinimlerimizle eşleşiyor.")
        st.info("Mülakat sürecine devam etmek için 'Başvuruya Devam Et' düğmesine tıklayın.")
        
        if st.button("Başvuruya Devam Et", key="proceed_button"):
            print("DEBUG: Devam düğmesine tıklandı")  # Debug
            with st.spinner("🔄 Başvurunuz işleniyor..."):
                try:
                    print("DEBUG: E-posta ajanı oluşturuluyor")  # Debug
                    email_agent = create_email_agent()
                    print(f"DEBUG: E-posta ajanı oluşturuldu: {email_agent}")  # Debug
                    
                    print("DEBUG: Planlayıcı ajanı oluşturuluyor")  # Debug
                    scheduler_agent = create_scheduler_agent()
                    print(f"DEBUG: Planlayıcı ajanı oluşturuldu: {scheduler_agent}")  # Debug

                    # 3. Seçim e-postası gönder
                    with st.status("📧 Onay e-postası gönderiliyor...", expanded=True) as status:
                        print(f"DEBUG: {st.session_state.candidate_email} adresine e-posta gönderme denemesi")  # Debug
                        send_selection_email(
                            email_agent,
                            st.session_state.candidate_email,
                            role
                        )
                        print("DEBUG: E-posta başarıyla gönderildi")  # Debug
                        status.update(label="✅ Onay e-postası gönderildi!")

                    # 4. Mülakat planla
                    with st.status("📅 Mülakat planlanıyor...", expanded=True) as status:
                        print("DEBUG: Mülakat planlama denemesi")  # Debug
                        schedule_interview(
                            scheduler_agent,
                            st.session_state.candidate_email,
                            email_agent,
                            role
                        )
                        print("DEBUG: Mülakat başarıyla planlandı")  # Debug
                        status.update(label="✅ Mülakat planlandı!")

                    print("DEBUG: Tüm işlemler başarıyla tamamlandı")  # Debug
                    st.success("""
                        🎉 Başvuru Başarıyla İşlendi!
                        
                        Lütfen e-postanızı kontrol edin:
                        1. Seçim onayı ✅
                        2. Zoom bağlantılı mülakat detayları 🔗
                        
                        Sonraki adımlar:
                        1. Rol gereksinimlerini gözden geçirin
                        2. Teknik mülakatınıza hazırlanın
                        3. Mülakata 5 dakika erken katılın
                    """)

                except Exception as e:
                    print(f"DEBUG: Hata oluştu: {str(e)}")  # Debug
                    print(f"DEBUG: Hata türü: {type(e)}")  # Debug
                    import traceback
                    print(f"DEBUG: Tam izleme: {traceback.format_exc()}")  # Debug
                    st.error(f"Bir hata oluştu: {str(e)}")
                    st.error("Lütfen tekrar deneyin veya destek ile iletişime geçin.")

    # Sıfırlama düğmesi
    if st.sidebar.button("Başvuruyu Sıfırla"):
        for key in st.session_state.keys():
            if key != 'openai_api_key':
                del st.session_state[key]
        st.rerun()

if __name__ == "__main__":
    main()