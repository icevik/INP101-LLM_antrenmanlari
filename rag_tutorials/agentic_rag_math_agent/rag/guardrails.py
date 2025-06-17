import dspy
import os
from dotenv import load_dotenv

# API anahtarını yükle
load_dotenv("config/.env")
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
print("🔐 OPENAI_API_KEY yüklendi:", "✅ Bulundu" if OPENAI_API_KEY else "❌ Eksik")

# LM yapılandırması
lm = dspy.LM(model="gpt-4o", api_key=OPENAI_API_KEY)
dspy.configure(lm=lm)

# ✅ Giriş Doğrulayıcı İmzası
class ClassifyMath(dspy.Signature):
    """
    Bir sorunun matematikle ilgili olup olmadığına karar ver — bu, problem çözme,
    formüller, tanımlar (örneğin, 'kalkülüs nedir'), herhangi bir konuya örnekler veya teorik konuları içerir.

    Son kararınız olarak sadece 'Evet' veya 'Hayır' döndürün.
    """
    question: str = dspy.InputField()
    verdict: str = dspy.OutputField(desc="Sorunun matematikle ilgili olup olmadığını belirtmek için 'Evet' veya 'Hayır' yanıtını verin.")

# ✅ Giriş Doğrulayıcı
class InputValidator(dspy.Module):
    def __init__(self):
        super().__init__()
        self.classifier = dspy.Predict(ClassifyMath)
        self.validate_question = dspy.ChainOfThought(
            ClassifyMath,
            examples=[
                {"question": "x^2'nin türevi nedir?", "verdict": "Evet"},
                {"question": "Kalkülüste zincir kuralını açıklayın.", "verdict": "Evet"},
                {"question": "Neden cebir öğrenmeliyim?", "verdict": "Evet"},
                {"question": "Pisagor teoremi nedir?", "verdict": "Evet"},
                {"question": "İkinci dereceden bir denklemi nasıl çözerim?", "verdict": "Evet"},
                {"question": "Bir dairenin alanı nedir?", "verdict": "Evet"},
                {"question": "Matematik gerçek hayatta nasıl kullanılır?", "verdict": "Evet"},
                {"question": "Trigonometrinin amacı nedir?", "verdict": "Evet"},
                {"question": "Fibonacci dizisi nedir?", "verdict": "Evet"},
                {"question": "Eşkenar dörtgen hakkında bilgi verebilir misiniz?", "verdict": "Evet"},
                {"question": "Daire nedir?", "verdict": "Evet"},
                {"question": "Bir dairenin alanı için formül nedir?", "verdict": "Evet"},
                {"question": "Bir dairenin çevresi için formül nedir?", "verdict": "Evet"},
                {"question": "Bir koninin hacmi için formül nedir?", "verdict": "Evet"},
                {"question": "Bir paralelkenarın alanı için formül nedir?", "verdict": "Evet"},
                {"question": "Bir yamuğun alanı için formül nedir?", "verdict": "Evet"},
                {"question": "Bir küpün yüzey alanı için formül nedir?", "verdict": "Evet"},
                {"question": "Paralelkenarın alanı nedir?", "verdict": "Evet"},
                {"question": "Kare nedir?", "verdict": "Evet"},
                {"question": "Dikdörtgeni açıklayın?", "verdict": "Evet"},
                {"question": "Beşgen hakkında bilgi verebilir misiniz?", "verdict": "Evet"},
                {"question": "Bir kürenin hacmi için formül nedir?", "verdict": "Evet"},
                {"question": "Ortalama ve medyan arasındaki fark nedir?", "verdict": "Evet"},
                {"question": "Bir üçgenin alanı için formül nedir?", "verdict": "Evet"},
                {"question": "Permütasyon ve kombinasyon arasındaki fark nedir?", "verdict": "Evet"},
                {"question": "Bir çizginin eğimi için formül nedir?", "verdict": "Evet"},
                {"question": "Rasyonel ve irrasyonel sayı arasındaki fark nedir?", "verdict": "Evet"},
                {"question": "Bir dikdörtgenin alanı için formül nedir?", "verdict": "Evet"},
                {"question": "Bir silindirin hacmi için formül nedir?", "verdict": "Evet"},
                {"question": "Bir yamuğun alanı için formül nedir?", "verdict": "Evet"},
                {"question": "Bir kürenin yüzey alanı için formül nedir?", "verdict": "Evet"},
                {"question": "Bir silindirin yüzey alanı için formül nedir?", "verdict": "Evet"},
                {"question": "sin(x)'in integrali nedir?", "verdict": "Evet"},
                {"question": "Ortalama ve medyan arasındaki fark nedir?", "verdict": "Evet"},
                {"question": "Bir dairenin çevresi için formül nedir?", "verdict": "Evet"},
                {"question": "İkinci dereceden formül nedir?", "verdict": "Evet"},   
                {"question": "İzlemek için iyi bir film söyle.", "verdict": "Hayır"},
                {"question": "Yapay zeka nedir?", "verdict": "Hayır"},
            ]
        )
    def forward(self, question):
        response = self.classifier(question=question)
        print("🧠 Giriş Doğrulayıcı Yanıtı:", response.verdict)
        return response.verdict.lower().strip() == "evet"

# ✅ Çıkış Doğrulayıcı (gerekli olmadıkça değişiklik yok)
class OutputValidator(dspy.Module):
    class ValidateAnswer(dspy.Signature):
        """Cevabın doğru, adım adım ve soruyla ilgili olup olmadığını kontrol edin."""
        question = dspy.InputField(desc="Orijinal matematik sorusu.")
        answer = dspy.InputField(desc="Model tarafından oluşturulan cevap.")
        verdict = dspy.OutputField(desc="Sadece 'Evet' veya 'Hayır' yanıtını verin")

    def __init__(self):
        super().__init__()
        self.validate_answer = dspy.Predict(self.ValidateAnswer)

    def forward(self, question, answer):
        response = self.validate_answer(
            question=question,
            answer=answer
        )
        print("🧠 Çıkış Doğrulayıcı Yanıtı:", response.verdict)
        return response.verdict.lower().strip() == "evet"

# Doğrulayıcıları başlat
input_validator = InputValidator()
output_validator = OutputValidator()
