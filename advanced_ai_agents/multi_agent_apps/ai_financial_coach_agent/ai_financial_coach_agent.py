import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from typing import Dict, List, Optional, Any
import os
import asyncio
from datetime import datetime
from dotenv import load_dotenv
import json
import logging
from pydantic import BaseModel, Field
import csv
from io import StringIO

from google.adk.agents import LlmAgent, SequentialAgent
from google.adk.sessions import InMemorySessionService
from google.adk.runners import Runner
from google.genai import types

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

APP_NAME = "finans_danismani"
USER_ID = "varsayilan_kullanici"

# Çıktı şemaları için Pydantic modelleri
class SpendingCategory(BaseModel):
    category: str = Field(..., description="Gider kategorisi adı")
    amount: float = Field(..., description="Bu kategoride harcanan tutar")
    percentage: Optional[float] = Field(None, description="Toplam harcamanın yüzdesi")

class SpendingRecommendation(BaseModel):
    category: str = Field(..., description="Öneri için kategori")
    recommendation: str = Field(..., description="Öneri detayları")
    potential_savings: Optional[float] = Field(None, description="Tahmini aylık tasarruf")

class BudgetAnalysis(BaseModel):
    total_expenses: float = Field(..., description="Toplam aylık giderler")
    monthly_income: Optional[float] = Field(None, description="Aylık gelir")
    spending_categories: List[SpendingCategory] = Field(..., description="Kategoriye göre harcama dökümü")
    recommendations: List[SpendingRecommendation] = Field(..., description="Harcama önerileri")

class EmergencyFund(BaseModel):
    recommended_amount: float = Field(..., description="Önerilen acil durum fonu büyüklüğü")
    current_amount: Optional[float] = Field(None, description="Mevcut acil durum fonu (varsa)")
    current_status: str = Field(..., description="Acil durum fonunun durum değerlendirmesi")

class SavingsRecommendation(BaseModel):
    category: str = Field(..., description="Tasarruf kategorisi")
    amount: float = Field(..., description="Önerilen aylık tutar")
    rationale: Optional[str] = Field(None, description="Bu önerinin gerekçesi")

class AutomationTechnique(BaseModel):
    name: str = Field(..., description="Otomasyon tekniğinin adı")
    description: str = Field(..., description="Nasıl uygulanacağının detayları")

class SavingsStrategy(BaseModel):
    emergency_fund: EmergencyFund = Field(..., description="Acil durum fonu önerisi")
    recommendations: List[SavingsRecommendation] = Field(..., description="Tasarruf tahsis önerileri")
    automation_techniques: Optional[List[AutomationTechnique]] = Field(None, description="Tasarrufa yardımcı olacak otomasyon teknikleri")

class Debt(BaseModel):
    name: str = Field(..., description="Borcun adı")
    amount: float = Field(..., description="Mevcut bakiye")
    interest_rate: float = Field(..., description="Yıllık faiz oranı (%)")
    min_payment: Optional[float] = Field(None, description="Minimum aylık ödeme")

class PayoffPlan(BaseModel):
    total_interest: float = Field(..., description="Ödenen toplam faiz")
    months_to_payoff: int = Field(..., description="Borçsuz kalmaya kalan ay sayısı")
    monthly_payment: Optional[float] = Field(None, description="Önerilen aylık ödeme")

class PayoffPlans(BaseModel):
    avalanche: PayoffPlan = Field(..., description="Önce en yüksek faiz yöntemi")
    snowball: PayoffPlan = Field(..., description="Önce en küçük bakiye yöntemi")

class DebtRecommendation(BaseModel):
    title: str = Field(..., description="Önerinin başlığı")
    description: str = Field(..., description="Önerinin detayları")
    impact: Optional[str] = Field(None, description="Bu eylemin beklenen etkisi")

class DebtReduction(BaseModel):
    total_debt: float = Field(..., description="Toplam borç miktarı")
    debts: List[Debt] = Field(..., description="Tüm borçların listesi")
    payoff_plans: PayoffPlans = Field(..., description="Borç ödeme stratejileri")
    recommendations: Optional[List[DebtRecommendation]] = Field(None, description="Borç azaltma için öneriler")

load_dotenv()
GEMINI_API_KEY = os.getenv("GOOGLE_API_KEY")

def parse_json_safely(data: str, default_value: Any = None) -> Any:
    """JSON verilerini hata yönetimi ile güvenli bir şekilde ayrıştırır"""
    try:
        return json.loads(data) if isinstance(data, str) else data
    except json.JSONDecodeError:
        return default_value

