# Proje kök dizinini Python yoluna ekle
import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

import pandas as pd
import time
from datetime import datetime
from rag.query_router import answer_math_question
from data.load_gsm8k_data import load_jeebench_dataset

def benchmark_math_agent(limit: int = 10):
    # ✅ Sadece matematik sorularını filtrele
    df = load_jeebench_dataset()
    df = df.head(limit)  # Kıyaslama için soru sayısını sınırla

    total = len(df)
    correct = 0
    results = []

    for idx, row in df.iterrows():
        question = row["question"]
        expected = row["gold"]
        start = time.time()

        try:
            response = answer_math_question(question)
            is_correct = expected.lower() in response.lower()
            if is_correct:
                correct += 1

            results.append({
                "Soru": question,
                "Beklenen": expected,
                "Tahmin": response,
                "Doğru": is_correct,
                "GeçenSüreSaniye": round(time.time() - start, 2)
            })

        except Exception as e:
            results.append({
                "Soru": question,
                "Beklenen": expected,
                "Tahmin": f"Hata: {e}",
                "Doğru": False,
                "GeçenSüreSaniye": None
            })

    df_result = pd.DataFrame(results)
    accuracy = correct / total * 100
    return df_result, accuracy
