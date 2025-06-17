import asyncio
import json
import os
import sys
import uuid
from textwrap import dedent
from agno.agent import Agent 
from agno.models.openai import OpenAIChat
from agno.tools.mcp import MCPTools 
from agno.memory.v2 import Memory
from mcp import StdioServerParameters
from dotenv import load_dotenv

# Ortam değişkenlerini yükle
load_dotenv()

NOTION_TOKEN = os.getenv("NOTION_API_KEY")
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

async def main():
    print("\n========================================")
    print("      Notion MCP Terminal Ajanı")
    print("========================================\n")
    
    # Ortamdan yapılandırmayı al veya varsayılanları kullan
    notion_token = NOTION_TOKEN
    openai_api_key = OPENAI_API_KEY
    
    # Önce sayfa ID'sini iste
    if len(sys.argv) > 1:
        # Komut satırından sağlanan argümanı kullan
        page_id = sys.argv[1]
        print(f"Komut satırından sağlanan sayfa ID'si kullanılıyor: {page_id}")
    else:
        # Kullanıcıdan sayfa ID'sini iste
        print("Lütfen Notion sayfa ID'nizi girin:")
        print("(Bunu sayfa URL'nizde bulabilirsiniz, örn: https://www.notion.so/workspace/Your-Page-1f5b8a8ba283...)")
        print("ID, son tire işaretinden sonra ve herhangi bir sorgu parametresinden önceki kısımdır")
        
        user_input = input("> ")
        
        # Kullanıcı girişi boşsa, varsayılanı kullan
        if user_input.strip():
            page_id = user_input.strip()
            print(f"Sağlanan sayfa ID'si kullanılıyor: {page_id}")
        else:
            print(f"Varsayılan sayfa ID'si kullanılıyor: {page_id}")
    
    # Bu terminal oturumu için benzersiz kullanıcı ve oturum ID'leri oluştur
    user_id = f"user_{uuid.uuid4().hex[:8]}"
    session_id = f"session_{uuid.uuid4().hex[:8]}"
    print(f"Kullanıcı ID: {user_id}")
    print(f"Oturum ID: {session_id}")
    
    print("\nNotion MCP sunucusuna bağlanılıyor...\n")
    
    # MCP Araçlarını yapılandır
    server_params = StdioServerParameters(
        command="npx",
        args=["-y", "@notionhq/notion-mcp-server"],
        env={
            "OPENAPI_MCP_HEADERS": json.dumps(
                {"Authorization": f"Bearer {notion_token}", "Notion-Version": "2022-06-28"}
            )
        }
    )
    
    # MCP Araçları oturumunu başlat
    async with MCPTools(server_params=server_params) as mcp_tools:
        print("Notion MCP sunucusuna başarıyla bağlanıldı!")
        
        # Ajanı oluştur
        agent = Agent(
            name="NotionDocsAgent",
            model=OpenAIChat(id="gpt-4o", api_key=openai_api_key),
            tools=[mcp_tools],
            description="MCP üzerinden Notion belgelerini sorgulayan ve değiştiren ajan",
            instructions=dedent(f"""
                Sen, kullanıcıların Notion sayfalarıyla etkileşim kurmasına yardımcı olan uzman bir Notion asistanısın.
                
                ÖNEMLİ TALİMATLAR:
                1. MCP araçları aracılığıyla Notion belgelerine doğrudan erişimin var - bunları tam olarak kullan.
                2. Kullanıcı açıkça başka bir ID sağlamadığı sürece tüm işlemler için HER ZAMAN sayfa ID'sini kullan: {page_id}.
                3. Sayfaları güncellerken, okurken veya ararken HER ZAMAN uygun MCP araç çağrılarını kullan.
                4. Kullanıcıların Notion belgeleriyle yapabilecekleri işlemler konusunda proaktif öneriler sun.
                5. Değişiklik yaparken, ne yaptığını açıkla ve değişikliklerin yapıldığını onayla.
                6. Bir araç çağrısı başarısız olursa, sorunu açıkla ve alternatifler öner.
                
                Yardımcı olabileceğin örnek görevler:
                - Sayfa içeriğini okuma
                - Belirli bilgileri arama
                - Yeni içerik ekleme veya mevcut içeriği güncelleme
                - Listeler, tablolar ve diğer Notion blokları oluşturma
                - Sayfa yapısını açıklama
                - Belirli bloklara yorum ekleme
                
                Kullanıcının mevcut sayfa ID'si: {page_id}
            """),
            markdown=True,
            show_tool_calls=True,
            retries=3,
            memory=Memory(),  # Daha iyi çoklu oturum desteği için Memory v2'yi kullan
            add_history_to_messages=True,  # Konuşma geçmişini dahil et
            num_history_runs=5,  # Son 5 etkileşimi takip et
        )
        
        print("\n\nNotion MCP Ajanı hazır! Notion sayfalarınızla sohbet etmeye başlayın.\n")
        print("Sohbeti sonlandırmak için 'exit' veya 'quit' yazın.\n")
        
        # Bellek ve uygun oturum yönetimi ile interaktif CLI oturumunu başlat
        await agent.acli_app(
            user_id=user_id,
            session_id=session_id,
            user="Sen",
            emoji="🤖",
            stream=True,
            markdown=True,
            exit_on=["exit", "quit", "bye", "goodbye"]
        )

if __name__ == "__main__":
    asyncio.run(main())