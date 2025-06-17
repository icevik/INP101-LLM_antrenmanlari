import streamlit as st
import sys
import os
import json
import pandas as pd

# Kök dizini import yoluna ekle
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from app.benchmark import benchmark_math_agent  # Bu import'u ekle
from data.load_gsm8k_data import load_jeebench_dataset
from rag.query_router import answer_math_question

st.set_page_config(page_title="Matematik Asistanı 🧮", layout="wide")
st.title("🧠 Matematik Öğretmeni Asistan Paneli")

tab1, tab2, tab3 = st.tabs(["📘 Soru Sor", "📁 Geri Bildirimleri Görüntüle", "📊 Kıyaslama Sonuçları"])

# ---------------- TAB 1: Soru Sor ---------------- #
with tab1:
    st.subheader("📘 Matematik Sorusu Sor")
    st.markdown("Aşağıya herhangi bir matematik sorusu yazın. Asistan adım adım açıklamaya çalışacaktır.")

    if "last_question" not in st.session_state:
        st.session_state["last_question"] = ""
    if "last_answer" not in st.session_state:
        st.session_state["last_answer"] = ""
    if "feedback_given" not in st.session_state:
        st.session_state["feedback_given"] = False

    user_question = st.text_input("Sorunuz:")

    if st.button("Cevabı Al"):
        if user_question:
            with st.spinner("Düşünüyor..."):
                answer = answer_math_question(user_question)
            st.session_state["last_question"] = user_question
            st.session_state["last_answer"] = answer
            st.session_state["feedback_given"] = False

    if st.session_state["last_answer"]:
        st.markdown("### ✅ Cevap:")
        st.success(st.session_state["last_answer"])

        if not st.session_state["feedback_given"]:
            st.markdown("### 🙋 Bu yardımcı oldu mu?")
            col1, col2 = st.columns(2)

            with col1:
                if st.button("👍 Evet"):
                    feedback = "positive"
                    st.session_state["feedback_given"] = True
            with col2:
                if st.button("👎 Hayır"):
                    feedback = "negative"
                    st.session_state["feedback_given"] = True

            if st.session_state["feedback_given"]:
                log_entry = {
                    "question": st.session_state["last_question"],
                    "answer": st.session_state["last_answer"],
                    "feedback": feedback
                }

                try:
                    os.makedirs("logs", exist_ok=True)
                    log_file = "logs/feedback_log.json"

                    if os.path.exists(log_file):
                        with open(log_file, "r") as f:
                            existing_logs = json.load(f)
                    else:
                        existing_logs = []

                    existing_logs.append(log_entry)

                    with open(log_file, "w") as f:
                        json.dump(existing_logs, f, indent=2)

                    st.success(f"✅ Geri bildirim '{feedback}' olarak kaydedildi")
                    st.write("📝 Log kaydı:", log_entry)
                except Exception as e:
                    st.error(f"⚠️ Geri bildirim kaydedilirken hata oluştu: {e}")

# ---------------- TAB 2: Geri Bildirimleri Görüntüle ---------------- #
with tab2:
    st.subheader("📁 Toplanan Geri Bildirimleri Görüntüle")
    try:
        with open("logs/feedback_log.json", "r") as f:
            feedback_logs = json.load(f)
        st.success("Geri bildirim günlüğü yüklendi.")
        st.dataframe(pd.DataFrame(feedback_logs))
    except Exception as e:
        st.warning("Geri bildirim günlüğü bulunamadı veya yüklenirken hata oluştu.")
        st.text(str(e))

# ---------------- TAB 3: Kıyaslama Sonuçları ---------------- #

with tab3:
    st.subheader("📊 Kıyaslama Doğruluk Raporu")

    total_math = len(load_jeebench_dataset())

    st.caption(f"📘 {total_math} matematik sorusundan kıyaslama yapılıyor")

    num_questions = st.slider("Kıyaslama için matematik sorusu sayısını seçin", min_value=3, max_value=total_math, value=10)

    if st.button("▶️ Kıyaslamayı Şimdi Çalıştır"):
        with st.spinner(f"{num_questions} matematik sorusu kıyaslanıyor..."):
            df_result, accuracy = benchmark_math_agent(limit=num_questions)

            # Sonucu kaydet
            os.makedirs("benchmark", exist_ok=True)
            result_path = f"benchmark/results_math_{num_questions}.csv"
            df_result.to_csv(result_path, index=False)

            # Sonucu göster
            st.success(f"✅ Tamamlandı! Doğruluk: {accuracy:.2f}%")
            st.metric("Doğruluk", f"{accuracy:.2f}%")
            st.dataframe(df_result)
            st.download_button("Sonuçları İndir", data=df_result.to_csv(index=False), file_name=result_path, mime="text/csv")