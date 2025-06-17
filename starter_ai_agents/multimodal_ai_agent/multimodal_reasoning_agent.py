import streamlit as st
from agno.agent import Agent
from agno.models.google import Gemini
import tempfile
import os

def main():
    # Akıl yürütme ajanını ayarla
    agent = Agent(
        model=Gemini(id="gemini-2.0-flash-thinking-exp-1219"), 
        markdown=True
    )

    # Streamlit uygulama başlığı
    st.title("Çok Modlu Akıl Yürütme Yapay Zeka Ajanı 🧠")

    # Talimat
    st.write(
        "Bir görsel yükleyin ve Yapay Zeka Ajanı için akıl yürütme tabanlı bir görev belirleyin. "
        "Yapay Zeka Ajanı görseli analiz edecek ve girdinize göre yanıt verecektir."
    )

    # Görsel yükleyici
    uploaded_file = st.file_uploader("Görsel Yükle", type=["jpg", "jpeg", "png"])

    if uploaded_file is not None:
        try:
            # Yüklenen dosyayı geçici dosyaya kaydet
            with tempfile.NamedTemporaryFile(delete=False, suffix='.jpg') as tmp_file:
                tmp_file.write(uploaded_file.getvalue())
                temp_path = tmp_file.name

            # Yüklenen görseli göster
            st.image(uploaded_file, caption="Yüklenen Görsel", use_container_width=True)

            # Dinamik görev için giriş
            task_input = st.text_area(
                "Yapay Zeka Ajanı için görevinizi/sorunuzu girin:"
            )

            # Görseli ve görevi işlemek için düğme
            if st.button("Görseli Analiz Et") and task_input:
                with st.spinner("Yapay Zeka düşünüyor... 🤖"):
                    try:
                        # Ajanı dinamik görev ve görsel yolu ile çağır
                        response = agent.run(task_input, images=[temp_path])
                        
                        # Modelden gelen yanıtı göster
                        st.markdown("### Yapay Zeka Yanıtı:")
                        st.markdown(response.content)
                    except Exception as e:
                        st.error(f"Analiz sırasında bir hata oluştu: {str(e)}")
                    finally:
                        # Geçici dosyayı temizle
                        if os.path.exists(temp_path):
                            os.unlink(temp_path)

        except Exception as e:
            st.error(f"Görsel işlenirken bir hata oluştu: {str(e)}")

if __name__ == "__main__":
    main()