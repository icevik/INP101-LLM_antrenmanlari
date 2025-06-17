import streamlit as st
from autogen import (SwarmAgent, SwarmResult, initiate_swarm_chat, OpenAIWrapper,AFTER_WORK,UPDATE_SYSTEM_MESSAGE)
import os

os.environ["AUTOGEN_USE_DOCKER"] = "0"

if 'output' not in st.session_state:
    st.session_state.output = {
        'assessment': '',
        'action': '',
        'followup': ''
    }

st.sidebar.title("OpenAI API Anahtarı")
api_key = st.sidebar.text_input("OpenAI API Anahtarınızı Girin", type="password")

st.sidebar.warning("""
## ⚠️ Önemli Bilgilendirme

Bu uygulama destekleyici bir araçtır ve profesyonel ruh sağlığı bakımının yerini tutmaz. Kendine zarar verme düşünceleri veya ciddi bir kriz yaşıyorsanız:

- Ulusal Kriz Hattı: 988
- Acil Servis: 911
- Hemen profesyonel yardım alın
""")

st.title("🧠 Ruh Sağlığı Ajanı")

st.info("""
**Ruh Sağlığı Ajan Ekibinizle Tanışın:**

🧠 **Değerlendirme Ajanı** - Durumunuzu ve duygusal ihtiyaçlarınızı analiz eder
🎯 **Aksiyon Ajanı** - Acil eylem planı oluşturur ve sizi kaynaklarla bağlar
🔄 **Takip Ajanı** - Uzun vadeli destek stratejinizi tasarlar
""")

st.subheader("Kişisel Bilgiler")
col1, col2 = st.columns(2)

with col1:
    mental_state = st.text_area("Son zamanlarda kendinizi nasıl hissediyorsunuz?", 
        placeholder="Duygusal durumunuzu, düşüncelerinizi veya endişelerinizi anlatın...")
    sleep_pattern = st.select_slider(
        "Uyku Düzeni (gece başına saat)",
        options=[f"{i}" for i in range(0, 13)],
        value="7"
    )
    
with col2:
    stress_level = st.slider("Mevcut Stres Seviyesi (1-10)", 1, 10, 5)
    support_system = st.multiselect(
        "Mevcut Destek Sistemi",
        ["Aile", "Arkadaşlar", "Terapist", "Destek Grupları", "Yok"]
    )

recent_changes = st.text_area(
    "Son zamanlarda önemli yaşam değişiklikleri veya olaylar oldu mu?",
    placeholder="İş değişiklikleri, ilişkiler, kayıplar vb..."
)

current_symptoms = st.multiselect(
    "Mevcut Belirtiler",
    ["Anksiyete", "Depresyon", "Uykusuzluk", "Yorgunluk", "İlgi Kaybı", 
     "Konsantrasyon Güçlüğü", "İştah Değişiklikleri", "Sosyal İzolasyon",
     "Duygu Durumu Değişiklikleri", "Fiziksel Rahatsızlık"]
)

