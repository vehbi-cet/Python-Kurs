
iller = ["Trabzon", "Erzincan", "Erzurum", "Diyarbakır"]

sonuc = iller
sonuc = iller[3]
sonuc = iller[0:3]
sonuc = iller[2:]
sonuc = iller[:2]
sonuc = iller[-3]
sonuc = iller[-3:-1]

iller[0] = "Ankara"
iller[-2] = "Hınıs"

sonuc = len(iller)

sonuc = iller + ["Akçabat", "Geçit"]

del iller[2]

print(iller)
