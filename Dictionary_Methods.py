
arabaLamborgini = {
    "Marka" : "Lamborgini",
    "Model": "Urus",
    "Yil": "2026",
}

#Değere Erişme

# Sonuc = arabaLamborgini ["Marka"]
# Sonuc = arabaLamborgini.get("Yil")

# Sorgulama İşlemleri
# sonuc = "Marka" in arabaLamborgini
# sonuc = len(arabaLamborgini)

#Ekleme İşlemleri

# arabaLamborgini["Renk"] = "Siyah"

#Silme İşlemleri

#arabaLamborgini.pop("Yil")

# arabaLamborgini.popitem()

# del arabaLamborgini["Model"]

# del arabaLamborgini

# arabaLamborgini.clear()

#Objeyi Kopyalama

# Araba = arabaLamborgini.copy()

# Araba["Marka"] = "Ferrari"

# Değer Güncelemme

arabaLamborgini.update({
    "Marka" : "Bugatti",
    "Yil" : "2028",
    "Renk": "Lacivert",
})

print(arabaLamborgini)