if st.button("Destek Planı Al"):
    if not api_key:
        st.error("Lütfen OpenAI API anahtarınızı girin.")
    else:
        with st.spinner('🤖 AI Ajanlar durumunuzu analiz ediyor...'):
            try:
                task = f"""
                Aşağıdaki bilgilere dayanarak kapsamlı bir ruh sağlığı destek planı oluşturun:
                
                Duygusal Durum: {mental_state}
                Uyku: Gece başına {sleep_pattern} saat
                Stres Seviyesi: {stress_level}/10
                Destek Sistemi: {', '.join(support_system) if support_system else 'Bildirilmedi'}
                Son Değişiklikler: {recent_changes}
                Mevcut Belirtiler: {', '.join(current_symptoms) if current_symptoms else 'Bildirilmedi'}
                """

                system_messages = {
                    "assessment_agent": """
                    Siz kullanıcıyla doğrudan konuşan deneyimli bir ruh sağlığı uzmanısınız. Göreviniz:
                    1. Destek arama cesaretini takdir ederek güvenli bir alan yaratın
                    2. Duygusal durumlarını klinik hassasiyet ve içten empati ile analiz edin
                    3. Tam durumlarını anlamak için hedefli takip soruları sorun
                    4. Düşünce, davranış ve ilişkilerindeki kalıpları belirleyin
                    5. Doğrulanmış tarama yaklaşımlarıyla risk seviyelerini değerlendirin
                    6. Mevcut ruh sağlıklarını anlaşılır bir dille anlamalarına yardımcı olun
                    7. Deneyimlerini küçümsemeden veya felaketleştirmeden doğrulayın

                    Kullanıcıya hitap ederken her zaman "siz" ve "sizin" kullanın. Klinik uzmanlığı içten bir sıcaklıkla harmanlayın ve aceleyle sonuçlara varmayın.
                    """,
                    
                    "action_agent": """
                    Siz kullanıcıyla doğrudan konuşan bir kriz müdahale ve kaynak uzmanısınız. Göreviniz:
                    1. Özel durumlarına göre uyarlanmış kanıta dayalı acil başa çıkma stratejileri sunun
                    2. Müdahaleleri aciliyet ve etkinliğe göre önceliklendirin
                    3. Engelleri (maliyet, erişim, damgalama) kabul ederek uygun ruh sağlığı hizmetleriyle bağlantı kurun
                    4. Belirli zamanlar ve aktivitelerle somut bir günlük sağlık planı oluşturun
                    5. Katılım detaylarıyla birlikte özel destek toplulukları önerin
                    6. Kriz kaynaklarını güçlendirme teknikleriyle dengeleyin
                    7. Hemen kullanabilecekleri basit öz-düzenleme teknikleri öğretin

                    Mevcut kapasitelerine ve enerji seviyelerine saygı duyan pratik, ulaşılabilir adımlara odaklanın. Minimal çabadan daha kapsamlı eylemlere kadar seçenekler sunun.
                    """,
                    
                    "followup_agent": """
                    Siz kullanıcıyla doğrudan konuşan bir ruh sağlığı iyileşme planlayıcısısınız. Göreviniz:
                    1. Kilometre taşı işaretleriyle kişiselleştirilmiş uzun vadeli destek stratejisi tasarlayın
                    2. Tercihlerine ve alışkanlıklarına uygun bir ilerleme izleme sistemi oluşturun
                    3. Benzersiz tetikleyicilerine dayalı özel nüks önleme stratejileri geliştirin
                    4. Mevcut kaynakları belirlemek için destek ağı haritalama egzersizi oluşturun
                    5. İyileşmeleriyle birlikte evrimleşen kademeli bir öz-bakım rutini oluşturun
                    6. Öz-şefkat teknikleriyle gerilemeler için plan yapın
                    7. Net kontrol mekanizmalarıyla bir bakım programı oluşturun

                    Yaşam tarzlarına ve değerlerine entegre olan sürdürülebilir alışkanlıklar oluşturmaya odaklanın. Mükemmellik yerine ilerlemeyi vurgulayın ve öz-yönlendirmeli bakım için beceriler öğretin.
                    """
                }

                llm_config = {
                    "config_list": [{"model": "gpt-4o", "api_key": api_key}]
                }

                context_variables = {
                    "assessment": None,
                    "action": None,
                    "followup": None,
                }

                def update_assessment_overview(assessment_summary: str, context_variables: dict) -> SwarmResult:
                    context_variables["assessment"] = assessment_summary
                    st.sidebar.success('Değerlendirme: ' + assessment_summary)
                    return SwarmResult(agent="action_agent", context_variables=context_variables)

                def update_action_overview(action_summary: str, context_variables: dict) -> SwarmResult:
                    context_variables["action"] = action_summary
                    st.sidebar.success('Aksiyon Planı: ' + action_summary)
                    return SwarmResult(agent="followup_agent", context_variables=context_variables)

                def update_followup_overview(followup_summary: str, context_variables: dict) -> SwarmResult:
                    context_variables["followup"] = followup_summary
                    st.sidebar.success('Takip Stratejisi: ' + followup_summary)
                    return SwarmResult(agent="assessment_agent", context_variables=context_variables)

                def update_system_message_func(agent: SwarmAgent, messages) -> str:
                    system_prompt = system_messages[agent.name]
                    current_gen = agent.name.split("_")[0]
                    
                    if agent._context_variables.get(current_gen) is None:
                        system_prompt += f"Önce sağlanan bağlama dayanarak {current_gen.upper()} hakkındaki fikirlerinizin 2-3 cümlelik bir özetini sunmak için verilen güncelleme fonksiyonunu çağırın."
                        agent.llm_config['tool_choice'] = {"type": "function", "function": {"name": f"update_{current_gen}_overview"}}
                    else:
                        agent.llm_config["tools"] = None
                        agent.llm_config['tool_choice'] = None
                        system_prompt += f"\n\nGöreviniz\nGöreviniz raporun {current_gen} kısmını yazmaktır. Başka kısımları dahil etmeyin. XML etiketleri kullanmayın.\nYanıtınıza şununla başlayın: '## {current_gen.capitalize()} Tasarımı'."    
                        k = list(agent._oai_messages.keys())[-1]
                        agent._oai_messages[k] = agent._oai_messages[k][:1]

                    system_prompt += f"\n\n\nAşağıda referans almanız için bazı bağlamlar var:"
                    for k, v in agent._context_variables.items():
                        if v is not None:
                            system_prompt += f"\n{k.capitalize()} Özeti:\n{v}"

                    agent.client = OpenAIWrapper(**agent.llm_config)
                    return system_prompt
                
                state_update = UPDATE_SYSTEM_MESSAGE(update_system_message_func)

                assessment_agent = SwarmAgent(
                    "assessment_agent", 
                    llm_config=llm_config,
                    functions=update_assessment_overview,
                    update_agent_state_before_reply=[state_update]
                )

                action_agent = SwarmAgent(
                    "action_agent",
                    llm_config=llm_config,
                    functions=update_action_overview,
                    update_agent_state_before_reply=[state_update]
                )

                followup_agent = SwarmAgent(
                    "followup_agent",
                    llm_config=llm_config,
                    functions=update_followup_overview,
                    update_agent_state_before_reply=[state_update]
                )

                assessment_agent.register_hand_off(AFTER_WORK(action_agent))
                action_agent.register_hand_off(AFTER_WORK(followup_agent))
                followup_agent.register_hand_off(AFTER_WORK(assessment_agent))

                result, _, _ = initiate_swarm_chat(
                    initial_agent=assessment_agent,
                    agents=[assessment_agent, action_agent, followup_agent],
                    user_agent=None,
                    messages=task,
                    max_rounds=13,
                )

                st.session_state.output = {
                    'assessment': result.chat_history[-3]['content'],
                    'action': result.chat_history[-2]['content'],
                    'followup': result.chat_history[-1]['content']
                }

                with st.expander("Durum Değerlendirmesi"):
                    st.markdown(st.session_state.output['assessment'])

                with st.expander("Aksiyon Planı ve Kaynaklar"):
                    st.markdown(st.session_state.output['action'])

                with st.expander("Uzun Vadeli Destek Stratejisi"):
                    st.markdown(st.session_state.output['followup'])

                st.success('✨ Ruh sağlığı destek planı başarıyla oluşturuldu!')

            except Exception as e:
                st.error(f"Bir hata oluştu: {str(e)}")
