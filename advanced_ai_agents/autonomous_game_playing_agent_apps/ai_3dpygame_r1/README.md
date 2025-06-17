# 🎮 AI 3D PyGame Görselleştirici ile DeepSeek R1
Bu Proje, R1'in kod yeteneklerini PyGame kod üreteci ve tarayıcı kullanımı ile görselleştirici olarak gösterir. Sistem, akıl yürütme için DeepSeek, kod çıkarma için OpenAI ve kodu Trinket.io'da görselleştirmek için tarayıcı otomasyon ajanlarını kullanır.

### Özellikler

- Doğal dil açıklamalarından PyGame kodu üretir
- Kod mantığı ve açıklaması için DeepSeek Reasoner kullanır
- OpenAI GPT-4o kullanarak temiz kod çıkarır
- Tarayıcı ajanlarını kullanarak Trinket.io'da kod görselleştirmeyi otomatikleştirir
- Akıcı bir Streamlit arayüzü sağlar
- Farklı görevleri (gezinme, kodlama, yürütme, görüntüleme) yönetmek için çoklu ajan sistemi

### Nasıl Başlanır?

1. GitHub deposunu klonlayın
```bash
git clone https://github.com/Shubhamsaboo/awesome-llm-apps.git
cd awesome-llm-apps/ai_agent_tutorials/ai_3dpygame_r1
```

2. Gerekli bağımlılıkları yükleyin:
```bash
pip install -r requirements.txt
```

3. API Anahtarlarınızı Alın
- [DeepSeek](https://platform.deepseek.com/)'e kaydolun ve API anahtarınızı alın
- [OpenAI](https://platform.openai.com/)'ye kaydolun ve API anahtarınızı alın

4. AI PyGame Görselleştiriciyi Çalıştırın
```bash
streamlit run ai_3dpygame_r1.py
```

5. Tarayıcı kullanımı otomatik olarak web tarayıcınızı açar ve PyGame üreteci ile etkileşim kurmak için konsol çıktısında verilen URL'ye gider.

### Nasıl Çalışır?

1. **Sorgu İşleme:** Kullanıcı istenen PyGame görselleştirmesinin doğal dil açıklamasını girer.
2. **Kod Üretimi:** 
   - DeepSeek Reasoner sorguyu analiz eder ve kod ile detaylı akıl yürütme sağlar
   - OpenAI ajanı akıl yürütmeden temiz, çalıştırılabilir kodu çıkarır
3. **Görselleştirme:**
   - Tarayıcı ajanları Trinket.io'da kodu çalıştırma sürecini otomatikleştirir
   - Birden fazla özel ajan farklı görevleri yönetir:
     - Trinket.io'ya gezinme
     - Kod girişi
     - Yürütme
     - Görselleştirme görüntüleme
4. **Kullanıcı Arayüzü:** Streamlit, sorguları girmek, kodu görüntülemek ve görselleştirme sürecini yönetmek için sezgisel bir arayüz sağlar.
