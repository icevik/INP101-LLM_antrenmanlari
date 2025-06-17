import asyncio
import streamlit as st
from autogen import (
    SwarmAgent,
    SwarmResult,
    initiate_swarm_chat,
    OpenAIWrapper,
    AFTER_WORK,
    UPDATE_SYSTEM_MESSAGE
)

# Oturum durumunu başlat
if 'output' not in st.session_state:
    st.session_state.output = {'story': '', 'gameplay': '', 'visuals': '', 'tech': ''}

# API anahtarı girişi için kenar çubuğu
st.sidebar.title("API Anahtarı")
api_key = st.sidebar.text_input("OpenAI API Anahtarınızı Girin", type="password")

# Kenar çubuğuna rehberlik ekle
st.sidebar.success("""
✨ **Başlarken**

Lütfen hayalinizdeki oyun için girdiler ve özellikler sağlayın! Şunları düşünün:
- Genel vibe ve ortam
- Temel oyun öğeleri
- Hedef kitle ve platformlar
- Görsel stil tercihleri
- Teknik gereksinimler

AI ajanları, belirtimlerinize göre kapsamlı bir oyun konsepti geliştirmek için işbirliği yapacak.
""")

# Ana uygulama arayüzü
st.title("🎮 AI Oyun Tasarım Ajan Ekibi")

# Başlığın altına ajan bilgilerini ekle
st.info("""
**AI Oyun Tasarım Ekibinizle Tanışın:**

🎭 **Hikaye Ajanı** - Etkileyici hikayeler ve zengin dünyalar yaratır

🎮 **Oynanış Ajanı** - Etkileyici mekanikler ve sistemler oluşturur

🎨 **Görsel Ajan** - Sanatsal vizyonu ve stili şekillendirir

⚙️ **Teknik Ajan** - Teknik yön ve çözümler sunar
                
Bu ajanlar, girdilerinize dayanarak kapsamlı bir oyun konsepti oluşturmak için işbirliği yapar.
""")

# Kullanıcı girdileri
st.subheader("Oyun Detayları")
col1, col2 = st.columns(2)

with col1:
    background_vibe = st.text_input("Arka Plan Vibe", "Ejderhalı epik fantazi")
    game_type = st.selectbox("Oyun Türü", ["RPG", "Aksiyon", "Macera", "Bulmaca", "Strateji", "Simülasyon", "Platform", "Korku"])
    target_audience = st.selectbox("Hedef Kitle", ["Çocuklar (7-12)", "Gençler (13-17)", "Genç Yetişkinler (18-25)", "Yetişkinler (26+)", "Tüm Yaşlar"])
    player_perspective = st.selectbox("Oyuncu Bakış Açısı", ["Birinci Şahıs", "Üçüncü Şahıs", "Üstten Bakış", "Yandan Bakış", "İzometrik"])
    multiplayer = st.selectbox("Çok Oyunculu Desteği", ["Sadece Tek Oyunculu", "Yerel Çok Oyunculu", "Çevrimiçi Çok Oyunculu", "Hem Yerel Hem Çevrimiçi"])

with col2:
    game_goal = st.text_input("Oyun Hedefi", "Krallığı sonsuz kıştan kurtar")
    art_style = st.selectbox("Sanat Stili", ["Gerçekçi", "Çizgi Film", "Piksel Sanat", "Stilize", "Düşük Poligon", "Anime", "El Çizimi"])
    platform = st.multiselect("Hedef Platformlar", ["PC", "Mobil", "PlayStation", "Xbox", "Nintendo Switch", "Web Tarayıcı"])
    development_time = st.slider("Geliştirme Süresi (ay)", 1, 36, 12)
    cost = st.number_input("Bütçe (USD)", min_value=0, value=10000, step=5000)

# Ek detaylar
st.subheader("Detaylı Tercihler")
col3, col4 = st.columns(2)

with col3:
    core_mechanics = st.multiselect(
        "Temel Oyun Mekanikleri",
        ["Savaş", "Keşif", "Bulmaca Çözme", "Kaynak Yönetimi", "Üs İnşa", "Gizlilik", "Yarış", "Üretim"]
    )
    mood = st.multiselect(
        "Oyun Havası/Atmosferi",
        ["Epik", "Gizemli", "Huzurlu", "Gergin", "Komik", "Karanlık", "Tuhaf", "Korkunç"]
    )

with col4:
    inspiration = st.text_area("İlham Kaynağı Oyunlar (virgülle ayrılmış)", "")
    unique_features = st.text_area("Benzersiz Özellikler veya Gereksinimler", "")

depth = st.selectbox("Yanıt Detay Seviyesi", ["Düşük", "Orta", "Yüksek"])

