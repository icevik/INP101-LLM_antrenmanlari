import streamlit as st
from agno.agent import Agent
from agno.models.google import Gemini

st.set_page_config(
    page_title="AI Sağlık & Fitness Planlayıcı",
    page_icon="🏋️‍♂️",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
    <style>
    .main {
        padding: 2rem;
    }
    .stButton>button {
        width: 100%;
        border-radius: 5px;
        height: 3em;
    }
    .success-box {
        padding: 1rem;
        border-radius: 0.5rem;
        background-color: #f0fff4;
        border: 1px solid #9ae6b4;
    }
    .warning-box {
        padding: 1rem;
        border-radius: 0.5rem;
        background-color: #fffaf0;
        border: 1px solid #fbd38d;
    }
    div[data-testid="stExpander"] div[role="button"] p {
        font-size: 1.1rem;
        font-weight: 600;
    }
    </style>
""", unsafe_allow_html=True)

def display_dietary_plan(plan_content):
    with st.expander("📋 Kişiselleştirilmiş Beslenme Planınız", expanded=True):
        col1, col2 = st.columns([2, 1])
        
        with col1:
            st.markdown("### 🎯 Bu plan neden işe yarar")
            st.info(plan_content.get("why_this_plan_works", "Bilgi mevcut değil"))
            st.markdown("### 🍽️ Öğün Planı")
            st.write(plan_content.get("meal_plan", "Plan mevcut değil"))
        
        with col2:
            st.markdown("### ⚠️ Önemli Hususlar")
            considerations = plan_content.get("important_considerations", "").split('\n')
            for consideration in considerations:
                if consideration.strip():
                    st.warning(consideration)

def display_fitness_plan(plan_content):
    with st.expander("💪 Kişiselleştirilmiş Fitness Planınız", expanded=True):
        col1, col2 = st.columns([2, 1])
        
        with col1:
            st.markdown("### 🎯 Hedefler")
            st.success(plan_content.get("goals", "Hedefler belirtilmemiş"))
            st.markdown("### 🏋️‍♂️ Egzersiz Rutini")
            st.write(plan_content.get("routine", "Rutin mevcut değil"))
        
        with col2:
            st.markdown("### 💡 Uzman İpuçları")
            tips = plan_content.get("tips", "").split('\n')
            for tip in tips:
                if tip.strip():
                    st.info(tip)

def main():
    if 'dietary_plan' not in st.session_state:
        st.session_state.dietary_plan = {}
        st.session_state.fitness_plan = {}
        st.session_state.qa_pairs = []
        st.session_state.plans_generated = False

    st.title("🏋️‍♂️ AI Sağlık & Fitness Planlayıcı")
    st.markdown("""
        <div style='background-color: #00008B; padding: 1rem; border-radius: 0.5rem; margin-bottom: 2rem;'>
        Hedeflerinize ve tercihlerinize göre kişiselleştirilmiş beslenme ve fitness planları alın.
        Yapay zeka destekli sistemimiz, sizin için mükemmel planı oluşturmak üzere benzersiz profilinizi dikkate alır.
        </div>
    """, unsafe_allow_html=True)

    with st.sidebar:
        st.header("🔑 API Yapılandırması")
        gemini_api_key = st.text_input(
            "Gemini API Anahtarı",
            type="password",
            help="Hizmete erişmek için Gemini API anahtarınızı girin"
        )
        
        if not gemini_api_key:
            st.warning("⚠️ Lütfen devam etmek için Gemini API Anahtarınızı girin")
            st.markdown("[API anahtarınızı buradan alın](https://aistudio.google.com/apikey)")
            return
        
        st.success("API Anahtarı kabul edildi!")

    if gemini_api_key:
        try:
            gemini_model = Gemini(id="gemini-2.5-flash-preview-05-20", api_key=gemini_api_key)
        except Exception as e:
            st.error(f"❌ Gemini modeli başlatılırken hata oluştu: {e}")
            return

        st.header("👤 Profiliniz")
        
        col1, col2 = st.columns(2)
        
        with col1:
            age = st.number_input("Yaş", min_value=10, max_value=100, step=1, help="Yaşınızı girin")
            height = st.number_input("Boy (cm)", min_value=100.0, max_value=250.0, step=0.1)
            activity_level = st.selectbox(
                "Aktivite Seviyesi",
                options=["Hareketsiz", "Az Aktif", "Orta Aktif", "Çok Aktif", "Aşırı Aktif"],
                help="Tipik aktivite seviyenizi seçin"
            )
            dietary_preferences = st.selectbox(
                "Beslenme Tercihleri",
                options=["Vejetaryen", "Keto", "Glutensiz", "Düşük Karbonhidrat", "Süt Ürünleri Yok"],
                help="Beslenme tercihinizi seçin"
            )

        with col2:
            weight = st.number_input("Kilo (kg)", min_value=20.0, max_value=300.0, step=0.1)
            sex = st.selectbox("Cinsiyet", options=["Erkek", "Kadın", "Diğer"])
            fitness_goals = st.selectbox(
                "Fitness Hedefleri",
                options=["Kilo Vermek", "Kas Kazanmak", "Dayanıklılık", "Formda Kalmak", "Güç Antrenmanı"],
                help="Ne elde etmek istiyorsunuz?"
            )

        if st.button("🎯 Kişiselleştirilmiş Planımı Oluştur", use_container_width=True):
            with st.spinner("Mükemmel sağlık ve fitness rutininiz oluşturuluyor..."):
                try:
                    dietary_agent = Agent(
                        name="Beslenme Uzmanı",
                        role="Kişiselleştirilmiş beslenme önerileri sunar",
                        model=gemini_model,
                        instructions=[
                            "Kullanıcının girdilerini, beslenme kısıtlamalarını ve tercihlerini dikkate alın.",
                            "Kahvaltı, öğle yemeği, akşam yemeği ve atıştırmalıkları içeren günlük detaylı bir öğün planı önerin.",
                            "Planın kullanıcının hedeflerine neden uygun olduğuna dair kısa bir açıklama yapın.",
                            "Önerilerin netliğine, tutarlılığına ve kalitesine odaklanın.",
                        ]
                    )

                    fitness_agent = Agent(
                        name="Fitness Uzmanı",
                        role="Kişiselleştirilmiş fitness önerileri sunar",
                        model=gemini_model,
                        instructions=[
                            "Kullanıcının hedeflerine uygun egzersizler önerin.",
                            "Isınma, ana antrenman ve soğuma egzersizlerini dahil edin.",
                            "Her önerilen egzersizin faydalarını açıklayın.",
                            "Planın uygulanabilir ve detaylı olduğundan emin olun.",
                        ]
                    )

                    user_profile = f"""
                    Yaş: {age}
                    Kilo: {weight}kg
                    Boy: {height}cm
                    Cinsiyet: {sex}
                    Aktivite Seviyesi: {activity_level}
                    Beslenme Tercihleri: {dietary_preferences}
                    Fitness Hedefleri: {fitness_goals}
                    """

                    dietary_plan_response = dietary_agent.run(user_profile)
                    dietary_plan = {
                        "why_this_plan_works": "Yüksek Protein, Sağlıklı Yağlar, Orta Karbonhidrat ve Kalori Dengesi",
                        "meal_plan": dietary_plan_response.content,
                        "important_considerations": """
                        - Hidrasyon: Gün boyunca bol su için
                        - Elektrolitler: Sodyum, potasyum ve magnezyum seviyelerini takip edin
                        - Lif: Sebze ve meyvelerden yeterli alım sağlayın
                        - Vücudunuzu dinleyin: Porsiyon boyutlarını gerektiği gibi ayarlayın
                        """
                    }

                    fitness_plan_response = fitness_agent.run(user_profile)
                    fitness_plan = {
                        "goals": "Güç kazanmak, dayanıklılığı artırmak ve genel fitness seviyesini korumak",
                        "routine": fitness_plan_response.content,
                        "tips": """
                        - İlerlemenizi düzenli olarak takip edin
                        - Antrenmanlar arasında yeterli dinlenme sağlayın
                        - Doğru form üzerine odaklanın
                        - Rutininize sadık kalın
                        """
                    }

                    st.session_state.dietary_plan = dietary_plan
                    st.session_state.fitness_plan = fitness_plan
                    st.session_state.plans_generated = True
                    st.session_state.qa_pairs = []

                    display_dietary_plan(dietary_plan)
                    display_fitness_plan(fitness_plan)

                except Exception as e:
                    st.error(f"❌ Bir hata oluştu: {e}")

        if st.session_state.plans_generated:
            st.header("❓ Planınız hakkında sorularınız mı var?")
            question_input = st.text_input("Ne öğrenmek istersiniz?")

            if st.button("Cevap Al"):
                if question_input:
                    with st.spinner("Sizin için en iyi cevabı buluyorum..."):
                        dietary_plan = st.session_state.dietary_plan
                        fitness_plan = st.session_state.fitness_plan

                        context = f"Beslenme Planı: {dietary_plan.get('meal_plan', '')}\n\nFitness Planı: {fitness_plan.get('routine', '')}"
                        full_context = f"{context}\nKullanıcı Sorusu: {question_input}"

                        try:
                            agent = Agent(model=gemini_model, show_tool_calls=True, markdown=True)
                            run_response = agent.run(full_context)

                            if hasattr(run_response, 'content'):
                                answer = run_response.content
                            else:
                                answer = "Üzgünüm, şu anda bir yanıt oluşturamadım."

                            st.session_state.qa_pairs.append((question_input, answer))
                        except Exception as e:
                            st.error(f"❌ Cevap alınırken bir hata oluştu: {e}")

            if st.session_state.qa_pairs:
                st.header("💬 Soru-Cevap Geçmişi")
                for question, answer in st.session_state.qa_pairs:
                    st.markdown(f"**S:** {question}")
                    st.markdown(f"**C:** {answer}")

if __name__ == "__main__":
    main()