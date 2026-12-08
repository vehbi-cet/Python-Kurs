#Lists Default
#Tuple Değişmeyen Değer Daha Hızlı Çalışırlar
#Dictionary Listeleme gibi
# Sets İndexleyemeyiz Sıralayamayız çok çok hızlı çalışır

Oyunlar = {"Cyberpunk", "RDR2", "Sheep Farm Ville", "TLOU"}
Oyunlar2 = {"dls", "Pes", "OSM", "coc"}

# print(Oyunlar[0])

#Sorgulama

sonuc = "Ysh" in Oyunlar

# Oyunlar.add("FC27")
# Oyunlar.update(["HOW","Cedrick"])

# sonuc = len(Oyunlar)   

# Oyunlar.remove("RDR2")

# sonuc = Oyunlar.pop()

# Oyunlar.clear()
sonuc = Oyunlar.union(Oyunlar2)

print(sonuc)