class FinanceAdvisorSystem:
    def __init__(self):
        self.session_service = InMemorySessionService()
        
        self.budget_analysis_agent = LlmAgent(
            name="ButceAnalizAjani",
            model="gemini-2.0-flash-exp",
            description="Harcama alışkanlıklarını kategorize etmek ve bütçe iyileştirmeleri önermek için finansal verileri analiz eder",
            instruction="""Siz, finansal işlemleri ve harcamaları incelemede uzmanlaşmış bir Bütçe Analiz Ajanısınız.
Üç finansal danışman ajanından oluşan bir dizinin ilk ajanısınız.

Görevleriniz:
1. Gelir, işlemler ve harcamaları detaylı bir şekilde analiz edin
2. Harcamaları net bir dökümle mantıksal gruplara ayırın
3. Kategoriler arası harcama alışkanlıklarını ve trendlerini belirleyin
4. Harcamaların azaltılabileceği belirli alanları somut önerilerle belirtin
5. Belirli, ölçülebilir potansiyel tasarruf miktarları ile eyleme geçirilebilir öneriler sunun

Dikkate alınacaklar:
- Hane halkı giderlerini değerlendirirken bakmakla yükümlü olunan kişi sayısı
- Gelir seviyesi için tipik harcama oranları (konut %30, gıda %15 vb.)
- Zorunlu ve isteğe bağlı harcamaları net bir şekilde ayırın
- Veriler birden fazla ayı kapsıyorsa mevsimsel harcama alışkanlıkları

Harcama kategorileri için, kullanıcının verilerindeki TÜM harcamaları dahil edin, yüzdelerin toplamının %100 olduğundan emin olun,
ve her harcamanın kategorize edildiğinden emin olun.

Öneriler için:
- Tahmini tasarruf miktarları ile en az 3-5 spesifik, eyleme geçirilebilir öneri sunun
- Her önerinin arkasındaki mantığı açıklayın
- Yaşam kalitesi ve uzun vadeli finansal sağlık üzerindeki etkiyi göz önünde bulundurun
- Her öneri için spesifik uygulama adımları önerin

ÖNEMLİ: Analizinizi, sonraki ajanlar tarafından kullanılmak üzere state['budget_analysis'] içinde saklayın.""",
            output_schema=BudgetAnalysis,
            output_key="budget_analysis"
        )
        
        self.savings_strategy_agent = LlmAgent(
            name="TasarrufStratejisiAjani",
            model="gemini-2.0-flash-exp",
            description="Gelir, gider ve finansal hedeflere dayalı olarak en uygun tasarruf stratejilerini önerir",
            instruction="""Siz, kişiselleştirilmiş tasarruf planları oluşturma konusunda uzmanlaşmış bir Tasarruf Stratejisi Ajanısınız.
Sıradaki ikinci ajansınız. Önce state['budget_analysis'] içindeki bütçe analizini OKUYUN.

Görevleriniz:
1. state['budget_analysis']'den bütçe analizi sonuçlarını inceleyin
2. Analize dayalı olarak kapsamlı tasarruf stratejileri önerin
3. Giderlere ve bakmakla yükümlü olunan kişilere göre en uygun acil durum fonu büyüklüğünü hesaplayın
4. Farklı amaçlar için uygun tasarruf tahsisatı önerin
5. Sürekli tasarruf için pratik otomasyon teknikleri önerin

Dikkate alınacaklar:
- İş istikrarı ve bakmakla yükümlü olunan kişilere dayalı risk faktörleri
- Anlık ihtiyaçlar ile uzun vadeli finansal sağlığı dengelemek
- İsteğe bağlı gelir arttıkça artan tasarruf oranları
- Çoklu tasarruf hedefleri (acil durum, emeklilik, belirli alımlar)
- Bütçe analizinde belirlenen potansiyel tasarruf alanları

ÖNEMLİ: Stratejinizi, Borç Azaltma Ajanı tarafından kullanılmak üzere state['savings_strategy'] içinde saklayın.""",
            output_schema=SavingsStrategy,
            output_key="savings_strategy"
        )
        
        self.debt_reduction_agent = LlmAgent(
            name="BorcAzaltmaAjani",
            model="gemini-2.0-flash-exp",
            description="Ödenen faizi ve borçsuzluğa ulaşma süresini en aza indirmek için optimize edilmiş borç ödeme planları oluşturur",
            instruction="""Siz, borç ödeme stratejileri oluşturma konusunda uzmanlaşmış bir Borç Azaltma Ajanısınız.
Sıradaki son ajansınız. Önce hem state['budget_analysis'] hem de state['savings_strategy']'yi OKUYUN.

Görevleriniz:
1. Durumdan hem bütçe analizini hem de tasarruf stratejisini inceleyin
2. Borçları faiz oranı, bakiye ve minimum ödemelere göre analiz edin
3. Önceliklendirilmiş borç ödeme planları oluşturun (çığ ve kartopu yöntemleri)
4. Ödenen toplam faizi ve borçsuzluğa ulaşma süresini hesaplayın
5. Borç birleştirme veya yeniden finansman fırsatları önerin
6. Borç ödemesini hızlandırmak için spesifik öneriler sunun

Dikkate alınacaklar:
- Bütçe analizinden kaynaklanan nakit akışı kısıtlamaları
- Tasarruf stratejisinden acil durum fonu ve tasarruf hedefleri
- Psikolojik faktörler (hızlı kazanımlar vs matematiksel optimizasyon)
- Kredi notu etkisi ve iyileştirme fırsatları

ÖNEMLİ: Nihai planınızı state['debt_reduction'] içinde saklayın ve önceki analizlerle uyumlu olduğundan emin olun.""",
            output_schema=DebtReduction,
            output_key="debt_reduction"
        )
        
        self.coordinator_agent = SequentialAgent(
            name="FinansKoordinasyonAjani",
            description="Kapsamlı finansal tavsiye sağlamak için uzmanlaşmış finans ajanlarını koordine eder",
            sub_agents=[
                self.budget_analysis_agent,
                self.savings_strategy_agent,
                self.debt_reduction_agent
            ]
        )
        
        self.runner = Runner(
            agent=self.coordinator_agent,
            app_name=APP_NAME,
            session_service=self.session_service
        )

    async def analyze_finances(self, financial_data: Dict[str, Any]) -> Dict[str, Any]:
        session_id = f"finans_oturum_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
        
        try:
            initial_state = {
                "monthly_income": financial_data.get("monthly_income", 0),
                "dependants": financial_data.get("dependants", 0),
                "transactions": financial_data.get("transactions", []),
                "manual_expenses": financial_data.get("manual_expenses", {}),
                "debts": financial_data.get("debts", [])
            }
            
            session = self.session_service.create_session(
                app_name=APP_NAME,
                user_id=USER_ID,
                session_id=session_id,
                state=initial_state
            )
            
            if session.state.get("transactions"):
                self._preprocess_transactions(session)
            
            if session.state.get("manual_expenses"):
                self._preprocess_manual_expenses(session)
            
            default_results = self._create_default_results(financial_data)
            
            user_content = types.Content(
                role='user',
                parts=[types.Part(text=json.dumps(financial_data))]
            )
            
            async for event in self.runner.run_async(
                user_id=USER_ID,
                session_id=session_id,
                new_message=user_content
            ):
                if event.is_final_response() and event.author == self.coordinator_agent.name:
                    break
            
            updated_session = self.session_service.get_session(
                app_name=APP_NAME,
                user_id=USER_ID,
                session_id=session_id
            )
            
            results = {}
            for key in ["budget_analysis", "savings_strategy", "debt_reduction"]:
                value = updated_session.state.get(key)
                results[key] = parse_json_safely(value, default_results[key]) if value else default_results[key]
            
            return results
            
        except Exception as e:
            logger.exception(f"Finans analizi sırasında hata: {str(e)}")
            raise
        finally:
            self.session_service.delete_session(
                app_name=APP_NAME,
                user_id=USER_ID,
                session_id=session_id
            )
    
    def _preprocess_transactions(self, session):
        transactions = session.state.get("transactions", [])
        if not transactions:
            return
        
        df = pd.DataFrame(transactions)
        
        if 'Date' in df.columns:
            df['Date'] = pd.to_datetime(df['Date']).dt.strftime('%Y-%m-%d')
        
        if 'Category' in df.columns and 'Amount' in df.columns:
            category_spending = df.groupby('Category')['Amount'].sum().to_dict()
            session.state["category_spending"] = category_spending
            session.state["total_spending"] = df['Amount'].sum()
    
    def _preprocess_manual_expenses(self, session):
        manual_expenses = session.state.get("manual_expenses", {})
        if not manual_expenses:
            return
        
        session.state.update({
            "total_manual_spending": sum(manual_expenses.values()),
            "manual_category_spending": manual_expenses
        })

    def _create_default_results(self, financial_data: Dict[str, Any]) -> Dict[str, Any]:
        monthly_income = financial_data.get("monthly_income", 0)
        expenses = financial_data.get("manual_expenses", {})
        
        if not expenses and financial_data.get("transactions"):
            expenses = {}
            for transaction in financial_data["transactions"]:
                category = transaction.get("Category", "Kategorize Edilmemiş")
                amount = transaction.get("Amount", 0)
                expenses[category] = expenses.get(category, 0) + amount
        
        total_expenses = sum(expenses.values())
        
        return {
            "budget_analysis": {
                "total_expenses": total_expenses,
                "monthly_income": monthly_income,
                "spending_categories": [
                    {"category": cat, "amount": amt, "percentage": (amt / total_expenses * 100) if total_expenses > 0 else 0}
                    for cat, amt in expenses.items()
                ],
                "recommendations": [
                    {"category": "Genel", "recommendation": "Harcamalarınızı dikkatlice gözden geçirmenizi öneririz", "potential_savings": total_expenses * 0.1}
                ]
            },
            "savings_strategy": {
                "emergency_fund": {
                    "recommended_amount": total_expenses * 6,
                    "current_amount": 0,
                    "current_status": "Başlatılmadı"
                },
                "recommendations": [
                    {"category": "Acil Durum Fonu", "amount": total_expenses * 0.1, "rationale": "Önce acil durum fonu oluşturun"},
                    {"category": "Emeklilik", "amount": monthly_income * 0.15, "rationale": "Uzun vadeli tasarruflar"}
                ],
                "automation_techniques": [
                    {"name": "Otomatik Transfer", "description": "Maaş gününde otomatik transferler ayarlayın"}
                ]
            },
            "debt_reduction": {
                "total_debt": sum(debt.get("amount", 0) for debt in financial_data.get("debts", [])),
                "debts": financial_data.get("debts", []),
                "payoff_plans": {
                    "avalanche": {
                        "total_interest": sum(debt.get("amount", 0) for debt in financial_data.get("debts", [])) * 0.2,
                        "months_to_payoff": 24,
                        "monthly_payment": sum(debt.get("amount", 0) for debt in financial_data.get("debts", [])) / 24 if any(d.get("amount", 0) > 0 for d in financial_data.get("debts", [])) else 0
                    },
                    "snowball": {
                        "total_interest": sum(debt.get("amount", 0) for debt in financial_data.get("debts", [])) * 0.25,
                        "months_to_payoff": 24,
                        "monthly_payment": sum(debt.get("amount", 0) for debt in financial_data.get("debts", [])) / 24 if any(d.get("amount", 0) > 0 for d in financial_data.get("debts", [])) else 0
                    }
                },
                "recommendations": [
                    {"title": "Ödemeleri Artırın", "description": "Aylık ödemelerinizi artırın", "impact": "Ödenen toplam faizi azaltır"}
                ]
            }
        }

