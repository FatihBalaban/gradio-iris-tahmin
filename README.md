# Süsen türü tahmini • Gradio

Çanak ve taç yaprağın boy ve en ölçülerinden üç süsen türü arasında tahmin yapan bir web uygulaması. Her giriş santimetre cinsindendir. Model her türün olasılığını ve en yüksek olasılığı güven skoru olarak gösterir.

## Veri ve yöntem

[UCI Iris](https://archive.ics.uci.edu/dataset/53/iris) (R. A. Fisher, CC BY 4.0) verisinin [scikit-learn sürümü](https://scikit-learn.org/stable/modules/generated/sklearn.datasets.load_iris.html) kullanılır. İndirme gerekmez. 150 kayıt tür oranları korunarak 120 eğitim ve 30 test kaydına ayrılır. StandardScaler ve lojistik regresyon aynı işlem hattında eğitilir.

## Google Colab

1. [Colab](https://colab.research.google.com/) üzerinden Dosya → Not defteri yükle ile **Iris.ipynb** dosyasını açın.
2. Yeni bir CPU oturumunda Çalışma zamanı → Tümünü çalıştır seçeneğini kullanın. Paket kurulumu yeniden başlatma isterse oturumu yeniden başlatıp hücreleri tekrar çalıştırın.
3. Son hücredeki `share=True` uygulamayı herkese açar. Çıktıdaki geçici **gradio.live** bağlantısını kopyalayıp paylaşın. Çalışma zamanını açık tutun. Bağlantı kapanırsa yeni bir oturumda yeniden çalıştırın.
4. Bir örnek seçin ve **Türü tahmin et** düğmesine basın. Eşik değişince tekrar basın. Kişisel bilgi girmeyin.
5. Dosyalar panelinde outputs klasöründeki CSV ve JSON dosyalarını indirin. Ekran görüntüsünü tarayıcıdan ayrıca kaydedin.

## Yerel çalışma

Python 3.12 ile test edildi. Yeni bir sanal ortamda proje dizininden çalıştırın.

```bash
python -m pip install -r requirements.txt
python test_iris.py
python iris.py
```

Terminaldeki yerel adresi açın. Paylaşım sunucusuna erişilemiyorsa yerel adres çalışabilir. Sadece yerel kullanım için son satırdaki share değerini False yapın. Ctrl+C ile kapatın.

## Sonuçlar

Test doğruluğu **28/30 (%93,33)**. Aşağıdakiler farklı güven düzeyleri için seçilmiş örneklerdir. Sıra çanak boyu, çanak eni, taç boyu, taç eni şeklindedir.

|Test no|Ölçüler (cm)|Gerçek|Tahmin|Güven|
|---|---|---|---|---|
|0|4.4 / 3.0 / 1.3 / 0.2|setosa|setosa|%97,88|
|2|4.9 / 2.4 / 3.3 / 1.0|versicolor|versicolor|%84,25|
|10|7.3 / 2.9 / 6.3 / 1.8|virginica|virginica|%91,49|
|1|6.1 / 3.0 / 4.9 / 1.8|virginica|virginica|%62,70|
|23|6.1 / 2.6 / 5.6 / 1.4|virginica|versicolor|%51,45|

[CSV](outputs/sonuclar.csv) · [Metrikler](outputs/metrikler.json) · [Akış şeması](akis.png) · [Rapor](Rapor.pdf)

![Gradio üzerinde düşük güven örneği](outputs/arayuz.png)

## Sınırlılıklar

- Eğitim verisi yalnızca üç tür içerir. Başka bir tür girilirse model yine bu üçünden birini seçer.
- Tek test ayrımında yalnızca 30 kayıt vardır. Bir ek hata doğruluğu yaklaşık 3,33 yüzde puan düşürür.
- Olasılıklar ayrıca kalibre edilmemiştir. Güven skoru bireysel doğruluk garantisi vermez.
- Kaydırıcılar tek tek gözlenen aralıklarla sınırlıdır. Birlikte gerçekçi olmayan ölçüler seçilebilir.
