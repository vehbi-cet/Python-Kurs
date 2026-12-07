
# # sehirler = ["Erzincan", "Erzurum"]
# # plaka = [24, 25]

# # print(plaka[0],sehirler[0])
# # print(plaka[1], sehirler[1])

# # print(plaka[sehirler.index("Erzurum")])
# # print(plaka[sehirler.index("Erzincan")])

# plakalar = {"Trabzon": 61, "Erzincan": 24}

# print(plakalar["Trabzon"])
# print(plakalar["Erzincan"])

# plakalar["Erzurum"] = 25
# plakalar["Diyarbakır"] = 21

# print(plakalar)

urunler = {
    100:{
        "urunAdi" : "Dedorant",
        "urunAciklamasi": "Bergamotlu",
        "GarantiSüresi": 2,
        "Fiyati": [3,90]
    },
    101:{
            "urunAdi" : "Duş Jeli",
            "urunAciklamasi": "Naneli",
            "GarantiSüresi": 1,
            "Fiyatii": [5000,10000]
        }
}

sonuclarimiz = urunler[100]["Fiyati"]

KDV = urunler[100]["Fiyati"][1] + urunler[101]["Fiyatii"][1]

print(KDV)
print(type(urunler))