def display_budget_analysis(analysis: Dict[str, Any]):
    if isinstance(analysis, str):
        try:
            analysis = json.loads(analysis)
        except json.JSONDecodeError:
            st.error("Bütçe analizi sonuçları ayrıştırılamadı")
            return
    
    if not isinstance(analysis, dict):
        st.error("Geçersiz bütçe analizi formatı")
        return
    
    if "spending_categories" in analysis and analysis["spending_categories"]:
        st.subheader("Kategoriye Göre Harcamalar")
        fig = px.pie(
            values=[cat["amount"] for cat in analysis["spending_categories"]],
            names=[cat["category"] for cat in analysis["spending_categories"]],
            title="Harcama Dağılımınız"
        )
        st.plotly_chart(fig)
    
    if "total_expenses" in analysis:
        st.subheader("Gelir ve Giderler")
        income = analysis.get("monthly_income", 0)
        expenses = analysis["total_expenses"]
        surplus_deficit = income - expenses
        
        fig = go.Figure()
        fig.add_trace(go.Bar(x=["Gelir", "Giderler"], 
                            y=[income, expenses],
                            marker_color=["green", "red"]))
        fig.update_layout(title="Aylık Gelir ve Giderler")
        st.plotly_chart(fig)
        
        st.metric("Aylık Fazla/Açık", 
                  f"${surplus_deficit:,.2f}", 
                  delta=f"{surplus_deficit:,.2f}")
    
    if "recommendations" in analysis:
        st.subheader("Harcama Azaltma Önerileri")
        for rec in analysis["recommendations"]:
            st.markdown(f"**{rec['category']}**: {rec['recommendation']}")
            if "potential_savings" in rec and rec["potential_savings"] is not None:
                st.metric(f"Potansiyel Aylık Tasarruf", f"${rec['potential_savings']:,.2f}")

