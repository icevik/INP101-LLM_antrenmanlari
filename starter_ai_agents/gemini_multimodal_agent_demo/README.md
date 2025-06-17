# Gemini Multimodal AI Agent Demo

Bu proje, Google Gemini 2.0 Flash Exp modelini kullanarak çok modlu (multimodal) AI agent uygulamasını gösterir. Agent görüntü, ses, video ve web arama verilerini birleştirerek kapsamlı analizler yapabilir.

## Özellikler

- **Çok Modlu Girdi Desteği**: Görüntü, ses ve video dosyalarını işleyebilir
- **Web Arama Entegrasyonu**: DuckDuckGo aracılığıyla güncel bilgilere erişim
- **Gemini 2.0 Flash Exp**: Google'ın en gelişmiş multimodal modeli
- **Gerçek Zamanlı İşleme**: Stream modunda yanıtlar
- **Markdown Desteği**: Formatlanmış çıktılar

## Gereksinimler

```bash
pip install agno
pip install google-generativeai
```

## Kurulum

1. Projeyi klonlayın:
```bash
git clone <repository-url>
cd starter_ai_agents/gemini_multimodal_agent_demo
```

2. Gerekli paketleri yükleyin:
```bash
pip install -r requirements.txt
```

3. Google AI API anahtarınızı ayarlayın:
```bash
export GOOGLE_API_KEY="your-api-key-here"
```

## Kullanım

### Temel Kullanım

```python
from agno.agent import Agent
from agno.models.google import Gemini
from agno.tools.duckduckgo import DuckDuckGoTools

# Agent'ı başlat
agent = Agent(
    model=Gemini(id="gemini-2.0-flash-exp"), 
    tools=[DuckDuckGoTools()], 
    markdown=True
)

# Multimodal sorgu gönder
agent.print_response(
    query="Görüntüyü analiz et ve web'de benzer örnekleri ara",
    images=["image_url.jpg"],
    stream=True
)
```

### Dosya Türleri

- **Görüntü**: URL veya yerel dosya yolu
- **Ses**: MP3, WAV, M4A formatları
- **Video**: MP4, MOV, AVI formatları (upload_file ile)

### Örnek Sorgular

```python
# Görüntü analizi
agent.print_response(
    "Bu görüntüdeki nesneleri tanımla ve kategorize et",
    images=["sample.jpg"]
)

# Ses + görüntü analizi
agent.print_response(
    "Ses dosyasındaki konuşmayı görüntüyle ilişkilendir",
    images=["photo.jpg"],
    audio="audio.mp3"
)

# Video analizi + web arama
agent.print_response(
    "Videodaki olayları analiz et ve benzer haberleri ara",
    videos=[video_file]
)
```

## Dosya Yapısı

```
gemini_multimodal_agent_demo/
├── multimodal_ai_agent.py    # Ana script
├── README.md                 # Bu dosya
├── requirements.txt          # Gerekli paketler
├── sample_audio.mp3         # Örnek ses dosyası
└── sample_video.mp4         # Örnek video dosyası
```

## API Limitleri

- **Dosya Boyutu**: Maksimum 20MB
- **Video Süresi**: Maksimum 1 saat
- **Günlük Sorgu**: API planınıza göre değişir
- **Eş Zamanlı İstek**: 60 istek/dakika

## Hata Ayıklama

### Yaygın Hatalar

1. **API Key Hatası**:
```bash
export GOOGLE_API_KEY="your-valid-api-key"
```

2. **Dosya Yükleme Hatası**:
```python
# Dosya durumunu kontrol et
while video_file.state.name == "PROCESSING":
    time.sleep(2)
    video_file = get_file(video_file.name)
```

3. **Format Hatası**:
- Desteklenen formatları kullanın
- Dosya boyutunu kontrol edin

## Gelişmiş Özellikler

### Custom Tools Ekleme

```python
from agno.tools.custom import CustomTool

agent = Agent(
    model=Gemini(id="gemini-2.0-flash-exp"),
    tools=[DuckDuckGoTools(), CustomTool()],
    markdown=True
)
```

### Batch Processing

```python
# Birden fazla dosyayı işle
files = ["image1.jpg", "image2.jpg", "video1.mp4"]
for file in files:
    agent.print_response(f"{file} dosyasını analiz et", images=[file])
```

## Performans İpuçları

- **Dosya Optimizasyonu**: Büyük dosyaları sıkıştırın
- **Batch İşleme**: Benzer sorguları gruplandırın
- **Cache Kullanımı**: Tekrar eden sorguları önbelleğe alın
- **Async İşleme**: Büyük dosyalar için async kullanın

## Güvenlik

- API anahtarlarını environment variables olarak saklayın
- Dosya upload'larını validate edin
- Rate limiting uygulayın
- Hassas içeriği filtreleyın

## Katkıda Bulunma

1. Fork yapın
2. Feature branch oluşturun (`git checkout -b feature/amazing-feature`)
3. Commit yapın (`git commit -m 'Add amazing feature'`)
4. Push yapın (`git push origin feature/amazing-feature`)
5. Pull Request açın

## Lisans

Bu proje MIT lisansı altında lisanslanmıştır.

## Destek

- [Agno Documentation](https://docs.agno.ai)
- [Google AI Documentation](https://ai.google.dev)
- [Issues](https://github.com/your-repo/issues)

## Sürüm Geçmişi

- **v1.0.0**: İlk sürüm - temel multimodal özellikler
- **v1.1.0**: Web arama entegrasyonu
- **v1.2.0**: Video işleme desteği 