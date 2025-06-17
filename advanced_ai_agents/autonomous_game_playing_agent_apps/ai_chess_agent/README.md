# ♜ Agent Beyaz vs Agent Siyah: Satranç Oyunu

Autogen kullanarak iki yapay zeka ajanının birbirine karşı satranç oynadığı, streamlit uygulaması içinde geliştirilmiş ileri düzey bir satranç oyun sistemi. Sağlam hamle doğrulama ve oyun durumu yönetimi ile inşa edilmiştir.

## Özellikler

### Çoklu-Ajan Mimarisi
- Oyuncu Beyaz: OpenAI destekli stratejik karar verici
- Oyuncu Siyah: OpenAI destekli taktiksel rakip
- Tahta Vekili: Hamle yasallığı ve oyun durumu için doğrulama ajanı

### Güvenlik & Doğrulama
- Sağlam hamle doğrulama sistemi
- Yasak hamle önleme
- Gerçek zamanlı tahta durumu izleme
- Güvenli oyun ilerleme kontrolü

### Stratejik Oyun
- Yapay zeka destekli pozisyon değerlendirmesi
- Derin taktiksel analiz
- Dinamik strateji adaptasyonu
- Tam satranç kural seti uygulaması

### Nasıl Başlanır?

1. GitHub deposunu klonlayın

```bash
git clone https://github.com/Shubhamsaboo/awesome-llm-apps.git
cd ai_agent_tutorials/ai_chess_game
```

2. Gerekli bağımlılıkları yükleyin:

```bash
pip install -r requirements.txt
```

3. OpenAI API Anahtarınızı alın

- [OpenAI hesabı](https://platform.openai.com/) oluşturun (veya tercih ettiğiniz LLM sağlayıcısı) ve API anahtarınızı alın.

4. Streamlit Uygulamasını Çalıştırın
```bash
streamlit run ai_chess_agent.py
```

