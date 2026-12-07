
arabaLamborgini = {
    "Marka" : "Lamborgini",
    "Model": "Urus",
    "Yil": "2026",
}

#Değere Erişme

# Sonuc = arabaLamborgini ["Marka"]
# Sonuc = arabaLamborgini.get("Yil")

# Sorgulama İşlemleri
sonuc = "Model" in arabaLamborgini 

print(sonuc)