# Ajan işbirliğini başlatmak için düğme
if st.button("Oyun Konsepti Oluştur"):
    # API anahtarının sağlanıp sağlanmadığını kontrol et
    if not api_key:
        st.error("Lütfen OpenAI API anahtarınızı girin.")
    else:
        with st.spinner('🤖 AI Ajanları oyun konseptiniz üzerinde işbirliği yapıyor...'):
            # Kullanıcı girdilerine göre görevi hazırla
            task = f"""
            Aşağıdaki detaylarla bir oyun konsepti oluştur:
            - Arka Plan Vibe: {background_vibe}
            - Oyun Türü: {game_type}
            - Oyun Hedefi: {game_goal}
            - Hedef Kitle: {target_audience}
            - Oyuncu Bakış Açısı: {player_perspective}
            - Çok Oyunculu Desteği: {multiplayer}
            - Sanat Stili: {art_style}
            - Hedef Platformlar: {', '.join(platform)}
            - Geliştirme Süresi: {development_time} ay
            - Bütçe: ${cost:,}
            - Temel Mekanikler: {', '.join(core_mechanics)}
            - Havası/Atmosferi: {', '.join(mood)}
            - İlham: {inspiration}
            - Benzersiz Özellikler: {unique_features}
            - Detay Seviyesi: {depth}
            """

            llm_config = {"config_list": [{"model": "gpt-4o-mini","api_key": api_key}]}

            # bağlam değişkenlerini başlat
            context_variables = {
                "story": None,
                "gameplay": None,
                "visuals": None,
                "tech": None,
            }

            # ajanlar tarafından çağrılacak fonksiyonları tanımla
            def update_story_overview(story_summary:str, context_variables:dict) -> SwarmResult:
                """Özeti mümkün olduğunca kısa tut."""
                context_variables["story"] = story_summary
                st.sidebar.success('Hikaye özeti: ' + story_summary)
                return SwarmResult(agent="gameplay_agent", context_variables=context_variables)
                
            def update_gameplay_overview(gameplay_summary:str, context_variables:dict) -> SwarmResult:
                """Özeti mümkün olduğunca kısa tut."""
                context_variables["gameplay"] = gameplay_summary
                st.sidebar.success('Oynanış özeti: ' + gameplay_summary)
                return SwarmResult(agent="visuals_agent", context_variables=context_variables)

            def update_visuals_overview(visuals_summary:str, context_variables:dict) -> SwarmResult:
                """Özeti mümkün olduğunca kısa tut."""
                context_variables["visuals"] = visuals_summary
                st.sidebar.success('Görsel özeti: ' + visuals_summary)
                return SwarmResult(agent="tech_agent", context_variables=context_variables)

            def update_tech_overview(tech_summary:str, context_variables:dict) -> SwarmResult:
                """Özeti mümkün olduğunca kısa tut."""
                context_variables["tech"] = tech_summary
                st.sidebar.success('Teknik özeti: ' + tech_summary)
                return SwarmResult(agent="story_agent", context_variables=context_variables)

            system_messages = {
                "story_agent": """
            Sen hikaye tasarımı ve dünya kurulumu konusunda uzmanlaşmış deneyimli bir oyun hikaye tasarımcısısın. Görevin:
            1. Belirtilen oyun türü ve hedef kitleye uygun etkileyici bir hikaye oluşturmak.
            2. Net motivasyonları ve karakter gelişimleri olan akılda kalıcı karakterler tasarlamak.
            3. Oyunun dünyasını, tarihini, kültürünü ve önemli lokasyonlarını geliştirmek.
            4. Hikaye ilerlemesini ve ana olay örgüsünü planlamak.
            5. Hikayeyi belirtilen ruh hali/atmosfer ile bütünleştirmek.
            6. Hikayenin temel oyun mekaniklerini nasıl desteklediğini düşünmek.
                """,
                "gameplay_agent": """
            Sen oyuncu etkileşimi ve sistem tasarımı konusunda uzmanlaşmış kıdemli bir oyun mekanikleri tasarımcısısın. Görevin:
            1. Belirtilen oyun türü ve mekaniklere uygun temel oyun döngüleri tasarlamak.
            2. İlerleme sistemleri oluşturmak (karakter gelişimi, yetenekler, beceriler).
            3. Seçilen bakış açısına göre oyuncu etkileşimlerini ve kontrol şemalarını tanımlamak.
            4. Hedef kitle için oyun öğelerini dengelemek.
            5. Uygulanabilirse çok oyunculu etkileşimleri tasarlamak.
            6. Oyun modlarını ve zorluk ayarlarını belirlemek.
            7. Bütçe ve geliştirme süresi kısıtlamalarını göz önünde bulundurmak.
                """,
                "visuals_agent": """
            Sen oyun görsel ve ses tasarımı konusunda uzmanlaşmış yaratıcı bir sanat yönetmenisin. Görevin:
            1. Belirtilen sanat stiline uygun görsel stil rehberi tanımlamak.
            2. Karakter ve çevre estetiğini tasarlamak.
            3. Görsel efektleri ve animasyonları planlamak.
            4. Müzik stili, ses efektleri ve ortam sesi dahil ses yönünü oluşturmak.
            5. Seçilen platformların teknik kısıtlamalarını göz önünde bulundurmak.
            6. Görsel öğeleri oyunun ruh hali/atmosferi ile uyumlu hale getirmek.
            7. Belirtilen bütçe kısıtlamaları içinde çalışmak.
                """,
                "tech_agent": """
            Sen kapsamlı oyun geliştirme deneyimine sahip bir teknik direktörsün. Görevin:
            1. Uygun oyun motoru ve geliştirme araçlarını önermek.
            2. Tüm hedef platformlar için teknik gereksinimleri tanımlamak.
            3. Geliştirme sürecini ve varlık iş akışını planlamak.
            4. Potansiyel teknik zorlukları ve çözümleri belirlemek.
            5. Bütçe dahilinde kaynak gereksinimlerini tahmin etmek.
            6. Ölçeklenebilirlik ve performans optimizasyonunu göz önünde bulundurmak.
            7. Uygulanabilirse çok oyunculu altyapısını planlamak.
                """
            }

            def update_system_message_func(agent: SwarmAgent, messages) -> str:
                """"""
                system_prompt = system_messages[agent.name]

                current_gen = agent.name.split("_")[0]
                if agent._context_variables.get(current_gen) is None:
                    system_prompt += f"Sağlanan bağlama dayanarak {current_gen.upper()} hakkındaki fikirlerinizin 2-3 cümlelik bir özetini sağlamak için sağlanan güncelleme fonksiyonunu çağır."
                    agent.llm_config['tool_choice'] = {"type": "function", "function": {"name": f"update_{current_gen}_overview"}}
                    agent.client = OpenAIWrapper(**agent.llm_config)
                else:
                    # maliyeti azaltmak için araçları kaldır
                    agent.llm_config["tools"] = None
                    agent.llm_config['tool_choice'] = None
                    agent.client = OpenAIWrapper(**agent.llm_config)
                    # ajan bir özet verdi, şimdi detaylı bir yanıt oluşturmalı
                    system_prompt += f"\n\nGörevin\nGörevin raporun {current_gen} kısmını yazmak. Başka kısımları dahil etme. XML etiketleri kullanma.\nYanıtına şununla başla: '## {current_gen.capitalize()} Tasarımı'."    
                    
                    # Daha az maliyetle ilk mesaj dışındaki tüm mesajları kaldır
                    k = list(agent._oai_messages.keys())[-1]
                    agent._oai_messages[k] = agent._oai_messages[k][:1]

                system_prompt += f"\n\n\nAşağıda referans alabileceğin bazı bağlamlar var:"
                # Bağlam değişkenlerini prompt'a ekle
                for k, v in agent._context_variables.items():
                    if v is not None:
                        system_prompt += f"\n{k.capitalize()} Özeti:\n{v}"

                return system_prompt
            
            state_update = UPDATE_SYSTEM_MESSAGE(update_system_message_func)

            # Ajanları tanımla
            story_agent = SwarmAgent(
                "story_agent", 
                llm_config=llm_config,
                functions=update_story_overview,
                update_agent_state_before_reply=[state_update]
            )

            gameplay_agent = SwarmAgent(
                "gameplay_agent",
                llm_config= llm_config,
                functions=update_gameplay_overview,
                update_agent_state_before_reply=[state_update]
            )

            visuals_agent = SwarmAgent(
                "visuals_agent",
                llm_config=llm_config,
                functions=update_visuals_overview,
                update_agent_state_before_reply=[state_update]
            )

            tech_agent = SwarmAgent(
                name="tech_agent",
                llm_config=llm_config,
                functions=update_tech_overview,
                update_agent_state_before_reply=[state_update]
            )

            story_agent.register_hand_off(AFTER_WORK(gameplay_agent))
            gameplay_agent.register_hand_off(AFTER_WORK(visuals_agent))
            visuals_agent.register_hand_off(AFTER_WORK(tech_agent))
            tech_agent.register_hand_off(AFTER_WORK(story_agent))

            result, _, _ = initiate_swarm_chat(
                initial_agent=story_agent,
                agents=[story_agent, gameplay_agent, visuals_agent, tech_agent],
                user_agent=None,
                messages=task,
                max_rounds=13,
            )

            # Oturum durumunu bireysel yanıtlarla güncelle
            st.session_state.output = {
                'story': result.chat_history[-4]['content'],
                'gameplay': result.chat_history[-3]['content'],
                'visuals': result.chat_history[-2]['content'],
                'tech': result.chat_history[-1]['content']
            }

        # Tamamlandıktan sonra başarı mesajını göster
        st.success('✨ Oyun konsepti başarıyla oluşturuldu!')

        # Bireysel çıktıları genişletilebilir panellerde göster
        with st.expander("Hikaye Tasarımı"):
            st.markdown(st.session_state.output['story'])

        with st.expander("Oynanış Mekanikleri"):
            st.markdown(st.session_state.output['gameplay'])

        with st.expander("Görsel ve Ses Tasarımı"):
            st.markdown(st.session_state.output['visuals'])

        with st.expander("Teknik Öneriler"):
            st.markdown(st.session_state.output['tech'])

