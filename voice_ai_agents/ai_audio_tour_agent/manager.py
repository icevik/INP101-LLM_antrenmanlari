from __future__ import annotations

import asyncio
import time
import json
from collections.abc import Sequence

from rich.console import Console

from agents import Runner, RunResult, custom_span, gen_trace_id, trace

from agent import History, historical_agent
from agent import Culinary, culinary_agent
from agent import Culture, culture_agent
from agent import Architecture, architecture_agent
from agent import Planner, planner_agent
from agent import FinalTour, orchestrator_agent
from printer import Printer


class TurYoneticisi:
    """
    Tüm akışı yönetir
    """

    def __init__(self) -> None:
        self.console = Console()
        self.printer = Printer(self.console)

    async def run(self, query: str, interests: list, duration: str) -> None:
        trace_id = gen_trace_id()
        with trace("Tur Araştırma izi", trace_id=trace_id):
            self.printer.update_item(
                "trace_id",
                "İzi görüntüle: https://platform.openai.com/traces/{}".format(trace_id),
                is_done=True,
                hide_checkmark=True,
            )
            self.printer.update_item("start", "Tur araştırması başlatılıyor...", is_done=True)
            
            # Seçilen ilgi alanlarına göre plan al
            planner = await self._get_plan(query, interests, duration)
            
            # Araştırma sonuçlarını başlat
            research_results = {}
            
            # Süreye göre kelime limitlerini hesapla
            # Dakikada ortalama 150 kelime konuşma hızı varsayılıyor
            words_per_minute = 150
            total_words = int(duration) * words_per_minute
            words_per_section = total_words // len(interests)
            
            # Sadece seçilen ilgi alanlarını araştır
            if "Architecture" in interests:
                research_results["architecture"] = await self._get_architecture(query, interests, words_per_section)
            
            if "History" in interests:
                research_results["history"] = await self._get_history(query, interests, words_per_section)
            
            if "Culinary" in interests:
                research_results["culinary"] = await self._get_culinary(query, interests, words_per_section)
            
            if "Culture" in interests:
                research_results["culture"] = await self._get_culture(query, interests, words_per_section)
            
            # Sadece seçilen ilgi alanlarıyla final turu al
            final_tour = await self._get_final_tour(
                query, 
                interests, 
                duration, 
                research_results
            )
            
            self.printer.update_item("final_report", "", is_done=True)
            self.printer.end()

        # Seçilen ilgi alanlarına göre final tur içeriğini oluştur
        sections = []
        
        # Başlıklar olmadan seçilen ilgi alanı bölümlerini ekle
        if "Architecture" in interests:
            sections.append(final_tour.architecture)
        if "History" in interests:
            sections.append(final_tour.history)
        if "Culture" in interests:
            sections.append(final_tour.culture)
        if "Culinary" in interests:
            sections.append(final_tour.culinary)
        
        # Doğal geçişlerle final turu formatla
        final = ""
        for i, content in enumerate(sections):
            if i > 0:
                final += "\n\n"  # Bölümler arasına boşluk ekle
            final += content
            
        return final
        
    async def _get_plan(self, query: str, interests: list, duration: str) -> Planner:
        self.printer.update_item("Planner", "Kişiselleştirilmiş turunuz planlanıyor...")
        result = await Runner.run(
            planner_agent, 
            "Query: {} Interests: {} Duration: {}".format(query, ', '.join(interests), duration)
        )
        self.printer.update_item(
            "Planner",
            "Planlama tamamlandı",
            is_done=True,
        )
        return result.final_output_as(Planner)
    
    async def _get_history(self, query: str, interests: list, word_limit: int) -> History:
        self.printer.update_item("History", "Tarihi önemli noktalar araştırılıyor...")
        result = await Runner.run(
            historical_agent, 
            "Query: {} Interests: {} Word Limit: {} - {}\n\nInstructions: Sesli tur için ilgi çekici tarihi içerik oluştur. İlginç hikayelere ve kişisel bağlantılara odaklan. Konuşma tarzında ol ve yürürken duyulması ilginç olacak spesifik detaylar ekle. Mümkün olduğunca spesifik lokasyonlar ve önemli yerler ekle. İçerik doğal bir hızda konuşulduğunda yaklaşık {} kelime olmalı.".format(query, ', '.join(interests), word_limit, word_limit + 20, word_limit)
        )
        self.printer.update_item(
            "History",
            "Tarih araştırması tamamlandı",
            is_done=True,
        )
        return result.final_output_as(History)

    async def _get_architecture(self, query: str, interests: list, word_limit: int):
        self.printer.update_item("Architecture", "Mimari harikalar keşfediliyor...")
        result = await Runner.run(
            architecture_agent, 
            "Query: {} Interests: {} Word Limit: {} - {}\n\nInstructions: Sesli tur için ilgi çekici mimari içerik oluştur. Görsel açıklamalara ve ilginç tasarım detaylarına odaklan. Konuşma tarzında ol ve spesifik binaları ve benzersiz özelliklerini ekle. Ziyaretçilerin neye bakması gerektiğini ve neden önemli olduğunu açıkla. İçerik doğal bir hızda konuşulduğunda yaklaşık {} kelime olmalı.".format(query, ', '.join(interests), word_limit, word_limit + 20, word_limit)
        )
        self.printer.update_item(
            "Architecture",
            "Mimari araştırması tamamlandı",
            is_done=True,
        )
        return result.final_output_as(Architecture)
    
    async def _get_culinary(self, query: str, interests: list, word_limit: int):
        self.printer.update_item("Culinary", "Yerel lezzetler keşfediliyor...")
        result = await Runner.run(
            culinary_agent, 
            "Query: {} Interests: {} Word Limit: {} - {}\n\nInstructions: Sesli tur için ilgi çekici mutfak içeriği oluştur. Yerel özelliklere, yemek tarihine ve restoranlar ve yemekler hakkında ilginç hikayelere odaklan. Konuşma tarzında ol ve spesifik öneriler ekle. Yemeklerin lezzetlerini ve kültürel önemini açıkla. İçerik doğal bir hızda konuşulduğunda yaklaşık {} kelime olmalı.".format(query, ', '.join(interests), word_limit, word_limit + 20, word_limit)
        )
        self.printer.update_item(
            "Culinary",
            "Mutfak araştırması tamamlandı",
            is_done=True,
        )
        return result.final_output_as(Culinary)
    
    async def _get_culture(self, query: str, interests: list, word_limit: int):
        self.printer.update_item("Culture", "Kültürel önemli noktalar keşfediliyor...")
        result = await Runner.run(
            culture_agent, 
            "Query: {} Interests: {} Word Limit: {} - {}\n\nInstructions: Sesli tur için ilgi çekici kültürel içerik oluştur. Yerel geleneklere, sanata ve toplum yaşamına odaklan. Konuşma tarzında ol ve spesifik kültürel mekanları ve etkinlikleri ekle. Kültürel önemli yerlerin atmosferini ve önemini açıkla. İçerik doğal bir hızda konuşulduğunda yaklaşık {} kelime olmalı.".format(query, ', '.join(interests), word_limit, word_limit + 20, word_limit)
        )
        self.printer.update_item(
            "Culture",
            "Kültür araştırması tamamlandı",
            is_done=True,
        )
        return result.final_output_as(Culture)
    
    async def _get_final_tour(self, query: str, interests: list, duration: float, research_results: dict):
        self.printer.update_item("Final Tour", "Kişiselleştirilmiş turunuz oluşturuluyor...")
        
        # Seçilen ilgi alanlarına göre içerik bölümlerini oluştur
        content_sections = []
        for interest in interests:
            if interest.lower() in research_results:
                content_sections.append(research_results[interest.lower()].output)
        
        # Süreye göre toplam kelime sayısını hesapla
        # Dakikada ortalama 150 kelime konuşma hızı varsayılıyor
        words_per_minute = 150
        total_words = int(duration) * words_per_minute
        
        # Uygun string formatlamasıyla prompt oluştur
        prompt = (
            "Query: {}\n"
            "Seçilen İlgi Alanları: {}\n"
            "Toplam Tur Süresi (dakika): {}\n"
            "Hedef Kelime Sayısı: {}\n\n"
            "İçerik Bölümleri:\n{}\n\n"
            "Instructions: Sadece seçilen ilgi alanlarına odaklanan doğal, konuşma tarzında bir sesli tur oluştur. "
            "Ziyaretçinin yanında yürüyen, ilginç hikayeler ve içgörüler paylaşan arkadaş canlısı bir rehber gibi hissettir. "
            "Konular arasında doğal geçişler kullan ve ilgi çekici ama rahat bir hız koru. "
            "Mümkün olduğunca spesifik lokasyonlar ve önemli yerler ekle. "
            "Lokasyonlar arasında yürürken olduğu gibi doğal duraklamalar ve geçişler ekle. "
            "'yürürken', 'solunuza bakın', 'nasıl olduğuna dikkat edin' gibi ifadeler kullan. "
            "Rehber gerçekten ziyaretçinin yanındaymış gibi interaktif ve ilgi çekici yap. "
            "Sıcak bir karşılama ile başla ve doğal bir kapanış düşüncesiyle bitir. "
            "Toplam içerik doğal bir hızda konuşulduğunda yaklaşık {} kelime olmalı. "
            "Bu, turun yaklaşık {} dakika sürmesini sağlayacak."
        ).format(
            query,
            ', '.join(interests),
            duration,
            total_words,
            '\n\n'.join(content_sections),
            total_words,
            duration
        )
        
        result = await Runner.run(
            orchestrator_agent,
            prompt
        )
        
        self.printer.update_item(
            "Final Tour",
            "Final Tur Rehberi Oluşturma Tamamlandı",
            is_done=True,
        )
        return result.final_output_as(FinalTour)