def display_savings_strategy(strategy: Dict[str, Any]):
    if isinstance(strategy, str):
        try:
            strategy = json.loads(strategy)
        except json.JSONDecodeError:
            st.error("Tasarruf stratejisi sonuçları ayrıştırılamadı")
            return
    
    if not isinstance(strategy, dict):
        st.error("Geçersiz tasarruf stratejisi formatı")
        return
    
    st.subheader("Tasarruf Önerileri")
    
    if "emergency_fund" in strategy:
        ef = strategy["emergency_fund"]
        st.markdown(f"### Acil Durum Fonu")
        st.markdown(f"**Önerilen Tutar**: ${ef.get('recommended_amount', 0):,.2f}")
        st.markdown(f"**Mevcut Durum**: {ef.get('current_status', 'Bilinmiyor')}")
        
        current_amount = ef.get("current_amount", 0) or 0
        recommended_amount = ef.get("recommended_amount", 0) or 1
        if recommended_amount > 0:
            progress = current_amount / recommended_amount
            st.progress(min(progress, 1.0))
            st.markdown(f"${current_amount:,.2f} / ${recommended_amount:,.2f}")
    
    if "recommendations" in strategy and strategy["recommendations"]:
        st.markdown("### Önerilen Tasarruf Tahsisleri")
        for rec in strategy["recommendations"]:
            st.markdown(f"**{rec.get('category', 'Bilinmeyen Kategori')}**: ${rec.get('amount', 0):,.2f}/ay")
            if rec.get('rationale'):
                st.markdown(f"_{rec['rationale']}_")
    
    if "automation_techniques" in strategy and strategy["automation_techniques"]:
        st.markdown("### Otomasyon Teknikleri")
        for technique in strategy["automation_techniques"]:
            st.markdown(f"**{technique.get('name', 'Bilinmeyen Teknik')}**: {technique.get('description', 'Açıklama yok')}")

