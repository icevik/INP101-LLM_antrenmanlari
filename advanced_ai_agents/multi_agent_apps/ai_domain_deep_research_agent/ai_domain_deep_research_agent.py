import os
import asyncio
import streamlit as st
from dotenv import load_dotenv
from agno.agent import Agent
from composio_agno import ComposioToolSet, Action
from agno.models.together import Together

# Load environment variables
load_dotenv()

# Set page config
st.set_page_config(
    page_title="AI Derin Araştırma Ajanı",
    page_icon="🔍",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Sidebar for API keys
st.sidebar.header("⚙️ Yapılandırma")

# API key inputs
together_api_key = st.sidebar.text_input(
    "Together AI API Anahtarı", 
    value=os.getenv("TOGETHER_API_KEY", ""),
    type="password",
    help="API anahtarınızı https://together.ai adresinden alın"
)

composio_api_key = st.sidebar.text_input(
    "Composio API Anahtarı", 
    value=os.getenv("COMPOSIO_API_KEY", ""),
    type="password",
    help="API anahtarınızı https://composio.ai adresinden alın"
)

# Sidebar info
st.sidebar.markdown("---")
st.sidebar.markdown("### Hakkında")
st.sidebar.info(
    "Bu AI Derin Araştırma Ajanı, herhangi bir konu hakkında kapsamlı araştırma yapmak için Together AI'nin Qwen modelini ve Composio araçlarını kullanır. "
    "Araştırma soruları oluşturur, cevaplar bulur ve profesyonel bir rapor derler."
)

st.sidebar.markdown("### Kullanılan Araçlar")
st.sidebar.markdown("- 🔍 Tavily Arama")
st.sidebar.markdown("- 🧠 Perplexity AI")
st.sidebar.markdown("- 📄 Google Docs Entegrasyonu")

# Initialize session state
if 'questions' not in st.session_state:
    st.session_state.questions = []
if 'question_answers' not in st.session_state:
    st.session_state.question_answers = []
if 'report_content' not in st.session_state:
    st.session_state.report_content = ""
if 'research_complete' not in st.session_state:
    st.session_state.research_complete = False

# Main content
st.title("🔍 Agno ve Composio ile AI Derin Araştırma Ajanı")

# Function to initialize the LLM and tools
def initialize_agents(together_key, composio_key):
    # Initialize Together AI LLM
    llm = Together(id="Qwen/Qwen3-235B-A22B-fp8-tput", api_key=together_key)
    
    # Set up Composio tools
    toolset = ComposioToolSet(api_key=composio_key)
    composio_tools = toolset.get_tools(actions=[
        Action.COMPOSIO_SEARCH_TAVILY_SEARCH, 
        Action.PERPLEXITYAI_PERPLEXITY_AI_SEARCH, 
        Action.GOOGLEDOCS_CREATE_DOCUMENT_MARKDOWN
    ])
    
    return llm, composio_tools

# Function to create agents
def create_agents(llm, composio_tools):
    # Create the question generator agent
    question_generator = Agent(
        name="Soru Üretici",
        model=llm,
        instructions="""
        Sen araştırma konularını belirli sorulara ayırmada uzmansın.
        Belirtilen konu hakkında belirtilen alanda tam olarak 5 özel evet/hayır araştırma sorusu oluştur.
        SADECE 5 sorunun metnini numaralı bir liste olarak yanıtla, BAŞKA HİÇBİR ŞEY YAZMA.
        """
    )
    
    return question_generator

# Function to extract questions after think tag
def extract_questions_after_think(text):
    if "</think>" in text:
        return text.split("</think>", 1)[1].strip()
    return text.strip()

# Function to generate research questions
def generate_questions(llm, composio_tools, topic, domain):
    question_generator = create_agents(llm, composio_tools)
    
    with st.spinner("🤖 Araştırma soruları oluşturuluyor..."):
        questions_task = question_generator.run(
            f"'{topic}' konusu hakkında '{domain}' alanında tam olarak 5 özel evet/hayır araştırma sorusu oluştur."
        )
        questions_text = questions_task.content
        questions_only = extract_questions_after_think(questions_text)
        
        # Extract questions into a list
        questions_list = [q.strip() for q in questions_only.split('\n') if q.strip()]
        st.session_state.questions = questions_list
        return questions_list

# Function to research a specific question
def research_question(llm, composio_tools, topic, domain, question):
    research_task = Agent(
        model=llm,
        tools=[composio_tools],
        instructions=f"Sen sofistike bir araştırma asistanısın. '{topic}' konusu hakkında '{domain}' alanında aşağıdaki araştırma sorusunu yanıtla:\n\n{question}\n\nÖzlü, kaynaklı bir cevap sağlamak için PERPLEXITYAI_PERPLEXITY_AI_SEARCH ve COMPOSIO_SEARCH_TAVILY_SEARCH araçlarını kullan."
    )
    
    research_result = research_task.run()
    return research_result.content

# Function to compile final report
def compile_report(llm, composio_tools, topic, domain, question_answers):
    with st.spinner("📝 Final rapor derleniyor ve Google Doc oluşturuluyor..."):
        qa_sections = "\n".join(
            f"<h2>{idx+1}. {qa['question']}</h2>\n<p>{qa['answer']}</p>" 
            for idx, qa in enumerate(question_answers)
        )
        
        compile_report_task = Agent(
            name="Rapor Derleyici",
            model=llm,
            tools=[composio_tools],
            instructions=f"""
            Sen sofistike bir araştırma asistanısın. Aşağıdaki araştırma bulgularını profesyonel, McKinsey tarzı bir rapora derle. Rapor aşağıdaki gibi yapılandırılmalıdır:

            1. Yönetici Özeti/Giriş: Konuyu ve alanı kısaca tanıt ve temel bulguları özetle.
            2. Araştırma Analizi: Her araştırma sorusu için, net bir başlık içeren bir bölüm oluştur ve detaylı, analitik bir cevap ver. Soru-cevap formatı kullanma; bunun yerine, cevabı anlatımsal ve analitik bir tarzda dokuma.
            3. Sonuç/Etkiler: Araştırmanın genel içgörülerini ve etkilerini özetle.

            Rapor için net, yapılandırılmış HTML kullan.

            Konu: {topic}
            Alan: {domain}

            Araştırma Soruları ve Bulgular (referans için):
            {qa_sections}

            Raporu içeren bir Google Doc oluşturmak için GOOGLEDOCS_CREATE_DOCUMENT_MARKDOWN aracını kullan. Metin HTML formatında olmalıdır. Tüm derlenen bilgilerle Google belgesini oluşturmalısın. Bunu yapmalısın.
            """
        )
        
        compile_result = compile_report_task.run()
        st.session_state.report_content = compile_result.content
        st.session_state.research_complete = True
        return compile_result.content

# Main application flow
if together_api_key and composio_api_key:
    # Initialize agents
    llm, composio_tools = initialize_agents(together_api_key, composio_api_key)
    
    # Main content area
    st.header("Araştırma Konusu")
    
    # Input fields
    col1, col2 = st.columns(2)
    with col1:
        topic = st.text_input("Hangi konuyu araştırmak istersiniz?", placeholder="Amerikan Tarifeleri")
    with col2:
        domain = st.text_input("Bu konu hangi alanda?", placeholder="Politika, Ekonomi, Teknoloji, vb.")
    
    # Generate questions section
    if topic and domain and st.button("Araştırma Soruları Oluştur", key="generate_questions"):
        # Generate questions
        questions = generate_questions(llm, composio_tools, topic, domain)
        
        # Display the generated questions
        st.header("Araştırma Soruları")
        for i, question in enumerate(questions):
            st.markdown(f"**{i+1}. {question}**")
    
    # Research section - only show if we have questions
    if st.session_state.questions and st.button("Araştırmayı Başlat", key="start_research"):
        st.header("Araştırma Sonuçları")
        
        # Reset answers
        question_answers = []
        
        # Research each question
        progress_bar = st.progress(0)
        
        for i, question in enumerate(st.session_state.questions):
            # Update progress
            progress_bar.progress((i) / len(st.session_state.questions))
            
            # Research the question
            with st.spinner(f"🔍 {i+1}. soru araştırılıyor..."):
                answer = research_question(llm, composio_tools, topic, domain, question)
                question_answers.append({"question": question, "answer": answer})
            
            # Display the answer
            st.subheader(f"Soru {i+1}:")
            st.markdown(f"**{question}**")
            st.markdown(answer)
            
            # Update progress again
            progress_bar.progress((i + 1) / len(st.session_state.questions))
        
        # Store the answers
        st.session_state.question_answers = question_answers
        
        # Compile report button
        if st.button("Final Raporu Derle", key="compile_report"):
            report_content = compile_report(llm, composio_tools, topic, domain, question_answers)
            
            # Display the report content
            st.header("Final Rapor")
            st.success("Raporunuz derlendi ve bir Google Doc oluşturuldu.")
            
            # Show the full report content
            with st.expander("Tam Rapor İçeriğini Görüntüle", expanded=True):
                st.markdown(report_content)
    
    # Display previous results if available
    if len(st.session_state.question_answers) > 0 and not st.session_state.research_complete:
        st.header("Önceki Araştırma Sonuçları")
        
        # Display research results
        for i, qa in enumerate(st.session_state.question_answers):
            with st.expander(f"Soru {i+1}: {qa['question']}"):
                st.markdown(qa['answer'])
    
    # Display final report if available
    if st.session_state.research_complete and st.session_state.report_content:
        st.header("Final Rapor")
        
        # Display the report content
        st.success("Raporunuz derlendi ve bir Google Doc oluşturuldu.")
        
        # Show the full report content
        with st.expander("Tam Rapor İçeriğini Görüntüle", expanded=True):
            st.markdown(st.session_state.report_content)

else:
    # API keys not provided
    st.warning("⚠️ Başlamak için lütfen yan çubukta Together AI ve Composio API anahtarlarınızı girin.")
    
    # Example UI
    st.header("Nasıl Çalışır")
    
    col1, col2, col3 = st.columns(3)
    with col1:
        st.subheader("1️⃣ Konuyu Tanımla")
        st.write("Araştırma sürecini başlatmak için araştırma konunuzu ve alanınızı girin.")
    
    with col2:
        st.subheader("2️⃣ Sorular Oluştur")
        st.write("AI, konunuzu derinlemesine keşfetmek için özel araştırma soruları oluşturur.")
        
    with col3:
        st.subheader("3️⃣ Raporu Derle")
        st.write("Araştırma bulguları profesyonel bir rapora derlenir ve Google Docs'a kaydedilir.")
