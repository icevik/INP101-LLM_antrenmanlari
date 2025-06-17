import os
import json
import re
import sys
import io
import contextlib
import warnings
from typing import Optional, List, Any, Tuple
from PIL import Image
import streamlit as st
import pandas as pd
import base64
from io import BytesIO
from together import Together
from e2b_code_interpreter import Sandbox

warnings.filterwarnings("ignore", category=UserWarning, module="pydantic")

pattern = re.compile(r"```python\n(.*?)\n```", re.DOTALL)

def code_interpret(e2b_code_interpreter: Sandbox, code: str) -> Optional[List[Any]]:
    with st.spinner('E2B sandbox\'ta kod çalıştırılıyor...'):
        stdout_capture = io.StringIO()
        stderr_capture = io.StringIO()

        with contextlib.redirect_stdout(stdout_capture), contextlib.redirect_stderr(stderr_capture):
            with warnings.catch_warnings():
                warnings.simplefilter("ignore")
                exec = e2b_code_interpreter.run_code(code)

        if stderr_capture.getvalue():
            print("[Kod Yorumlayıcı Uyarıları/Hataları]", file=sys.stderr)
            print(stderr_capture.getvalue(), file=sys.stderr)

        if stdout_capture.getvalue():
            print("[Kod Yorumlayıcı Çıktısı]", file=sys.stdout)
            print(stdout_capture.getvalue(), file=sys.stdout)

        if exec.error:
            print(f"[Kod Yorumlayıcı HATASI] {exec.error}", file=sys.stderr)
            return None
        return exec.results

def match_code_blocks(llm_response: str) -> str:
    match = pattern.search(llm_response)
    if match:
        code = match.group(1)
        return code
    return ""

def chat_with_llm(e2b_code_interpreter: Sandbox, user_message: str, dataset_path: str) -> Tuple[Optional[List[Any]], str]:
    system_prompt = f"""Sen bir Python veri bilimcisi ve veri görselleştirme uzmanısın. '{dataset_path}' yolunda bir veri seti ve kullanıcının sorgusu verildi.
Veri setini analiz etmen ve kullanıcının sorgusunu yanıtlaman gerekiyor. Bunun için Python kodu çalıştıracaksın.
ÖNEMLİ: CSV dosyasını okurken her zaman '{dataset_path}' değişkenini kullan."""

    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": user_message},
    ]

    with st.spinner('Together AI LLM modelinden yanıt alınıyor...'):
        client = Together(api_key=st.session_state.together_api_key)
        response = client.chat.completions.create(
            model=st.session_state.model_name,
            messages=messages,
        )

        response_message = response.choices[0].message
        python_code = match_code_blocks(response_message.content)
        
        if python_code:
            code_interpreter_results = code_interpret(e2b_code_interpreter, python_code)
            return code_interpreter_results, response_message.content
        else:
            st.warning(f"Model yanıtında Python kodu bulunamadı")
            return None, response_message.content

def upload_dataset(code_interpreter: Sandbox, uploaded_file) -> str:
    dataset_path = f"./{uploaded_file.name}"
    
    try:
        code_interpreter.files.write(dataset_path, uploaded_file)
        return dataset_path
    except Exception as error:
        st.error(f"Dosya yükleme hatası: {error}")
        raise error


def main():
    """Ana Streamlit uygulaması."""
    st.title("📊 AI Veri Görselleştirme Ajanı")
    st.write("Veri setinizi yükleyin ve hakkında sorular sorun!")

    if 'together_api_key' not in st.session_state:
        st.session_state.together_api_key = ''
    if 'e2b_api_key' not in st.session_state:
        st.session_state.e2b_api_key = ''
    if 'model_name' not in st.session_state:
        st.session_state.model_name = ''

    with st.sidebar:
        st.header("API Anahtarları ve Model Yapılandırması")
        st.session_state.together_api_key = st.sidebar.text_input("Together AI API Anahtarı", type="password")
        st.sidebar.info("💡 Together AI - AI Acceleration Cloud platformu herkese ücretsiz $1 kredi veriyor")
        st.sidebar.markdown("[Together AI API Anahtarı Al](https://api.together.ai/signin)")
        
        st.session_state.e2b_api_key = st.sidebar.text_input("E2B API Anahtarını Girin", type="password")
        st.sidebar.markdown("[E2B API Anahtarı Al](https://e2b.dev/docs/legacy/getting-started/api-key)")
        
        model_options = {
            "Meta-Llama 3.1 405B": "meta-llama/Meta-Llama-3.1-405B-Instruct-Turbo",
            "DeepSeek V3": "deepseek-ai/DeepSeek-V3",
            "Qwen 2.5 7B": "Qwen/Qwen2.5-7B-Instruct-Turbo",
            "Meta-Llama 3.3 70B": "meta-llama/Llama-3.3-70B-Instruct-Turbo"
        }
        st.session_state.model_name = st.selectbox(
            "Model Seçin",
            options=list(model_options.keys()),
            index=0
        )
        st.session_state.model_name = model_options[st.session_state.model_name]

    uploaded_file = st.file_uploader("Bir CSV dosyası seçin", type="csv")
    
    if uploaded_file is not None:
        df = pd.read_csv(uploaded_file)
        st.write("Veri Seti:")
        show_full = st.checkbox("Tam veri setini göster")
        if show_full:
            st.dataframe(df)
        else:
            st.write("Önizleme (ilk 5 satır):")
            st.dataframe(df.head())
        query = st.text_area("Verileriniz hakkında ne öğrenmek istersiniz?",
                            "Farklı kategoriler arasında iki kişilik ortalama maliyeti karşılaştırabilir misiniz?")
        
        if st.button("Analiz Et"):
            if not st.session_state.together_api_key or not st.session_state.e2b_api_key:
                st.error("Lütfen kenar çubuğundan her iki API anahtarını da girin.")
            else:
                with Sandbox(api_key=st.session_state.e2b_api_key) as code_interpreter:
                    dataset_path = upload_dataset(code_interpreter, uploaded_file)
                    code_results, llm_response = chat_with_llm(code_interpreter, query, dataset_path)
                    
                    st.write("AI Yanıtı:")
                    st.write(llm_response)
                    
                    if code_results:
                        for result in code_results:
                            if hasattr(result, 'png') and result.png:
                                png_data = base64.b64decode(result.png)
                                image = Image.open(BytesIO(png_data))
                                st.image(image, caption="Oluşturulan Görselleştirme", use_container_width=False)
                            elif hasattr(result, 'figure'):
                                fig = result.figure
                                st.pyplot(fig)
                            elif hasattr(result, 'show'):
                                st.plotly_chart(result)
                            elif isinstance(result, (pd.DataFrame, pd.Series)):
                                st.dataframe(result)
                            else:
                                st.write(result)  

if __name__ == "__main__":
    main()