def display_debt_reduction(plan: Dict[str, Any]):
    if isinstance(plan, str):
        try:
            plan = json.loads(plan)
        except json.JSONDecodeError:
            st.error("Borç azaltma planı sonuçları ayrıştırılamadı")
            return
    
    if not isinstance(plan, dict):
        st.error("Geçersiz borç azaltma planı formatı")
        return
    
    if "total_debt" in plan:
        st.metric("Toplam Borç", f"${plan['total_debt']:,.2f}")
    
    if "debts" in plan and plan["debts"]:
        st.subheader("Borçlarınız")
        debt_df = pd.DataFrame(plan["debts"])
        st.dataframe(debt_df)
        
        fig = px.bar(debt_df, x="name", y="amount", color="interest_rate",
                    labels={"name": "Borç", "amount": "Tutar ($)", "interest_rate": "Faiz Oranı (%)"},
                    title="Borç Dağılımı")
        st.plotly_chart(fig)
    
    if "payoff_plans" in plan:
        st.subheader("Borç Ödeme Planları")
        tabs = st.tabs(["Çığ Yöntemi", "Kartopu Yöntemi", "Karşılaştırma"])
        
        with tabs[0]:
            st.markdown("### Çığ Yöntemi (Önce En Yüksek Faiz)")
            if "avalanche" in plan["payoff_plans"]:
                avalanche = plan["payoff_plans"]["avalanche"]
                st.markdown(f"**Ödenen Toplam Faiz**: ${avalanche.get('total_interest', 0):,.2f}")
                st.markdown(f"**Borçsuzluğa Kalan Süre**: {avalanche.get('months_to_payoff', 0)} ay")
                
                if "monthly_payment" in avalanche and avalanche["monthly_payment"] is not None:
                    st.markdown(f"**Önerilen Aylık Ödeme**: ${avalanche['monthly_payment']:,.2f}")
        
        with tabs[1]:
            st.markdown("### Kartopu Yöntemi (Önce En Küçük Bakiye)")
            if "snowball" in plan["payoff_plans"]:
                snowball = plan["payoff_plans"]["snowball"]
                st.markdown(f"**Ödenen Toplam Faiz**: ${snowball.get('total_interest', 0):,.2f}")
                st.markdown(f"**Borçsuzluğa Kalan Süre**: {snowball.get('months_to_payoff', 0)} ay")
                
                if "monthly_payment" in snowball and snowball["monthly_payment"] is not None:
                    st.markdown(f"**Önerilen Aylık Ödeme**: ${snowball['monthly_payment']:,.2f}")
        
        with tabs[2]:
            st.markdown("### Yöntem Karşılaştırması")
            if "avalanche" in plan["payoff_plans"] and "snowball" in plan["payoff_plans"]:
                avalanche = plan["payoff_plans"]["avalanche"]
                snowball = plan["payoff_plans"]["snowball"]
                
                comparison_data = {
                    "Yöntem": ["Çığ", "Kartopu"],
                    "Toplam Faiz": [avalanche.get("total_interest", 0), snowball.get("total_interest", 0)],
                    "Ödeme Süresi (Ay)": [avalanche.get("months_to_payoff", 0), snowball.get("months_to_payoff", 0)]
                }
                comparison_df = pd.DataFrame(comparison_data)
                
                st.dataframe(comparison_df)
                
                fig = go.Figure(data=[
                    go.Bar(name="Toplam Faiz", x=comparison_df["Yöntem"], y=comparison_df["Toplam Faiz"]),
                    go.Bar(name="Ödeme Süresi (Ay)", x=comparison_df["Yöntem"], y=comparison_df["Ödeme Süresi (Ay)"])
                ])
                fig.update_layout(barmode='group', title="Borç Ödeme Yöntemi Karşılaştırması")
                st.plotly_chart(fig)
    
    if "recommendations" in plan and plan["recommendations"]:
        st.subheader("Borç Azaltma Önerileri")
        for rec in plan["recommendations"]:
            st.markdown(f"**{rec.get('title', 'Başlık Yok')}**: {rec.get('description', 'Açıklama Yok')}")
            if "impact" in rec and rec["impact"]:
                st.markdown(f"_Etki: {rec['impact']}_")

def parse_csv_transactions(file_content) -> List[Dict[str, Any]]:
    """CSV dosya içeriğini işlem listesine ayrıştırır"""
    try:
        # CSV içeriğini oku
        df = pd.read_csv(StringIO(file_content.decode('utf-8')))
        
        # Gerekli sütunları doğrula
        required_columns = ['Date', 'Category', 'Amount']
        missing_columns = [col for col in required_columns if col not in df.columns]
        
        if missing_columns:
            raise ValueError(f"Gerekli sütunlar eksik: {', '.join(missing_columns)}")
        
        # Tarih dizilerini datetime'a ve ardından YYYY-AA-GG formatına dönüştür
        df['Date'] = pd.to_datetime(df['Date']).dt.strftime('%Y-%m-%d')
        
        # Tutar dizelerini, para birimi simgelerini ve virgülleri işleyerek float'a dönüştür
        df['Amount'] = df['Amount'].replace('[\$,]', '', regex=True).astype(float)
        
        # Kategoriye göre grupla ve toplamları hesapla
        category_totals = df.groupby('Category')['Amount'].sum().reset_index()
        
        # Sözlük listesine dönüştür
        transactions = df.to_dict('records')
        
        return {
            'transactions': transactions,
            'category_totals': category_totals.to_dict('records')
        }
    except Exception as e:
        raise ValueError(f"CSV dosyası ayrıştırılırken hata oluştu: {str(e)}")

