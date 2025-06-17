import json
import tempfile
import csv
import streamlit as st
import pandas as pd
from agno.models.openai import OpenAIChat
from phi.agent.duckdb import DuckDbAgent
from agno.tools.pandas import PandasTools
import re

# Yüklenen dosyayı ön işleme ve kaydetme fonksiyonu
def preprocess_and_save(file):
    try:
        # Yüklenen dosyayı DataFrame'e oku
        if file.name.endswith('.csv'):
            df = pd.read_csv(file, encoding='utf-8', na_values=['NA', 'N/A', 'missing'])
        elif file.name.endswith('.xlsx'):
            df = pd.read_excel(file, na_values=['NA', 'N/A', 'missing'])
        else:
            st.error("Desteklenmeyen dosya formatı. Lütfen CSV veya Excel dosyası yükleyin.")
            return None, None, None
        
        # String sütunların düzgün tırnak içinde olduğundan emin ol
        for col in df.select_dtypes(include=['object']):
            df[col] = df[col].astype(str).replace({r'"': '""'}, regex=True)
        
        # Tarih ve sayısal sütunları ayrıştır
        for col in df.columns:
            if 'date' in col.lower():
                df[col] = pd.to_datetime(df[col], errors='coerce')
            elif df[col].dtype == 'object':
                try:
                    df[col] = pd.to_numeric(df[col])
                except (ValueError, TypeError):
                    # Dönüşüm başarısız olursa olduğu gibi bırak
                    pass
        
        # Ön işlenmiş veriyi kaydetmek için geçici dosya oluştur
        with tempfile.NamedTemporaryFile(delete=False, suffix=".csv") as temp_file:
            temp_path = temp_file.name
            # DataFrame'i geçici CSV dosyasına string alanları tırnak içinde olacak şekilde kaydet
            df.to_csv(temp_path, index=False, quoting=csv.QUOTE_ALL)
        
        return temp_path, df.columns.tolist(), df  # DataFrame'i de döndür
    except Exception as e:
        st.error(f"Dosya işlenirken hata oluştu: {e}")
        return None, None, None

# Streamlit uygulaması
st.title("📊 Veri Analiz Ajanı")

# API anahtarları için kenar çubuğu
with st.sidebar:
    st.header("API Anahtarları")
    openai_key = st.text_input("OpenAI API anahtarınızı girin:", type="password")
    if openai_key:
        st.session_state.openai_key = openai_key
        st.success("API anahtarı kaydedildi!")
    else:
        st.warning("Lütfen devam etmek için OpenAI API anahtarınızı girin.")

# Dosya yükleme widget'ı
uploaded_file = st.file_uploader("CSV veya Excel dosyası yükleyin", type=["csv", "xlsx"])

if uploaded_file is not None and "openai_key" in st.session_state:
    # Yüklenen dosyayı ön işle ve kaydet
    temp_path, columns, df = preprocess_and_save(uploaded_file)
    
    if temp_path and columns and df is not None:
        # Yüklenen veriyi tablo olarak göster
        st.write("Yüklenen Veri:")
        st.dataframe(df)  # Etkileşimli tablo için st.dataframe kullan
        
        # Yüklenen verinin sütunlarını göster
        st.write("Yüklenen sütunlar:", columns)
        
        # Geçici dosya yolu ile anlamsal modeli yapılandır
        semantic_model = {
            "tables": [
                {
                    "name": "uploaded_data",
                    "description": "Yüklenen veri setini içerir.",
                    "path": temp_path,
                }
            ]
        }
        
        # SQL sorgu oluşturma için DuckDbAgent'ı başlat
        duckdb_agent = DuckDbAgent(
            model=OpenAIChat(model="gpt-4", api_key=st.session_state.openai_key),
            semantic_model=json.dumps(semantic_model),
            tools=[PandasTools()],
            markdown=True,
            add_history_to_messages=False,  # Sohbet geçmişini devre dışı bırak
            followups=False,  # Takip sorgularını devre dışı bırak
            read_tool_call_history=False,  # Araç çağrı geçmişini okumayı devre dışı bırak
            system_prompt="Sen bir uzman veri analistisin. Kullanıcının sorgusunu çözmek için SQL sorguları oluştur. Sadece SQL sorgusunu ```sql ``` içinde döndür ve son cevabı ver.",
        )
        
        # Oturum durumunda kod depolamayı başlat
        if "generated_code" not in st.session_state:
            st.session_state.generated_code = None
        
        # Ana sorgu giriş widget'ı
        user_query = st.text_area("Veri hakkında bir sorgu sorun:")
        
        # Terminal çıktısı hakkında bilgi mesajı ekle
        st.info("💡 Ajanın yanıtının daha net çıktısı için terminalinizi kontrol edin")
        
        if st.button("Sorguyu Gönder"):
            if user_query.strip() == "":
                st.warning("Lütfen bir sorgu girin.")
            else:
                try:
                    # İşlenirken yükleme döndürücüsünü göster
                    with st.spinner('Sorgunuz işleniyor...'):
                        # DuckDbAgent'tan yanıtı al
               
                        response1 = duckdb_agent.run(user_query)

                        # RunResponse nesnesinden içeriği çıkar
                        if hasattr(response1, 'content'):
                            response_content = response1.content
                        else:
                            response_content = str(response1)
                        response = duckdb_agent.print_response(
                        user_query,
                        stream=True,
                        )

                    # Yanıtı Streamlit'te göster
                    st.markdown(response_content)
                
                    
                except Exception as e:
                    st.error(f"DuckDbAgent'tan yanıt oluşturulurken hata oluştu: {e}")
                    st.error("Lütfen sorgunuzu yeniden ifade edin veya veri formatının doğru olduğunu kontrol edin.")