from iris import hesapla, ornekler, tahmin, model, X_test


def test_olasiliklar():
    for x in X_test:
        tur, p = hesapla(x)
        assert abs(sum(p.values()) - 1) < 1e-9
        assert tur == model.predict([x])[0]


def test_esik():
    a, p = tahmin(*ornekler[3], 70)
    b, q = tahmin(*ornekler[3], 60)
    assert "Düşük güven" in a and "Eşik karşılandı" in b
    assert p == q


if __name__ == "__main__":
    test_olasiliklar()
    test_esik()
    print("Kontroller geçti.")
