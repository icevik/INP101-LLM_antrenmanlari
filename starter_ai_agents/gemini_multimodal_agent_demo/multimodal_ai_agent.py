from agno.agent import Agent
from agno.models.google import Gemini
from agno.tools.duckduckgo import DuckDuckGoTools
from google.generativeai import upload_file, get_file
import time

# 1. Çok Modlu Ajanı Başlat
agent = Agent(model=Gemini(id="gemini-2.0-flash-exp"), tools=[DuckDuckGoTools()], markdown=True)

# 2. Görüntü Girişi
image_url = "https://example.com/sample_image.jpg"

# 3. Ses Girişi
audio_file = "sample_audio.mp3"

# 4. Video Girişi
video_file = upload_file("sample_video.mp4")  
while video_file.state.name == "PROCESSING":  
    time.sleep(2)
    video_file = get_file(video_file.name)

# 5. Çok Modlu Sorgu
query = """ 
Girişlerden elde edilen bilgileri birleştir:
1. **Görüntü**: Sahneyi ve önemini açıkla.  
2. **Ses**: Görselle ilgili ana mesajları çıkar.  
3. **Video**: Video girişine bak ve görüntü ve ses bağlamıyla bağlantılı içgörüler sağla.  
4. **Web Arama**: Bu konularla bağlantılı en son güncellemeleri veya olayları bul.
Bu girişlerin ilettiği genel tema veya hikayeyi özetle.
"""

# 6. Çok Modlu Ajan birleşik yanıt oluşturur
agent.print_response(query, images=[image_url], audio=audio_file, videos=[video_file], stream=True)