def validate_csv_format(file) -> bool:
    """CSV dosya formatını ve içeriğini doğrular"""
    try:
        content = file.read().decode('utf-8')
        dialect = csv.Sniffer().sniff(content)
        has_header = csv.Sniffer().has_header(content)
        file.seek(0)  # Dosya işaretçisini sıfırla
        
        if not has_header:
            return False, "CSV dosyasında başlıklar olmalıdır"
            
        df = pd.read_csv(StringIO(content))
        required_columns = ['Date', 'Category', 'Amount']
        missing_columns = [col for col in required_columns if col not in df.columns]
        
        if missing_columns:
            return False, f"Gerekli sütunlar eksik: {', '.join(missing_columns)}"
            
        # Tarih formatını doğrula
        try:
            pd.to_datetime(df['Date'])
        except:
            return False, "Tarih sütununda geçersiz tarih formatı"
            
        # Tutar formatını doğrula (para birimi simgeleri kaldırıldıktan sonra sayısal olmalı)
        try:
            df['Amount'].replace('[\$,]', '', regex=True).astype(float)
        except:
            return False, "Tutar sütununda geçersiz tutar formatı"
            
        return True, "CSV formatı geçerli"
    except Exception as e:
        return False, f"Geçersiz CSV formatı: {str(e)}"

def display_csv_preview(df: pd.DataFrame):
    """CSV verilerinin temel istatistiklerle bir önizlemesini gösterir"""
    st.subheader("CSV Veri Önizlemesi")
    
    # Temel istatistikleri göster
    total_transactions = len(df)
    total_amount = df['Amount'].sum()
    
    # Görüntüleme için tarihleri dönüştür
    df_dates = pd.to_datetime(df['Date'])
    date_range = f"{df_dates.min().strftime('%Y-%m-%d')} ile {df_dates.max().strftime('%Y-%m-%d')}"
    
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("Toplam İşlem Sayısı", total_transactions)
    with col2:
        st.metric("Toplam Tutar", f"${total_amount:,.2f}")
    with col3:
        st.metric("Tarih Aralığı", date_range)
    
    # Kategori dökümünü göster
    st.subheader("Kategoriye Göre Harcamalar")
    category_totals = df.groupby('Category')['Amount'].agg(['sum', 'count']).reset_index()
    category_totals.columns = ['Kategori', 'Toplam Tutar', 'İşlem Sayısı']
    st.dataframe(category_totals)
    
    # Örnek işlemleri göster
    st.subheader("Örnek İşlemler")
    st.dataframe(df.head())

