<!-- Add logo here -->
<div align="center">
  <a href="https://github.com/EvoAgentX/EvoAgentX">
    <img src="./assets/EAXLoGo.svg" alt="EvoAgentX" width="50%">
  </a>
</div>

<h2 align="center">
    Yapay Zeka Ajanlarının Kendi Kendini Geliştiren Ekosistemini Oluşturma
</h2>

<div align="center">

[![EvoAgentX Ana Sayfa](https://img.shields.io/badge/EvoAgentX-Ana%20Sayfa-blue?logo=homebridge)](https://evoagentx.org/)
[![Dokümantasyon](https://img.shields.io/badge/-Dokümantasyon-0A66C2?logo=readthedocs&logoColor=white&color=7289DA&labelColor=grey)](https://EvoAgentX.github.io/EvoAgentX/)
[![Discord](https://img.shields.io/badge/Sohbet-Discord-5865F2?&logo=discord&logoColor=white)](https://discord.gg/SUEkfTYn)
[![Twitter](https://img.shields.io/badge/Takip%20Et-@EvoAgentX-e3dee5?&logo=x&logoColor=white)](https://x.com/EvoAgentX)
[![Wechat](https://img.shields.io/badge/WeChat-EvoAgentX-brightgreen?logo=wechat&logoColor=white)](./assets/wechat_info.md)
[![GitHub yıldız grafiği](https://img.shields.io/github/stars/EvoAgentX/EvoAgentX?style=social)](https://star-history.com/#EvoAgentX/EvoAgentX)
[![GitHub fork](https://img.shields.io/github/forks/EvoAgentX/EvoAgentX?style=social)](https://github.com/EvoAgentX/EvoAgentX/fork)
[![Lisans](https://img.shields.io/badge/Lisans-MIT-blue.svg?)](https://github.com/EvoAgentX/EvoAgentX/blob/main/LICENSE)
</div>

<div align="center">

<h3 align="center">

<a href="./README.md" style="text-decoration: underline;">İngilizce</a> | <a href="./README-zh.md">简体中文</a>

</h3>

</div>

<h4 align="center">
  <i>Ajan iş akışlarını değerlendirmek ve geliştirmek için otomatik bir çerçeve.</i>
</h4>

<p align="center">
  <img src="./assets/framework_en.jpg">
</p>


## 🔥 Son Haberler
- **[Mayıs 2025]** 🎉 **EvoAgentX** resmi olarak yayınlandı!

## ⚡ Başlangıç
- [🔥 Son Haberler](#-son-haberler)
- [⚡ Başlangıç](#-başlangıç)
- [Kurulum](#kurulum)
- [LLM Yapılandırması](#llm-yapılandırması)
  - [API Anahtarı Yapılandırması](#api-anahtarı-yapılandırması)
  - [LLM'yi Yapılandırma ve Kullanma](#llm-yapılandırma-ve-kullanma)
- [Otomatik İş Akışı Oluşturma](#otomatik-iş-akışı-oluşturma)
- [Demo Videosu](#demo-videosu)
  - [✨ Sonuçlar](#-sonuçlar)
- [Evrim Algoritmaları](#evrim-algoritmaları)
  - [📊 Sonuçlar](#-sonuçlar)
- [Uygulamalar](#uygulamalar)
- [Eğitim ve Kullanım Örnekleri](#eğitim-ve-kullanım-örnekleri)
- [🎯 Yol Haritası](#-yol-haritası)
- [🙋 Destek](#-destek)
  - [Topluluğa Katılın](#topluluğa-katılın)
  - [İletişim Bilgileri](#iletişim-bilgileri)
- [🙌 EvoAgentX'e Katkıda Bulunma](#-evoagentxe-katkıda-bulunma)
- [📚 Teşekkürler](#-teşekkürler)
- [📄 Lisans](#-lisans)

## Kurulum

EvoAgentX'i `pip` kullanarak kurmanızı öneririz:

```bash
pip install git+https://github.com/EvoAgentX/EvoAgentX.git
```

Yerel geliştirme veya detaylı kurulum için (örn. conda kullanarak), [EvoAgentX Kurulum Kılavuzu](./docs/installation.md)'na bakın.

<details>
<summary>Örnek (isteğe bağlı, yerel geliştirme için):</summary>

```bash
git clone https://github.com/EvoAgentX/EvoAgentX.git
cd EvoAgentX
# Yeni bir conda ortamı oluştur
conda create -n evoagentx python=3.10

# Ortamı etkinleştir
conda activate evoagentx

# Paketi kur
pip install -r requirements.txt
# VEYA geliştirme modunda kur
pip install -e .
```
</details>

## LLM Yapılandırması

### API Anahtarı Yapılandırması 

EvoAgentX ile LLM'leri kullanmak için (örn. OpenAI), API anahtarınızı ayarlamanız gerekir.

<details>
<summary>Seçenek 1: Ortam Değişkeni ile API Anahtarı Ayarlama</summary> 

- Linux/macOS: 
```bash
export OPENAI_API_KEY=<your-openai-api-key>
```

- Windows Komut İstemi: 
```cmd 
set OPENAI_API_KEY=<your-openai-api-key>
```

-  Windows PowerShell:
```powershell
$env:OPENAI_API_KEY="<your-openai-api-key>" # " gerekli 
```

Ayarlandıktan sonra, Python kodunuzda şu şekilde erişebilirsiniz:
```python
import os
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
```
</details>

<details>
<summary>Seçenek 2: .env Dosyası Kullanma</summary> 

- Proje kök dizininde bir .env dosyası oluşturun ve şunları ekleyin:
```bash
OPENAI_API_KEY=<your-openai-api-key>
```

Sonra Python'da yükleyin:
```python
from dotenv import load_dotenv 
import os 

load_dotenv() # .env dosyasından ortam değişkenlerini yükler
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
```
</details>

### LLM'yi Yapılandırma ve Kullanma
API anahtarı ayarlandıktan sonra, LLM'yi şu şekilde başlatın:

```python
from evoagentx.models import OpenAILLMConfig, OpenAILLM

# API anahtarını ortamdan yükle
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

# LLM yapılandırmasını tanımla
openai_config = OpenAILLMConfig(
    model="gpt-4o-mini",       # Model adını belirt
    openai_key=OPENAI_API_KEY, # Anahtarı doğrudan geçir
    stream=True,               # Akış yanıtını etkinleştir
    output_response=True       # Yanıtı stdout'a yazdır
)

# Dil modelini başlat
llm = OpenAILLM(config=openai_config)

# LLM'den yanıt oluştur
response = llm.generate(prompt="Ajan İş Akışı nedir?")
```
> 📖 Desteklenen modeller ve yapılandırma seçenekleri hakkında daha fazla bilgi: [LLM modül kılavuzu](./docs/modules/llm.md).


## Otomatik İş Akışı Oluşturma 
API anahtarınız ve dil modeliniz yapılandırıldıktan sonra, EvoAgentX'te çoklu ajan iş akışlarını otomatik olarak oluşturabilir ve çalıştırabilirsiniz.

🧩 Temel Adımlar:
1. Doğal dil hedefi tanımla
2. `WorkFlowGenerator` ile iş akışını oluştur
3. `AgentManager` kullanarak ajanları başlat
4. `WorkFlow` ile iş akışını çalıştır

💡 Minimal Örnek:
```python
from evoagentx.workflow import WorkFlowGenerator, WorkFlowGraph, WorkFlow
from evoagentx.agents import AgentManager

goal = "Tetris oyunu için html kodu oluştur"
workflow_graph = WorkFlowGenerator(llm=llm).generate_workflow(goal)

agent_manager = AgentManager()
agent_manager.add_agents_from_workflow(workflow_graph, llm_config=openai_config)

workflow = WorkFlow(graph=workflow_graph, agent_manager=agent_manager, llm=llm)
output = workflow.execute()
print(output)
```

Ayrıca şunları da yapabilirsiniz:
- 📊 İş akışını görselleştir: `workflow_graph.display()`
- 💾 İş akışlarını kaydet/yükle: `save_module()` / `from_file()`

> 📂 Tam çalışan bir örnek için [`workflow_demo.py`](https://github.com/EvoAgentX/EvoAgentX/blob/main/examples/workflow_demo.py)'ye bakın


## Demo Videosu


[![YouTube'da İzle](https://img.shields.io/badge/-YouTube'da%20İzle-red?logo=youtube&labelColor=grey)](https://www.youtube.com/watch?v=Wu0ZydYDqgg)

<div align="center">
  <video src="https://github.com/user-attachments/assets/8f65d1af-9398-40c3-a625-4f493e13e5a5.mp4" autoplay loop muted playsinline width="600">
    Tarayıcınız video etiketini desteklemiyor.
  </video>
</div>

Bu demoda, EvoAgentX'in iş akışı oluşturma ve çalıştırma yeteneklerini iki örnek üzerinden gösteriyoruz:

- Uygulama 1: Özgeçmişten Akıllı İş Önerisi
- Uygulama 2: A-Pay Stoklarının Görsel Analizi


### ✨ Sonuçlar

<table>
  <tr>
    <td align="center">
      <img src="./assets/demo_result_1.png" width="400"><br>
      <strong>Uygulama&nbsp;1:</strong><br>İş Önerisi
    </td>
    <td align="center">
      <img src="./assets/demo_result_2.jpeg" width="400"><br>
      <strong>Uygulama&nbsp;2:</strong><br>Stok Görsel Analizi
    </td>
  </tr>
</table>

## Evrim Algoritmaları 

EvoAgentX'e bazı mevcut ajan/iş akışı evrim algoritmalarını entegre ettik, bunlar arasında [TextGrad](https://www.nature.com/articles/s41586-025-08661-4), [MIPRO](https://arxiv.org/abs/2406.11695) ve [AFlow](https://arxiv.org/abs/2410.10762) bulunuyor.

Performansı değerlendirmek için, aynı ajan sistemini üç farklı görevde optimize etmek için kullanıyoruz: çok adımlı soru-cevap (HotPotQA), kod oluşturma (MBPP) ve akıl yürütme (MATH). Doğrulama için 50 örnek ve test için 100 örnek rastgele seçiyoruz.

> İpucu: Bu kıyaslama ve değerlendirme kodunu EvoAgentX'e entegre ettik. Daha fazla bilgi için [kıyaslama ve değerlendirme eğitimine](https://github.com/EvoAgentX/EvoAgentX/blob/main/docs/tutorial/benchmark_and_evaluation.md) bakın.

### 📊 Sonuçlar 

| Yöntem   | HotPotQA<br>(F1%) | MBPP<br>(Pass@1 %) | MATH<br>(Çözüm Oranı %) |
|----------|--------------------|---------------------|--------------------------|
| Orijinal | 63.58              | 69.00               | 66.00                    |
| TextGrad | 71.02              | 71.00               | 76.00                    |
| AFlow    | 65.09              | 79.00               | 71.00                    |
| MIPRO    | 69.16              | 68.00               | 72.30       

Daha fazla bilgi için `examples/optimization` klasörüne bakın. 

## Uygulamalar 

Çerçevemizi [GAIA](https://huggingface.co/spaces/gaia-benchmark/leaderboard) kıyaslamasında mevcut çoklu ajan sistemlerini optimize etmek için kullanıyoruz. GAIA liderlik tablosundan açık kaynaklı ve çalıştırılabilir iki temsili çoklu ajan çerçevesi olan [Open Deep Research](https://github.com/huggingface/smolagents/tree/main/examples/open_deep_research) ve [OWL](https://github.com/camel-ai/owl)'yi seçtik. 

EvoAgentX'i promptlarını optimize etmek için uyguluyoruz. Optimize edilmiş ajanların GAIA kıyaslama doğrulama setindeki performansı aşağıdaki şekilde gösterilmiştir.

<table>
  <tr>
    <td align="center" width="50%">
      <img src="./assets/open_deep_research_optimization_report.png" alt="Open Deep Research Optimizasyonu" width="100%"><br>
      <strong>Open Deep Research</strong>
    </td>
    <td align="center" width="50%">
      <img src="./assets/owl_optimization_result.png" alt="OWL Optimizasyonu" width="100%"><br>
      <strong>OWL Ajanı</strong>
    </td>
  </tr>
</table>

> Tam Optimizasyon Raporları: [Open Deep Research](https://github.com/eax6/smolagents) ve [OWL](https://github.com/TedSIWEILIU/owl).  

## Eğitim ve Kullanım Örnekleri

> 💡 **EvoAgentX'e yeni misiniz?** Adım adım giriş için [Hızlı Başlangıç Kılavuzu](./docs/quickstart.md)'ndan başlayın.


Aşağıdaki kaynaklarla EvoAgentX'i etkili bir şekilde nasıl kullanacağınızı keşfedin:

| Yemek Kitabı | Açıklama |
|:---|:---|
| **[İlk Ajanınızı Oluşturun](./docs/tutorial/first_agent.md)** | Çoklu eylem yeteneklerine sahip ajanları hızlıca oluşturun ve yönetin. |
| **[İlk İş Akışınızı Oluşturun](./docs/tutorial/first_workflow.md)** | Birden fazla ajanla işbirlikçi iş akışları oluşturmayı öğrenin. |
| **[Otomatik İş Akışı Oluşturma](./docs/quickstart.md#automatic-workflow-generation-and-execution)** | Doğal dil hedeflerinden otomatik olarak iş akışları oluşturun. |
| **[Kıyaslama ve Değerlendirme Eğitimi](./docs/tutorial/benchmark_and_evaluation.md)** | Kıyaslama veri setlerini kullanarak ajan performansını değerlendirin. |
| **[TextGrad Optimizer Eğitimi](./docs/tutorial/textgrad_optimizer.md)** | TextGrad ile çoklu ajan iş akışındaki promptları otomatik olarak optimize edin. |
| **[AFlow Optimizer Eğitimi](./docs/tutorial/aflow_optimizer.md)** | AFlow ile çoklu ajan iş akışının hem promptlarını hem de yapısını otomatik olarak optimize edin. |

🛠️ EvoAgentX iş akışlarınızı oluşturmak ve optimize etmek için eğitimleri takip edin.

🚀 Kullanım örnekleri ve optimizasyon stratejileri kütüphanemizi genişletmek için aktif olarak çalışıyoruz. **Daha fazlası yakında — takipte kalın!**

## 🎯 Yol Haritası
- [ ] **Evrim Algoritmalarını Modülerleştirme**: Optimizasyon algoritmalarını özel iş akışlarına kolayca entegre edilebilen tak-çalıştır modüllere dönüştürme.
- [ ] **Görev Şablonları ve Ajan Modülleri Geliştirme**: Uygulama geliştirmeyi kolaylaştırmak için tipik görevler için yeniden kullanılabilir şablonlar ve standart ajan bileşenleri oluşturma.
- [ ] **Kendi Kendini Geliştiren Ajan Algoritmalarını Entegre Etme**: Prompt ayarlama, iş akışı yapıları ve bellek modülleri dahil olmak üzere birden fazla boyutta daha yeni ve gelişmiş ajan kendi kendini geliştirme özelliklerini dahil etme.
- [ ] **Görsel İş Akışı Düzenleme Arayüzünü Etkinleştirme**: Kullanılabilirliği ve hata ayıklamayı iyileştirmek için iş akışı yapısı görüntüleme ve düzenleme için görsel bir arayüz sağlama.

## 🙋 Destek

### Topluluğa Katılın

📢 **EvoAgentX** yolculuğunun bir parçası olun ve bağlı kalın!  
🚩 En son güncellemeleri almak, fikirlerinizi paylaşmak ve dünya çapında AI meraklılarıyla işbirliği yapmak için topluluğumuza katılın.

- [Discord](https://discord.gg/SUEkfTYn) — Gerçek zamanlı sohbet, tartışma ve işbirliği.
- [X (eski adıyla Twitter)](https://x.com/EvoAgentX) — Haberler, güncellemeler ve içgörüler için bizi takip edin.
- [WeChat](https://github.com/EvoAgentX/EvoAgentX/blob/main/assets/wechat_info.md) — Çin topluluğumuzla bağlantı kurun.

### İletişim Bilgileri

Bu proje hakkında herhangi bir sorunuz veya geri bildiriminiz varsa, lütfen bizimle iletişime geçmekten çekinmeyin. Önerilerinizi çok değerli buluyoruz!

- **E-posta:** evoagentx.ai@gmail.com

Tüm sorulara 2-3 iş günü içinde yanıt vereceğiz.

## 🙌 EvoAgentX'e Katkıda Bulunma
Bu harika katkıda bulunanlara teşekkürler

<a href="https://github.com/EvoAgentX/EvoAgentX/graphs/contributors">
  <img src="https://contrib.rocks/image?repo=EvoAgentX/EvoAgentX" />
</a>

Açık kaynak girişimimize katkıda bulunma ilginiz için teşekkür ederiz. EvoAgentX'e katkıda bulunma adımlarını özetleyen bir [katkıda bulunma kılavuzu](https://github.com/EvoAgentX/EvoAgentX/blob/main/CONTRIBUTING.md) sağlıyoruz. Sorunsuz işbirliği ve başarılı katkılar için lütfen bu kılavuza bakın. 🤝🚀

[![Yıldız Geçmişi Grafiği](https://api.star-history.com/svg?repos=EvoAgentX/EvoAgentX&type=Date)](https://www.star-history.com/#EvoAgentX/EvoAgentX&Date)


## 📚 Teşekkürler 
Bu proje birkaç olağanüstü açık kaynak projenin üzerine inşa edilmiştir: [AFlow](https://github.com/FoundationAgents/MetaGPT/tree/main/metagpt/ext/aflow), [TextGrad](https://github.com/zou-group/textgrad), [DSPy](https://github.com/stanfordnlp/dspy), [LiveCodeBench](https://github.com/LiveCodeBench/LiveCodeBench) ve daha fazlası. Açık kaynak topluluğuna değerli katkıları için bu çerçevelerin geliştiricilerine ve bakıcılarına teşekkür etmek isteriz.

## 📄 Lisans

Bu depodaki kaynak kodu [MIT Lisansı](./LICENSE) altında kullanıma sunulmuştur.
