# Gerekli kütüphaneleri içe aktar
from agno.agent import Agent
from agno.models.ollama import Ollama
from agno.knowledge.pdf_url import PDFUrlKnowledgeBase
from agno.vectordb.qdrant import Qdrant
from agno.embedder.ollama import OllamaEmbedder
from agno.playground import Playground, serve_playground_app

# Vektör veritabanı için koleksiyon adını tanımla
collection_name = "thai-recipe-index"

# Embedder ile Qdrant'ı vektör veritabanı olarak ayarla
vector_db = Qdrant(
    collection=collection_name,
    url="http://localhost:6333/",
    embedder=OllamaEmbedder()
)

# Belirtilen PDF URL'si ile bilgi tabanını tanımla
knowledge_base = PDFUrlKnowledgeBase(
    urls=["https://phi-public.s3.amazonaws.com/recipes/ThaiRecipes.pdf"],
    vector_db=vector_db,
)

# Bilgi tabanını yükle, ilk çalıştırmadan sonra yeniden yüklemeyi önlemek için yorum satırına al
knowledge_base.load(recreate=True, upsert=True)

# Ollama'nın llama3.2 modelini ve bilgi tabanını kullanarak Agent'ı oluştur
agent = Agent(
    name="Yerel RAG Ajanı",
    model=Ollama(id="llama3.2"),
    knowledge=knowledge_base,
)

# RAG ajanı için UI
app = Playground(agents=[agent]).get_app()

# Playground uygulamasını çalıştır
if __name__ == "__main__":
    serve_playground_app("local_rag_agent:app", reload=True)
