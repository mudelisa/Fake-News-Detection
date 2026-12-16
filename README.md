# Yapay Zeka ile Haber Doğruluğunun Teyit Edilmesi

Türkçe bir haberin doğru mu sahte mi olduğunu LSTM sinir ağıyla tahmin eden web uygulaması. Bitirme Projesi 1 dersi kapsamında hazırladım.

| Doğru haber | Sahte haber |
|---|---|
| ![Doğru haber sonucu](docs/dogru-haber.png) | ![Sahte haber sonucu](docs/sahte-haber.png) |

## Özellikler

- **Metinle kontrol:** Haber metni yapıştırılır, model sonucu gösterir.
- **Linkle kontrol:** Haberin adresi girilir, metin sayfadan otomatik alınır.

En iyi sonuç için haberin tam metnini girin. Sonuç bir modelin tahminidir, kesin doğrulama yerine geçmez.

## Nasıl çalışıyor?

1. Metin küçük harfe çevrilir, noktalama işaretleri, sayılar, linkler ve gereksiz kelimeler temizlenir.
2. Kelimeler Word2Vec ile 200 boyutlu vektörlere dönüştürülür.
3. LSTM ağı metni okuyup 0 ile 1 arasında bir puan verir. 0,5'in üstü doğru, altı sahte kabul edilir.

## Sonuçlar

Tekrar eden haberler çıkarıldıktan sonra 2.129 haber kaldı, %20'si (426 haber) test için ayrıldı.

| Doğruluk | Precision (doğru haber) | Recall (doğru haber) | F1 (doğru haber) |
|---|---|---|---|
| %93 | %94 | %93 | %94 |

## Dosyalar

| Dosya | Ne yapar? |
|---|---|
| `server.py` | Flask sunucusu, linkten metin alma |
| `ai/trainer.py` | Veri temizliği, model eğitimi ve değerlendirme |
| `ai/prediction.py` | Eğitilmiş modelle tahmin |
| `templates/`, `static/` | Web arayüzü |

## Kullanılan teknolojiler

Python, TensorFlow/Keras, Gensim, NLTK, scikit-learn, Pandas, Flask, BeautifulSoup, HTML, CSS, JavaScript

## Çalıştırma

Python 3.11 ile çalıştırın. Eğitilmiş model ve veri seti depoda yer almaz, ikisi de `ai/` klasörüne eklenmelidir.

1. Kütüphaneleri kurun:

   ```bash
   pip install -r requirements.txt
   ```

2. `Body` (haber metni) ve `Label` (1 doğru, 0 sahte) sütunları olan veri setini `ai/dataset.csv` adıyla kaydedin.
3. Modeli eğitin:

   ```bash
   python ai/trainer.py
   ```

4. Sunucuyu başlatıp http://127.0.0.1:5000 adresini açın:

   ```bash
   python server.py
   ```
