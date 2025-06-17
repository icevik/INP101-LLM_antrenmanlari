import os 
from dotenv import load_dotenv 
from evoagentx.models import OpenAILLMConfig, OpenAILLM, LiteLLMConfig, LiteLLM
from evoagentx.workflow import WorkFlowGenerator, WorkFlowGraph, WorkFlow
from evoagentx.agents import AgentManager
from evoagentx.actions.code_extraction import CodeExtraction
from evoagentx.actions.code_verification import CodeVerification 
from evoagentx.core.module_utils import extract_code_blocks

load_dotenv() # .env dosyasından ortam değişkenlerini yükler
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
ANTHROPIC_API_KEY = os.getenv("ANTHROPIC_API_KEY") 

def main():

    # LLM yapılandırması
    openai_config = OpenAILLMConfig(model="gpt-4o-mini", openai_key=OPENAI_API_KEY, stream=True, output_response=True, max_tokens=16000)
    # Dil modelini başlat
    llm = OpenAILLM(config=openai_config)

    hedef = "Tarayıcıda oynanabilen Tetris oyunu için HTML kodu oluştur."
    hedef_klasör = "examples/output/tetris_game"
    
    wf_generator = WorkFlowGenerator(llm=llm)
    workflow_graph: WorkFlowGraph = wf_generator.generate_workflow(goal=hedef)

    # [isteğe bağlı] iş akışını göster
    workflow_graph.display()
    # [isteğe bağlı] iş akışını kaydet 
    # workflow_graph.save_module(f"{hedef_klasör}/workflow_demo_4o_mini.json")
    #[isteğe bağlı] kaydedilmiş iş akışını yükle 
    # workflow_graph: WorkFlowGraph = WorkFlowGraph.from_file(f"{hedef_klasör}/workflow_demo_4o_mini.json")

    agent_manager = AgentManager()
    agent_manager.add_agents_from_workflow(workflow_graph, llm_config=openai_config)

    workflow = WorkFlow(graph=workflow_graph, agent_manager=agent_manager, llm=llm)
    çıktı = workflow.execute()
    
    # kodu doğrula
    verification_llm_config = LiteLLMConfig(model="anthropic/claude-3-7-sonnet-20250219", anthropic_key=ANTHROPIC_API_KEY, stream=True, output_response=True, max_tokens=20000)
    verification_llm = LiteLLM(config=verification_llm_config)
    
    code_verifier = CodeVerification()
    çıktı = code_verifier.execute(
        llm = verification_llm, 
        inputs={
            "requirements": hedef, 
            "code": çıktı
        }
    ).verified_code

    # kodu çıkar 
    os.makedirs(hedef_klasör, exist_ok=True)
    code_blocks = extract_code_blocks(çıktı)
    if len(code_blocks) == 1:
        dosya_yolu = os.path.join(hedef_klasör, "index.html")
        with open(dosya_yolu, "w") as f:
            f.write(code_blocks[0])
        print(f"Tetris oyununu oynamak için bu HTML dosyasını tarayıcıda açabilirsiniz: {dosya_yolu}")
        return
    
    code_extractor = CodeExtraction()
    sonuçlar = code_extractor.execute(
        llm=llm, 
        inputs={
            "code_string": çıktı, 
            "target_directory": hedef_klasör,
        }
    )

    print(f"{len(sonuçlar.extracted_files)} dosya çıkarıldı:")
    for dosya_adı, yol in sonuçlar.extracted_files.items():
        print(f"  - {dosya_adı}: {yol}")
    
    if sonuçlar.main_file:
        print(f"\nAna dosya: {sonuçlar.main_file}")
        dosya_türü = os.path.splitext(sonuçlar.main_file)[1].lower()
        if dosya_türü == '.html':
            print(f"Tetris oyununu oynamak için bu HTML dosyasını tarayıcıda açabilirsiniz")
        else:
            print(f"Bu, uygulamanızın ana giriş noktasıdır")
    

if __name__ == "__main__":
    main()
