## 🦙 30 Satır Python ile Llama 3.2 İnce Ayarlama

Bu betik, [Unsloth](https://unsloth.ai/) kütüphanesini kullanarak Llama 3.2 modelini nasıl ince ayarlayacağınızı gösterir. Bu kütüphane süreci kolay ve hızlı hale getirir. Google Colab'da Llama 3.1 1B ve 3B modellerini ücretsiz olarak ince ayarlamak için bu örneği çalıştırabilirsiniz.

### Özellikler

- Unsloth kütüphanesi kullanarak Llama 3.2 modelini ince ayarlar
- Verimli ince ayarlama için Düşük Sıralı Adaptasyon (LoRA) uygular
- Eğitim için FineTome-100k veri setini kullanır
- Farklı model boyutları (1B ve 3B) için yapılandırılabilir

### Kurulum

1. Depoyu klonlayın:

```bash
git clone https://github.com/Shubhamsaboo/awesome-llm-apps.git
cd awesome-llm-apps/llm_finetuning_tutorials/llama3.2_finetuning
```

2. Gerekli bağımlılıkları yükleyin:

```bash
pip install -r requirements.txt
```

## Kullanım

1. Betiği Google Colab veya tercih ettiğiniz Python ortamında açın.

2. İnce ayarlama sürecini başlatmak için betiği çalıştırın:

```bash
# Tüm betiği çalıştır
python finetune_llama3.2.py
```

3. İnce ayarlanmış model "finetuned_model" dizinine kaydedilecektir.

## Nasıl Çalışır

1. **Model Yükleme**: Betik, Unsloth'un FastLanguageModel'ini kullanarak Llama 3.2 3B Instruct modelini yükler.

2. **LoRA Kurulumu**: Verimli ince ayarlama için modelin belirli katmanlarına Düşük Sıralı Adaptasyon uygulanır.

3. **Veri Hazırlama**: FineTome-100k veri seti yüklenir ve bir sohbet şablonu kullanılarak ön işleme tabi tutulur.

4. **Eğitim Yapılandırması**: Betik, belirli eğitim argümanlarıyla SFTTrainer'ı ayarlar.

5. **İnce Ayarlama**: Model hazırlanan veri seti üzerinde ince ayarlanır.

6. **Model Kaydetme**: İnce ayarlanmış model diske kaydedilir.

## Yapılandırma

Betikte aşağıdaki parametreleri değiştirebilirsiniz:

- `model_name`: 1B model için "unsloth/Llama-3.1-1B-Instruct" olarak değiştirin
- `max_seq_length`: Maksimum dizi uzunluğunu ayarlayın
- `r`: LoRA sıralaması
- `TrainingArguments` içindeki eğitim hiperparametreleri

## Özelleştirme

- Farklı bir veri seti kullanmak için `load_dataset` fonksiyon çağrısını istediğiniz veri setiyle değiştirin.
- Modelin farklı katmanlarını ince ayarlamak için LoRA kurulumundaki `target_modules`'u ayarlayın.
- Farklı bir konuşma formatı kullanıyorsanız `get_chat_template` içindeki sohbet şablonunu değiştirin.

## Google Colab'da Çalıştırma

1. Yeni bir Google Colab not defteri açın.
2. Tüm betiği bir kod hücresine kopyalayın.
3. Başlangıçta gerekli kütüphaneleri yüklemek için bir hücre ekleyin:

```
!pip install torch transformers datasets trl unsloth
```

4. İnce ayarlama sürecini başlatmak için hücreleri çalıştırın.

## Notlar

- Bu betik, GPU'lara erişim sağlayan Google Colab'ın ücretsiz sürümünde çalışacak şekilde optimize edilmiştir.
- İnce ayarlama süreci, model boyutuna ve mevcut hesaplama kaynaklarına bağlı olarak biraz zaman alabilir.
- İnce ayarlanmış modeli kaydetmek için Colab örneğinizde yeterli depolama alanı olduğundan emin olun.