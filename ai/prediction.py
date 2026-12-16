
from keras.models import load_model
from keras.utils import pad_sequences
import nltk
from nltk.corpus import stopwords
import re
import pickle
import warnings

warnings.filterwarnings('ignore')
maxlen = 1000

# Bir metini stopword kelimelerden, noktalama işaretlerinden, linklerden ve gereksiz yapılardan temizleyen optimizasyon fonksiyonu.
# Yapay zeka tarafından yorumlanacak veri ilk olarak bu aşamadan geçer
def optimizasyon(metin):
    stop_words = set(stopwords.words('turkish'))
    noktalamaIsaretleri = ['•', '!', '"', '#', '”', '“', '$', '%', '&', "'", '–', '(', ')', '*', '+', ',', '-', '.', '/', ':', ';', '<', '=', '>', '?', '@', '[', '\\', ']', '^', '_', '`', '{', '|', '}', '~', '0', '1', '2', '3', '4', '5', '6', '7', '8', '9', '…']
    stop_words.update(noktalamaIsaretleri)
    metin = metin.lower()
    metin = re.sub(r'http\S+', '', metin)
    metin = re.sub('\[[^]]*\]', '', metin)
    metin = (" ").join([word for word in metin.split() if not word in stop_words])
    metin = "".join([char for char in metin if not char in noktalamaIsaretleri])
    return metin

# Eğitimde kaydedilen tokenizer ile düz metin, yapay zekanın yorumlayacağı hale getirilir.
def metinDonustur(testData):
    testData_tok = tokenizer.texts_to_sequences([testData.split()])
    return pad_sequences(testData_tok, maxlen=maxlen)

# Bu python dosyasını kendi başına çalıştırmayacağız. Bir dizin yukarıdaki server.py'dan modül olarak çağıracağız. Bu nedenle
# Dosya path leri yazılırken çağırıcı modülün konumuna göre yazılır.
# Eğitim sırasında oluşan kelime numaralarını yüklüyoruz.
with open('ai/tokenizer.pkl', 'rb') as f:
    tokenizer = pickle.load(f)

# Daha önce eğittiğimiz yapay sinir ağı modelimizin ağırlıklarını yüklüyoruz.
model = load_model("ai/egitilmis_model2.h5")

# Bu fonksiyon parametre olarak bir metini alır. Gerekli işlemlerden geçirir ve yapay zeka tahminine göre "True" veya "False" döndürür.
def tahminEt(inputData):

    inputData = optimizasyon(inputData)
    testData = metinDonustur(inputData)

    print("haber : \n" + inputData)
    pred = model.predict(testData) 
    print(pred)
    if (pred > 0.5):
        print("Bu haber doğru olarak tahmin edilmiştir")
        return True
    else:
        print("Bu haber sahte olarak tahmin edilmiştir.")
        return False
    
if __name__ == "__main__":
    haber = input("Haber metnini giriniz:")
    tahminEt(haber)

