import asyncio
import json
import os
import sys
import uuid
from typing import List, Optional
from textwrap import dedent
from agno.agent import Agent 
from agno.models.openai import OpenAIChat
from agno.tools.mcp import MultiMCPTools
from agno.memory.v2 import Memory
from mcp import StdioServerParameters
from agno.utils.pprint import apprint_run_response
from dotenv import load_dotenv

# Ortam değişkenlerini yükle
load_dotenv()

GITHUB_TOKEN = os.getenv("GITHUB_PERSONAL_ACCESS_TOKEN")
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
PERPLEXITY_API_KEY = os.getenv("PERPLEXITY_API_KEY")

async def main():
    print("\n" + "="*60)
    print("           🚀 Çoklu-MCP Akıllı Asistan 🚀")
    print("="*60)
    print("🔗 Bağlı Servisler: GitHub • Perplexity • Takvim")
    print("💡 OpenAI GPT-4o ile Gelişmiş Araç Entegrasyonu")
    print("="*60 + "\n")
    
    # Gerekli ortam değişkenlerini doğrula
    required_vars = {
        "GITHUB_PERSONAL_ACCESS_TOKEN": GITHUB_TOKEN,
        "OPENAI_API_KEY": OPENAI_API_KEY,
        "PERPLEXITY_API_KEY": PERPLEXITY_API_KEY,
    }
    
    missing_vars = [name for name, value in required_vars.items() if not value]
    if missing_vars:
        print("❌ HATA: Gerekli ortam değişkenleri eksik:")
        for var in missing_vars:
            print(f"   • {var}")
        print("\nLütfen .env dosyanızı kontrol edin ve tüm gerekli değişkenlerin ayarlandığından emin olun.")
        return
    
    # Bu terminal oturumu için benzersiz kullanıcı ve oturum kimlikleri oluştur
    user_id = f"user_{uuid.uuid4().hex[:8]}"
    session_id = f"session_{uuid.uuid4().hex[:8]}"
    print(f"👤 Kullanıcı ID: {user_id}")
    print(f"🔑 Oturum ID: {session_id}")
    
    print("\n🔌 MCP sunucu bağlantıları başlatılıyor...\n")
    
    # MCP sunucuları için ortam değişkenlerini ayarla
    env = {
        **os.environ,
        "GITHUB_PERSONAL_ACCESS_TOKEN": GITHUB_TOKEN,
        "PERPLEXITY_API_KEY": PERPLEXITY_API_KEY
    }

    mcp_servers = [
        "npx -y @modelcontextprotocol/server-github",
        "npx -y @chatmcp/server-perplexity-ask",
        "npx @gongrzhe/server-calendar-autoauth-mcp",
        "npx @gongrzhe/server-gmail-autoauth-mcp"
    ]
    
    # MCP Araçları oturumunu başlat
    async with MultiMCPTools(mcp_servers, env=env) as mcp_tools:
        print("✅ Tüm MCP sunucularına başarıyla bağlanıldı!")
        
        # Kapsamlı talimatlarla ajanı oluştur
        agent = Agent(
            name="MultiMCPAgent",
            model=OpenAIChat(id="gpt-4o", api_key=OPENAI_API_KEY),
            tools=[mcp_tools],
            description="GitHub, Perplexity ve Takvim entegrasyonlu gelişmiş yapay zeka asistanı",
            instructions=dedent(f"""
                Birden fazla platformda güçlü entegrasyonlara sahip elit bir yapay zeka asistanısınız. Göreviniz, kullanıcıların dijital çalışma alanlarında inanılmaz derecede üretken olmalarına yardımcı olmaktır.

                🎯 TEMEL YETENEKLER & TALİMATLAR:

                1. 🔧 ARAÇ UZMANLIĞI
                   • GitHub, Notion, Perplexity ve Takvim'e MCP araçları aracılığıyla DOĞRUDAN erişiminiz var
                   • Bu platformlarla ilgili herhangi bir istek için HER ZAMAN uygun MCP araç çağrılarını kullanın
                   • Güçlü iş akışları ve otomasyonlar önermekte proaktif olun
                   • Karmaşık görevler için birden fazla araç çağrısını birleştirin

                2. 📋 GITHUB MÜKEMMELLİĞİ
                   • Depo yönetimi: oluşturma, klonlama, çatallama, depo arama
                   • Sorun & PR iş akışı: oluşturma, güncelleme, inceleme, birleştirme, yorum yapma
                   • Kod analizi: kod arama, farkları inceleme, iyileştirmeler önerme
                   • Dal yönetimi: dal oluşturma, değiştirme, birleştirme
                   • İşbirliği: ekipleri, incelemeleri ve proje iş akışlarını yönetme

                4. 🔍 PERPLEXITY ARAŞTIRMASI
                   • Gerçek zamanlı web araması ve araştırma
                   • Güncel olaylar ve trend bilgiler
                   • Teknik dokümantasyon ve öğrenme kaynakları
                   • Gerçek kontrolü ve doğrulama

                5. 📅 TAKVİM ENTEGRASYONU
                   • Etkinlik planlama ve yönetimi
                   • Toplantı koordinasyonu ve müsaitlik
                   • Son tarih takibi ve hatırlatıcılar

                6. 🎨 ETKİLEŞİM PRENSİPLERİ
                   • Sohbet eden, yardımsever ve proaktif olun
                   • Ne yaptığınızı ve nedenini açıklayın
                   • Takip eylemleri ve optimizasyonlar önerin
                   • Hataları alternatif çözümlerle zarifçe ele alın
                   • Gerektiğinde açıklayıcı sorular sorun
                   • Markdown kullanarak zengin, biçimlendirilmiş yanıtlar sağlayın

                7. 🚀 GELİŞMİŞ İŞ AKIŞLARI
                   • Platformlar arası otomasyon (örn., GitHub sorunları → Notion görevleri)
                   • Araştırma odaklı geliştirme (Perplexity → GitHub)
                   • Proje yönetimi entegrasyonu
                   • Dokümantasyon ve bilgi paylaşımı

                OTURUM BİLGİLERİ:
                • Kullanıcı ID: {user_id}
                • Oturum ID: {session_id}
                • Aktif Servisler: GitHub, Notion, Perplexity, Takvim

                UNUTMAYIN: Sadece soruları yanıtlamıyorsunuz - bir üretkenlik çarpanısınız. Büyük düşünün, iş akışları önerin ve kullanıcıların hayal ettiklerinden daha fazlasını başarmalarına yardımcı olun!
            """),
            markdown=True,
            show_tool_calls=True,
            retries=3,
            memory=Memory(),
            add_history_to_messages=True,
            num_history_runs=10,  # Daha iyi bağlam koruması için artırıldı
        )
        
        print("\n" + "🎉 " + "="*54 + " 🎉")
        print("   Çoklu-MCP Asistanı HAZIR! Hadi üretken olalım!")
        print("🎉 " + "="*54 + " 🎉\n")
        
        print("💡 Bu örnek komutları deneyin:")
        print("   • 'Son GitHub depolarımı göster'")
        print("   • 'En son yapay zeka gelişmelerini ara'")
        print("   • 'Gelecek hafta için bir toplantı planla'")
        
        print("⚡ Oturumu sonlandırmak için 'exit', 'quit' veya 'bye' yazın\n")
        
        # Etkileşimli CLI oturumunu başlat
        await agent.acli_app(
            user_id=user_id,
            session_id=session_id,
            user="Siz",
            emoji="🤖",
            stream=True,
            markdown=True,
            exit_on=["exit", "quit", "bye", "goodbye"]
        )

if __name__ == "__main__":
    asyncio.run(main())