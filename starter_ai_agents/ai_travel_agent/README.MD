## 🛫 Yapay Zeka Seyahat Ajanı
Bu Streamlit uygulaması, OpenAI GPT-4o kullanarak kişiselleştirilmiş seyahat programları oluşturan yapay zeka destekli bir Seyahat Ajanıdır. Hayalinizdeki tatili araştırma, planlama ve organize etme sürecini otomatikleştirir, böylece heyecan verici destinasyonları kolayca keşfedebilirsiniz.

### Özellikler
- Heyecan verici seyahat destinasyonlarını, aktiviteleri ve konaklama yerlerini araştırın ve keşfedin
- Seyahat etmek istediğiniz gün sayısına göre programınızı özelleştirin
- Akıllı ve kişiselleştirilmiş seyahat planları oluşturmak için GPT-4o'nun gücünden yararlanın

### Nasıl Başlanır?

1. GitHub deposunu klonlayın

```bash
git clone https://github.com/Shubhamsaboo/awesome-llm-apps.git
cd awesome-llm-apps/ai_agent_tutorials/ai_travel_agent
```
2. Gerekli bağımlılıkları yükleyin:

```bash
pip install -r requirements.txt
```
3. OpenAI API Anahtarınızı alın

- [OpenAI hesabı](https://platform.openai.com/) oluşturun (veya tercih ettiğiniz LLM sağlayıcısı) ve API anahtarınızı alın.

4. SerpAPI Anahtarınızı alın

- [SerpAPI hesabı](https://serpapi.com/) oluşturun ve API anahtarınızı alın.

5. Streamlit Uygulamasını Çalıştırın
```bash
streamlit run travel_agent.py
```

### Nasıl Çalışır?

Yapay Zeka Seyahat Ajanı iki ana bileşenden oluşur:
- Araştırmacı: Kullanıcının destinasyonu ve seyahat süresine göre arama terimleri oluşturmaktan ve SerpAPI kullanarak ilgili aktiviteleri ve konaklama yerlerini web'de aramaktan sorumludur.
- Planlayıcı: Araştırma sonuçlarını ve kullanıcı tercihlerini alarak önerilen aktiviteleri içeren kişiselleştirilmiş bir taslak program oluşturur.