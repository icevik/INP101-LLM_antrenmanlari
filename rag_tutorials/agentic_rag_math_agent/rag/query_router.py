# rag/query_router.py
import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))


import os
import requests
import openai  
import json
import inspect
from llama_index.core import StorageContext,load_index_from_storage
from dotenv import load_dotenv
from llama_index.vector_stores.qdrant import QdrantVectorStore
from qdrant_client import QdrantClient
from llama_index.embeddings.openai import OpenAIEmbedding
from llama_index.llms.openai import OpenAI
from rag.guardrails import OutputValidator, InputValidator

# Ortam değişkenlerini yükle
load_dotenv("config/.env")
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
TAVILY_API_KEY = os.getenv("TAVILY_API_KEY")

# DSPy koruma sistemlerini yükle
output_validator = OutputValidator()
input_validator = InputValidator()

def load_kb_index():
    qdrant_client = QdrantClient(host="localhost", port=6333)
    vector_store = QdrantVectorStore(client=qdrant_client, collection_name="math_agent")
    storage_context = StorageContext.from_defaults(persist_dir="storage",vector_store=vector_store)
    index = load_index_from_storage(storage_context)
    return index

def query_kb(question: str):
    index = load_kb_index()
    nodes = index.as_retriever(similarity_top_k=1).retrieve(question)
    if not nodes:
        return "Emin değilim.", 0.0

    node = nodes[0]
    matched_text = node.get_text()
    similarity = node.score or 0.0

    print(f"🔍 Eşleşme Puanı: {similarity}")
    print(f"🧠 Eşleşen İçerik: {matched_text}")

    return matched_text, similarity

def query_web(question: str):
    url = "https://api.tavily.com/search"
    headers = {"Content-Type": "application/json"}
    payload = {
        "api_key": TAVILY_API_KEY,
        "query": question,
        "search_depth": "basic",
        "include_answer": True,
        "include_raw_content": False
    }
    response = requests.post(url, json=payload, headers=headers)
    data = response.json()
    return data.get("answer", "Cevap bulunamadı.")

def explain_with_openai(question: str, web_content: str):
    prompt = f"""
Sen dost canlısı ve kesin bir matematik öğretmenisin.

Öğrenci şunu sordu: "{question}"

Aşağıda web'den alınan bazı bilgiler var. Eğer faydalıysa, cevabı açıklamak için kullan. Eğer yanlış veya ilgisizse, görmezden gel ve kendi matematik bilgine dayanarak cevabı doğru bir şekilde açıkla.

Web İçeriği:
\"\"\"
{web_content}
\"\"\"

Şimdi öğrencinin sorusuna net, doğru ve adım adım bir açıklama yaz.
Sadece geçerli matematik adımlarını dahil et — tahmin etme veya cevap uydurma.
"""
    llm = OpenAI(api_key=OPENAI_API_KEY, model="gpt-4o")
    response = llm.complete(prompt)
    return response.text


def answer_math_question(question: str):
    print(f"🔍 Soru: {question}")

    if not input_validator.forward(question):
        return "⚠️ Bu asistan sadece matematikle ilgili akademik soruları yanıtlar."

    answer = ""
    from_kb = False

    try:
        kb_answer, similarity = query_kb(question)
        print("🧪 KB ham cevap:", kb_answer)

        if similarity > 0.:
            print("✅ Yüksek benzerlikli KB eşleşmesi, adım adım açıklama için GPT kullanılıyor...")

            prompt = f"""
Sen yardımcı bir matematik öğretmenisin.

İşte bir öğrencinin sorusu:
\"\"\"
{question}
\"\"\"

Ve işte güvenilir bir akademik bilgi tabanından alınan doğru cevap:
\"\"\"
{kb_answer}
\"\"\"

Görevin, öğrenciye bu cevabın neden doğru olduğunu adım adım açıklamak.
Son cevabı değiştirme. Sadece verilenleri açıklamaya izinlisin.

KB içeriğini tek kaynak olarak kullan. Tahmin etme veya yeniden hesaplama.
"""

            llm = OpenAI(api_key=OPENAI_API_KEY, model="gpt-4o")
            answer = llm.complete(prompt).text
            from_kb = True
        else:
            raise ValueError("Düşük benzerlik eşleşmesi veya boş")

    except Exception as e:
        print("⚠️ Web yedeklemesi kullanılıyor çünkü:", e)
        web_content = query_web(question)
        answer = explain_with_openai(question, web_content)
        from_kb = False

    print(f"📦 Cevap Kaynağı: {'KB' if from_kb else 'Web'}")

    # Son Çıktı Koruma Kontrolü
    if not output_validator.forward(question, answer):
        print("⚠️ Son cevap doğrulamayı geçemedi — web içeriğiyle yeniden deneniyor...")

        web_content = query_web(question)
        answer = explain_with_openai(question, web_content)
        from_kb = False

    return answer

if __name__ == "__main__":
    question = """
Planck sabitini belirlemek için yapılan tarihsel bir deneyde, bir metal yüzey farklı dalga boylarında ışıkla ışınlandı.
Yayılan fotoelektron enerjileri, bir durdurma potansiyeli uygulanarak ölçüldü.
Gelen ışığın dalga boyu (λ) ve karşılık gelen durdurma potansiyeli (V₀) için ilgili veriler aşağıda verilmiştir:

λ (μm) | V₀ (V)
0.3     | 2.0  
0.4     | 1.0  
0.5     | 0.4  

c = 3×10⁸ m/s ve e = 1.6×10⁻¹⁹ C verildiğinde, böyle bir deneyden bulunan Planck sabiti (Js cinsinden):
(A) 6.0×10⁻³⁴  
(B) 6.4×10⁻³⁴  
(C) 6.6×10⁻³⁴  
(D) 6.8×10⁻³⁴
"""
    answer = answer_math_question(question)
    print("\n🧠 Son Cevap:\n", answer)