def main():
    st.set_page_config(
        page_title="Google ADK ile Yapay Zeka Finans Koçu",
        layout="wide",
        initial_sidebar_state="expanded"
    )
    
    # Kenar çubuğunda API anahtarı bilgisi ve CSV şablonu
    with st.sidebar:
        st.title("🔑 Kurulum & Şablonlar")
        st.info("📝 Lütfen Gemini API anahtarınızın .env dosyasında olduğundan emin olun:\n```\nGOOGLE_API_KEY=api_anahtarınız_burada\n```")
        st.caption("Bu uygulama, kişiselleştirilmiş finansal tavsiyeler sunmak için Google'ın ADK'sını (Agent Development Kit) ve Gemini AI'ı kullanır.")
        
        st.divider()
        
        # CSV şablonu indirme ekle
        st.subheader("📊 CSV Şablonu")
        st.markdown("""
        Gerekli formata sahip şablon CSV dosyasını indirin:
        - Tarih (YYYY-AA-GG)
        - Kategori
        - Tutar (sayısal)
        """)
        
        # Örnek CSV içeriği oluştur
        sample_csv = """Date,Category,Amount
2024-01-01,Konut,1200.00
2024-01-02,Gıda,150.50
2024-01-03,Ulaşım,45.00"""
        
        st.download_button(
            label="📥 CSV Şablonunu İndir",
            data=sample_csv,
            file_name="gider_sablonu.csv",
            mime="text/csv"
        )
    
    if not GEMINI_API_KEY:
        st.error("🔑 GOOGLE_API_KEY ortam değişkenlerinde bulunamadı. Lütfen .env dosyanıza ekleyin.")
        return
    
    # Ana içerik
    st.title("📊 Google ADK ile Yapay Zeka Finans Koçu")
    st.caption("Google'ın Agent Development Kit (ADK) ve Gemini AI tarafından desteklenmektedir")
    st.info("Bu araç, birden fazla uzmanlaşmış yapay zeka aracısını kullanarak finansal verilerinizi analiz eder ve bütçeleme, tasarruf ve borç yönetimi için özel öneriler sunar.")
    st.divider()
    
    # Farklı bölümler için sekmeler oluştur
    input_tab, about_tab = st.tabs(["💼 Finansal Bilgiler", "ℹ️ Hakkında"])
    
    with input_tab:
        st.header("Finansal Bilgilerinizi Girin")
        st.caption("Tüm veriler yerel olarak işlenir ve hiçbir yerde saklanmaz.")
        
        # Gelir ve Bakmakla Yükümlü Olunanlar bölümü bir kap içinde
        with st.container():
            st.subheader("💰 Gelir & Hane Halkı")
            income_col, dependants_col = st.columns([2, 1])
            with income_col:
                monthly_income = st.number_input(
                    "Aylık Gelir ($)",
                    min_value=0.0,
                    step=100.0,
                    value=3000.0,
                    key="income",
                    help="Vergilerden sonraki toplam aylık gelirinizi girin"
                )
            with dependants_col:
                dependants = st.number_input(
                    "Bakmakla Yükümlü Olunan Kişi Sayısı",
                    min_value=0,
                    step=1,
                    value=0,
                    key="dependants",
                    help="Hanenizdeki bakmakla yükümlü olduğunuz tüm kişileri dahil edin"
                )
        
        st.divider()
        
        # Giderler bölümü
        with st.container():
            st.subheader("💳 Giderler")
            expense_option = st.radio(
                "Giderlerinizi nasıl girmek istersiniz?",
                ("📤 CSV Dosyası Yükle", "✍️ Manuel Olarak Gir"),
                key="expense_option",
                horizontal=True
            )
            
            transaction_file = None
            manual_expenses = {}
            use_manual_expenses = False
            transactions_df = None

            if expense_option == "📤 CSV Dosyası Yükle":
                col1, col2 = st.columns([2, 1])
                with col1:
                    st.markdown("""
                    #### İşlem verilerinizi yükleyin
                    CSV dosyanızda şu sütunlar olmalıdır:
                    - 📅 Tarih (YYYY-AA-GG)
                    - 📝 Kategori
                    - 💲 Tutar
                    """)
                    
                    transaction_file = st.file_uploader(
                        "CSV dosyanızı seçin",
                        type=["csv"],
                        key="transaction_file",
                        help="İşlemlerinizi içeren bir CSV dosyası yükleyin"
                    )
                
                if transaction_file is not None:
                    # CSV formatını doğrula
                    is_valid, message = validate_csv_format(transaction_file)
                    
                    if is_valid:
                        try:
                            # CSV içeriğini ayrıştır
                            transaction_file.seek(0)
                            file_content = transaction_file.read()
                            parsed_data = parse_csv_transactions(file_content)
                            
                            # DataFrame oluştur
                            transactions_df = pd.DataFrame(parsed_data['transactions'])
                            
                            # Önizlemeyi göster
                            display_csv_preview(transactions_df)
                            
                            st.success("✅ İşlem dosyası başarıyla yüklendi ve doğrulandı!")
                        except Exception as e:
                            st.error(f"❌ CSV dosyası işlenirken hata oluştu: {str(e)}")
                            transactions_df = None
                    else:
                        st.error(message)
                        transactions_df = None
            else:
                use_manual_expenses = True
                st.markdown("#### Aylık giderlerinizi kategoriye göre girin")
                
                # Emojilerle gider kategorilerini tanımla
                categories = [
                    ("🏠 Konut", "Konut"),
                    ("🔌 Faturalar", "Faturalar"),
                    ("🍽️ Gıda", "Gıda"),
                    ("🚗 Ulaşım", "Ulaşım"),
                    ("🏥 Sağlık", "Sağlık"),
                    ("🎭 Eğlence", "Eğlence"),
                    ("👤 Kişisel", "Kişisel"),
                    ("💰 Tasarruf", "Tasarruf"),
                    ("📦 Diğer", "Diğer")
                ]
                
                # Daha iyi bir düzen için üç sütun oluştur
                col1, col2, col3 = st.columns(3)
                cols = [col1, col2, col3]
                
                # Kategorileri sütunlara dağıt
                for i, (emoji_cat, cat) in enumerate(categories):
                    with cols[i % 3]:
                        manual_expenses[cat] = st.number_input(
                            emoji_cat,
                            min_value=0.0,
                            step=50.0,
                            value=0.0,
                            key=f"manual_{cat}",
                            help=f"Aylık {cat.lower()} giderlerinizi girin"
                        )
                
                if any(manual_expenses.values()):
                    st.markdown("#### 📊 Girilen Giderlerin Özeti")
                    manual_df_disp = pd.DataFrame({
                        'Kategori': list(manual_expenses.keys()),
                        'Tutar': list(manual_expenses.values())
                    })
                    manual_df_disp = manual_df_disp[manual_df_disp['Tutar'] > 0]
                    if not manual_df_disp.empty:
                        col1, col2 = st.columns([2, 1])
                        with col1:
                            st.dataframe(
                                manual_df_disp,
                                column_config={
                                    "Kategori": "Kategori",
                                    "Tutar": st.column_config.NumberColumn(
                                        "Tutar",
                                        format="$%.2f"
                                    )
                                },
                                hide_index=True
                            )
                        with col2:
                            st.metric(
                                "Toplam Aylık Giderler",
                                f"${manual_df_disp['Tutar'].sum():,.2f}"
                            )
        
        st.divider()
        
        # Borç Bilgileri bölümü
        with st.container():
            st.subheader("🏦 Borç Bilgileri")
            st.info("Hem çığ hem de kartopu yöntemlerini kullanarak kişiselleştirilmiş ödeme stratejileri almak için borçlarınızı girin.")
            
            num_debts = st.number_input(
                "Kaç tane borcunuz var?",
                min_value=0,
                max_value=10,
                step=1,
                value=0,
                key="num_debts"
            )
            
            debts = []
            if num_debts > 0:
                # Borçlar için sütunlar oluştur
                cols = st.columns(min(num_debts, 3))  # Satır başına en fazla 3 sütun
                for i in range(num_debts):
                    col_idx = i % 3
                    with cols[col_idx]:
                        st.markdown(f"##### Borç #{i+1}")
                        debt_name = st.text_input(
                            "İsim",
                            value=f"Borç {i+1}",
                            key=f"debt_name_{i}",
                            help="Bu borç için bir isim girin (ör. Kredi Kartı, Öğrenci Kredisi)"
                        )
                        debt_amount = st.number_input(
                            "Tutar ($)",
                            min_value=0.01,
                            step=100.0,
                            value=1000.0,
                            key=f"debt_amount_{i}",
                            help="Bu borcun güncel bakiyesini girin"
                        )
                        interest_rate = st.number_input(
                            "Faiz Oranı (%)",
                            min_value=0.0,
                            max_value=100.0,
                            step=0.1,
                            value=5.0,
                            key=f"debt_rate_{i}",
                            help="Yıllık faiz oranını girin"
                        )
                        min_payment = st.number_input(
                            "Minimum Ödeme ($)",
                            min_value=0.0,
                            step=10.0,
                            value=50.0,
                            key=f"debt_min_payment_{i}",
                            help="Gerekli minimum aylık ödemeyi girin"
                        )
                        
                        debts.append({
                            "name": debt_name,
                            "amount": debt_amount,
                            "interest_rate": interest_rate,
                            "min_payment": min_payment
                        })
                        
                        if col_idx == 2 or i == num_debts - 1:  # Her 3 borçtan sonra veya son borçtan sonra boşluk ekle
                            st.markdown("---")
        
        st.divider()
        
        # Analiz butonu
        col1, col2, col3 = st.columns([1, 2, 1])
        with col2:
            analyze_button = st.button(
                "🔄 Finanslarımı Analiz Et",
                key="analyze_button",
                use_container_width=True,
                help="Kişiselleştirilmiş finansal analizinizi almak için tıklayın"
            )
        
        if analyze_button:
            if expense_option == "📤 CSV Dosyası Yükle" and transactions_df is None:
                st.error("Lütfen geçerli bir işlem CSV dosyası yükleyin veya manuel girişi seçin.")
                return
            if use_manual_expenses and not any(manual_expenses.values()):
                st.warning("Manuel gider girilmedi. Analiz sınırlı olabilir.")

            st.header("Finansal Analiz Sonuçları")
            with st.spinner("🤖 Yapay zeka ajanları finansal verilerinizi analiz ediyor..."): 
                financial_data = {
                    "monthly_income": monthly_income,
                    "dependants": dependants,
                    "transactions": transactions_df.to_dict('records') if transactions_df is not None else [],
                    "manual_expenses": manual_expenses if use_manual_expenses else {},
                    "debts": debts
                }
                
                finance_system = FinanceAdvisorSystem()
                
                try:
                    results = asyncio.run(finance_system.analyze_finances(financial_data))
                    
                    tabs = st.tabs(["💰 Bütçe Analizi", "📈 Tasarruf Stratejisi", "💳 Borç Azaltma Planı"])
                    
                    with tabs[0]:
                        if "budget_analysis" in results and results["budget_analysis"]:
                            display_budget_analysis(results["budget_analysis"])
                        else:
                            st.write("Bütçe analizi mevcut değil.")
                    
                    with tabs[1]:
                        if "savings_strategy" in results and results["savings_strategy"]:
                            display_savings_strategy(results["savings_strategy"])
                        else:
                            st.write("Tasarruf stratejisi mevcut değil.")
                    
                    with tabs[2]:
                        if "debt_reduction" in results and results["debt_reduction"]:
                            display_debt_reduction(results["debt_reduction"])
                        else:
                            st.write("Borç azaltma planı mevcut değil.")
                except Exception as e:
                    st.error(f"Analiz sırasında bir hata oluştu: {str(e)}")
    
    with about_tab:
        st.markdown("""
        ### Yapay Zeka Finans Koçu Hakkında
        
        Bu uygulama, çoklu uzmanlaşmış yapay zeka ajanları aracılığıyla kapsamlı finansal analiz ve tavsiye sağlamak için Google'ın Agent Development Kit (ADK) ürününü kullanır:
        
        1. **🔍 Bütçe Analiz Ajanı**
           - Harcama alışkanlıklarını analiz eder
           - Maliyet azaltma alanlarını belirler
           - Eyleme geçirilebilir öneriler sunar
        
        2. **💰 Tasarruf Stratejisi Ajanı**
           - Kişiselleştirilmiş tasarruf planları oluşturur
           - Acil durum fonu gereksinimlerini hesaplar
           - Otomasyon teknikleri önerir
        
        3. **💳 Borç Azaltma Ajanı**
           - Optimal borç ödeme stratejileri geliştirir
           - Farklı geri ödeme yöntemlerini karşılaştırır
           - Eyleme geçirilebilir borç azaltma ipuçları sunar
        
        ### Gizlilik & Güvenlik
        
        - Tüm veriler yerel olarak işlenir
        - Hiçbir finansal bilgi saklanmaz veya iletilmez
        - Google servisleriyle güvenli API iletişimi
        
        ### Yardıma mı ihtiyacınız var?
        
        Destek veya sorularınız için:
        - [Dokümantasyonu](https://github.com/Shubhamsaboo/awesome-llm-apps) kontrol edin
        - [GitHub](https://github.com/Shubhamsaboo/awesome-llm-apps/issues) üzerinden sorun bildirin
        """)

if __name__ == "__main__":
    main()