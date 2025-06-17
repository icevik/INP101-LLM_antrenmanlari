import streamlit as st
from agno.agent import Agent
from agno.models.openai import OpenAIChat
from agno.tools.yfinance import YFinanceTools

st.title("AI Yatırım Asistanı 📈🤖")
st.caption("Bu uygulama, iki hisse senedinin performansını karşılaştırmanıza ve detaylı raporlar oluşturmanıza olanak tanır.")

openai_api_key = st.text_input("OpenAI API Anahtarı", type="password")

if openai_api_key:
    assistant = Agent(
        model=OpenAIChat(id="gpt-4o", api_key=openai_api_key),
        tools=[
            YFinanceTools(stock_price=True, analyst_recommendations=True, stock_fundamentals=True)
        ],
        show_tool_calls=True,
        description="Siz bir yatırım analisti olarak hisse senedi fiyatlarını, analist önerilerini ve hisse senedi temellerini araştırıyorsunuz.",
        instructions=[
            "Yanıtınızı markdown kullanarak biçimlendirin ve mümkün olduğunca verileri tablolar halinde gösterin."
        ],
    )

    col1, col2 = st.columns(2)
    with col1:
        stock1 = st.text_input("İlk hisse senedi sembolünü girin (örn. AAPL)")
    with col2:
        stock2 = st.text_input("İkinci hisse senedi sembolünü girin (örn. MSFT)")

    if stock1 and stock2:
        with st.spinner(f"{stock1} ve {stock2} analiz ediliyor..."):
            query = f"Her iki hisse senedini karşılaştırın - {stock1} ve {stock2} ve bu hisse senetlerine yatırım yapmak isteyen bir yatırımcı için detaylı bir rapor hazırlayın"
            response = assistant.run(query, stream=False)
            st.markdown(response.content)
