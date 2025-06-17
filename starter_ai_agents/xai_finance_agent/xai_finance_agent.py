# gerekli python kütüphanelerini içe aktar
from agno.agent import Agent
from agno.models.xai import xAI
from agno.tools.yfinance import YFinanceTools
from agno.tools.duckduckgo import DuckDuckGoTools
from agno.playground import Playground, serve_playground_app

# AI finans ajanını oluştur
agent = Agent(
    name="xAI Finans Ajanı",
    model = xAI(id="grok-beta"),
    tools=[DuckDuckGoTools(), YFinanceTools(stock_price=True, analyst_recommendations=True, stock_fundamentals=True)],
    instructions = ["Finansal/sayısal verileri her zaman tablolar halinde göster. Metin verileri için madde işaretleri ve küçük paragraflar kullan."],
    show_tool_calls = True,
    markdown = True,
    )

# finans ajanı için kullanıcı arayüzü
app = Playground(agents=[agent]).get_app()

if __name__ == "__main__":
    serve_playground_app("xai_finance_agent:app", reload=True)