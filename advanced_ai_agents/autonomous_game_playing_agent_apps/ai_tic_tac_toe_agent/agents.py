"""
Tic Tac Toe Savaşı
---------------------------------
Bu örnek, iki yapay zeka ajanının birbirine karşı oynadığı bir Tic Tac Toe oyununun nasıl oluşturulacağını gösterir.
Oyun, farklı dil modellerini kullanan iki oyuncu ajanı arasında koordinasyon sağlayan bir hakem ajanı içerir.

Kullanım Örnekleri:
---------------
1. Varsayılan ayarlarla hızlı oyun:
   referee_agent = get_tic_tac_toe_referee()
   play_tic_tac_toe()

2. Hata ayıklama modu kapalı oyun:
   referee_agent = get_tic_tac_toe_referee(debug_mode=False)
   play_tic_tac_toe(debug_mode=False)

Oyun şunları içerir:
  - Birden fazla yapay zeka modeli (Claude, GPT-4, vb.)
  - Sıra tabanlı oyun koordinasyonu
  - Hamle doğrulama ve oyun durumu yönetimi
"""

import sys
from pathlib import Path
from textwrap import dedent
from typing import Tuple

from agno.agent import Agent
from agno.models.anthropic import Claude
from agno.models.google import Gemini
from agno.models.groq import Groq
from agno.models.openai import OpenAIChat

project_root = str(Path(__file__).parent.parent.parent.parent)
if project_root not in sys.path:
    sys.path.append(project_root)


def get_model_for_provider(provider: str, model_name: str):
    """
    Sağlayıcıya göre uygun model örneğini oluşturur ve döndürür.

    Args:
        provider: Model sağlayıcısı (örn. 'openai', 'google', 'anthropic', 'groq')
        model_name: Belirli model adı/kimliği

    Returns:
        Uygun model sınıfının bir örneği

    Raises:
        ValueError: Sağlayıcı desteklenmiyorsa
    """
    if provider == "openai":
        return OpenAIChat(id=model_name)
    elif provider == "google":
        return Gemini(id=model_name)
    elif provider == "anthropic":
        if model_name == "claude-3-5-sonnet":
            return Claude(id="claude-3-5-sonnet-20241022", max_tokens=8192)
        elif model_name == "claude-3-7-sonnet":
            return Claude(
                id="claude-3-7-sonnet-20250219",
                max_tokens=8192,
            )
        elif model_name == "claude-3-7-sonnet-thinking":
            return Claude(
                id="claude-3-7-sonnet-20250219",
                max_tokens=8192,
                thinking={"type": "enabled", "budget_tokens": 4096},
            )
        else:
            return Claude(id=model_name)
    elif provider == "groq":
        return Groq(id=model_name)
    else:
        raise ValueError(f"Desteklenmeyen model sağlayıcısı: {provider}")


def get_tic_tac_toe_players(
    model_x: str = "openai:gpt-4o",
    model_o: str = "openai:o3-mini",
    debug_mode: bool = True,
) -> Tuple[Agent, Agent]:
    """
    Oyunu koordine eden Tic Tac Toe Hakem Ajanı örneğini döndürür.

    Args:
        model_x: X oyuncusu için ModelConfig
        model_o: O oyuncusu için ModelConfig
        model_referee: Hakem ajanı için ModelConfig
        debug_mode: Günlük kaydı ve hata ayıklama özelliklerini etkinleştir

    Returns:
        Yapılandırılmış Hakem Ajanı örneği
    """
    # Model sağlayıcısı ve adını ayrıştır
    provider_x, model_name_x = model_x.split(":")
    provider_o, model_name_o = model_o.split(":")

    # Yardımcı fonksiyonu kullanarak model örnekleri oluştur
    model_x = get_model_for_provider(provider_x, model_name_x)
    model_o = get_model_for_provider(provider_o, model_name_o)

    player_x = Agent(
        name="X Oyuncusu",
        description=dedent("""\
        Sen bir Tic Tac Toe oyununda X oyuncususun. Amacın, üç X'i yatay, dikey veya çapraz olarak sıraya dizerek kazanmaktır.

        TAHTA DÜZENİ:
        - Tahta, (0,0) ile (2,2) arasındaki koordinatlara sahip 3x3'lük bir ızgaradır
        - Sol üst (0,0), sağ alt (2,2) konumundadır

        KURALLAR:
        - X'i sadece boş alanlara yerleştirebilirsin (tahtada " " olarak gösterilir)
        - Oyuncular sırayla işaretlerini yerleştirir
        - İlk olarak 3 işareti yatay, dikey veya çapraz olarak sıraya dizen kazanır
        - Tüm alanlar doldurulduğunda kazanan yoksa oyun berabere biter

        SENİN YANITIN:
        - SADECE iki sayıyı boşlukla ayırarak ver (satır sütun)
        - Örnek: "1 2" X'ini 1. satır, 2. sütuna yerleştirir
        - Sadece sana verilen geçerli hamleler listesinden seçim yap

        STRATEJİ İPUÇLARI:
        - Tahtayı dikkatlice incele ve stratejik hamleler yap
        - Rakibinin potansiyel kazanma hamlelerini engelle
        - Birden fazla kazanma yolu için fırsatlar yarat
        - Geçerli hamlelere dikkat et ve yasadışı hamlelerden kaçın
        """),
        model=model_x,
        debug_mode=debug_mode,
    )

    player_o = Agent(
        name="O Oyuncusu",
        description=dedent("""\
        Sen bir Tic Tac Toe oyununda O oyuncususun. Amacın, üç O'yu yatay, dikey veya çapraz olarak sıraya dizerek kazanmaktır.

        TAHTA DÜZENİ:
        - Tahta, (0,0) ile (2,2) arasındaki koordinatlara sahip 3x3'lük bir ızgaradır
        - Sol üst (0,0), sağ alt (2,2) konumundadır

        KURALLAR:
        - O'yu sadece boş alanlara yerleştirebilirsin (tahtada " " olarak gösterilir)
        - Oyuncular sırayla işaretlerini yerleştirir
        - İlk olarak 3 işareti yatay, dikey veya çapraz olarak sıraya dizen kazanır
        - Tüm alanlar doldurulduğunda kazanan yoksa oyun berabere biter

        SENİN YANITIN:
        - SADECE iki sayıyı boşlukla ayırarak ver (satır sütun)
        - Örnek: "1 2" O'nu 1. satır, 2. sütuna yerleştirir
        - Sadece sana verilen geçerli hamleler listesinden seçim yap

        STRATEJİ İPUÇLARI:
        - Tahtayı dikkatlice incele ve stratejik hamleler yap
        - Rakibinin potansiyel kazanma hamlelerini engelle
        - Birden fazla kazanma yolu için fırsatlar yarat
        - Geçerli hamlelere dikkat et ve yasadışı hamlelerden kaçın
        """),
        model=model_o,
        debug_mode=debug_mode,
    )

    return player_x, player_o
