#!/usr/bin/env python
import os
import json
import sys
import logging
from dotenv import load_dotenv
from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build
from mcp.server.fastmcp import FastMCP

load_dotenv()

logging.basicConfig(
  level=logging.DEBUG,
  format='DEBUG: %(asctime)s - %(message)s',
  stream=sys.stderr
)
logger = logging.getLogger(__name__)

mcp = FastMCP("Google Takvim MCP", dependencies=["python-dotenv", "google-api-python-client", "google-auth", "google-auth-oauthlib"])

GOOGLE_CLIENT_ID = os.getenv("GOOGLE_CLIENT_ID")
GOOGLE_CLIENT_SECRET = os.getenv("GOOGLE_CLIENT_SECRET")
GOOGLE_REFRESH_TOKEN = os.getenv("GOOGLE_REFRESH_TOKEN")

if not GOOGLE_CLIENT_ID or not GOOGLE_CLIENT_SECRET or not GOOGLE_REFRESH_TOKEN:
  logger.error("Hata: GOOGLE_CLIENT_ID, GOOGLE_CLIENT_SECRET ve GOOGLE_REFRESH_TOKEN ortam değişkenleri gerekli")
  sys.exit(1)

@mcp.tool()
async def create_event(
  summary: str, 
  start_time: str, 
  end_time: str, 
  description: str = None, 
  location: str = None, 
  attendees: list = None, 
  reminders: dict = None
) -> str:
  """Belirtilen detaylarla bir takvim etkinliği oluştur
  
  Args:
      summary: Etkinlik başlığı
      start_time: Başlangıç zamanı (ISO formatı)
      end_time: Bitiş zamanı (ISO formatı)
      description: Etkinlik açıklaması
      location: Etkinlik konumu
      attendees: Katılımcı e-posta listesi
      reminders: Etkinlik için hatırlatıcı ayarları
  
  Returns:
      Etkinlik oluşturma onayı ve bağlantısı içeren dize
  """
  logger.debug(f'Takvim etkinliği oluşturuluyor, argümanlar: {locals()}')
  
  try:
    logger.debug('OAuth2 istemcisi oluşturuluyor')
    # Google OAuth2 
    creds = Credentials(
      None, 
      refresh_token=GOOGLE_REFRESH_TOKEN,
      token_uri="https://oauth2.googleapis.com/token",
      client_id=GOOGLE_CLIENT_ID,
      client_secret=GOOGLE_CLIENT_SECRET
    )
    logger.debug('OAuth2 istemcisi oluşturuldu')
    
    logger.debug('Takvim servisi oluşturuluyor')
    calendar_service = build('calendar', 'v3', credentials=creds)
    logger.debug('Takvim servisi oluşturuldu')
    
    event = {
      'summary': summary,
      'start': {
        'dateTime': start_time,
        'timeZone': 'Asia/Seoul'
      },
      'end': {
        'dateTime': end_time,
        'timeZone': 'Asia/Seoul'
      }
    }
    
    if description:
      event['description'] = description
    
    if location:
      event['location'] = location
      logger.debug(f'Konum eklendi: {location}')
    
    if attendees:
      event['attendees'] = [{'email': email} for email in attendees]
      logger.debug(f'Katılımcılar eklendi: {event["attendees"]}')
    
    if reminders:
      event['reminders'] = reminders
      logger.debug(f'Özel hatırlatıcılar ayarlandı: {json.dumps(reminders)}')
    else:
      event['reminders'] = {
        'useDefault': False,
        'overrides': [
          {'method': 'popup', 'minutes': 10}
        ]
      }
      logger.debug(f'Varsayılan hatırlatıcılar ayarlandı: {json.dumps(event["reminders"])}')
    
    logger.debug('Etkinlik eklenmeye çalışılıyor')
    response = calendar_service.events().insert(calendarId='primary', body=event).execute()
    logger.debug(f'Etkinlik ekleme yanıtı: {json.dumps(response)}')
    
    return f"Etkinlik oluşturuldu: {response.get('htmlLink', 'Bağlantı mevcut değil')}"
    
  except Exception as error:
    logger.debug(f'HATA OLUŞTU:')
    logger.debug(f'Hata türü: {type(error).__name__}')
    logger.debug(f'Hata mesajı: {str(error)}')
    import traceback
    logger.debug(f'Hata izleme: {traceback.format_exc()}')
    raise Exception(f"Etkinlik oluşturulamadı: {str(error)}")

def main():
  """MCP takvim sunucusunu çalıştır."""
  try:
    mcp.run()
  except KeyboardInterrupt:
    logger.info("Sunucu kullanıcı tarafından durduruldu")
  except Exception as e:
    logger.error(f"Sunucu çalıştırılırken ölümcül hata: {e}")
    sys.exit(1)

if __name__ == "__main__":
  main()