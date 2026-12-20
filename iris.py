"""Dört ölçüden süsen türü tahmini."""
import csv
import json
from pathlib import Path

from sklearn.datasets import load_iris
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

# Etiketler doğrudan tür adlarıdır.
veri = load_iris()
X = veri.data
y = veri.target_names[veri.target]
X_egitim, X_test, y_egitim, y_test = train_test_split(
    X, y, test_size=0.20, random_state=42, stratify=y
)

# Ölçekleme parametrelerini yalnızca eğitim kümesinden öğren.
model = make_pipeline(StandardScaler(), LogisticRegression(max_iter=500))
model.fit(X_egitim, y_egitim)
dogruluk = model.score(X_test, y_test)
print(f"Test doğruluğu: {dogruluk:.2%}")


def hesapla(olculer):
    oranlar = model.predict_proba([olculer])[0]
    puanlar = dict(zip(model.classes_, oranlar.tolist()))
    tur = max(puanlar, key=puanlar.get)
    return tur, puanlar


# Farklı güven düzeylerini ve bir hatayı göstermek için seçilen kayıtlar.
indeksler = [0, 2, 10, 1, 23]
ornekler = X_test[indeksler].tolist()
klasor = Path("outputs")
klasor.mkdir(exist_ok=True)
with (klasor / "sonuclar.csv").open("w", encoding="utf-8", newline="") as dosya:
    yaz = csv.writer(dosya)
    yaz.writerow(["test_id", "canak_boy", "canak_en", "tac_boy", "tac_en",
                  "gercek", "tahmin", "guven_yuzde"])
    for i in indeksler:
        tur, puanlar = hesapla(X_test[i])
        satir = [i, *X_test[i], y_test[i], tur, round(100 * puanlar[tur], 2)]
        yaz.writerow(satir)
        print(*satir)

tahminler = model.predict(X_test)
ozet = {"egitim": len(y_egitim), "test": len(y_test),
        "dogru": int(sum(tahminler == y_test)), "dogruluk": dogruluk}
with (klasor / "metrikler.json").open("w", encoding="utf-8") as dosya:
    json.dump(ozet, dosya, indent=2)


import gradio as gr


def tahmin(c_boy, c_en, t_boy, t_en, esik):
    tur, puanlar = hesapla([c_boy, c_en, t_boy, t_en])
    guven = 100 * puanlar[tur]
    durum = "Eşik karşılandı" if guven >= esik else "Düşük güven • Ölçüleri kontrol edin"
    return f"### {tur.capitalize()} · %{guven:.2f}\n\n{durum}", puanlar


with gr.Blocks(title="Süsen türü", theme=gr.themes.Soft(primary_hue="teal")) as demo:
    gr.Markdown("# Süsen çiçeğinin türü nedir?\nDört ölçüyü santimetre olarak girin veya aşağıdan bir örnek seçin.")
    with gr.Row():
        with gr.Column():
            alanlar = []
            adlar = ["Çanak yaprak boyu", "Çanak yaprak eni",
                     "Taç yaprak boyu", "Taç yaprak eni"]
            for j, ad in enumerate(adlar):
                alanlar.append(gr.Slider(float(X[:, j].min()), float(X[:, j].max()),
                                         value=ornekler[3][j], step=0.1, label=ad + " (cm)"))
            esik = gr.Slider(0, 100, value=70, step=1, label="Güven eşiği (%)")
            dugme = gr.Button("Türü tahmin et", variant="primary")
        with gr.Column():
            sonuc = gr.Markdown("### Tahmin bekleniyor")
            cubuklar = gr.Label(label="Tür olasılıkları", num_top_classes=3)
            gr.Markdown("Güven, en yüksek sınıf olasılığıdır. Eşik yalnızca uyarıyı değiştirir. Ölçü veya eşik değişince düğmeye tekrar basın.")
    gr.Examples(ornekler, inputs=alanlar, label="Test kümesinden beş örnek")
    dugme.click(tahmin, alanlar + [esik], [sonuc, cubuklar])

if __name__ == "__main__":
    demo.launch(share=True)
