
sayilar = [11,9,10,7,8,31,7,7,7]
harfler = ["v","e","h","b","i","c","v","v"]

sonuc = min(sayilar)
sonuc = max(sayilar)
sonuc = min(harfler)
sonuc = max(harfler)

#ekleme ( append )
# sayilar.append(20)
# harfler.append("t")

# sayilar.insert(2,2)
# harfler.insert(6,"e")

#silme
# sayilar.pop()
# harfler.pop()
# sayilar.remove(9)
# harfler.remove("v")

#sıralama
# sayilar.sort()
# harfler.sort()
# sayilar.reverse()

adet = harfler.count("v")

print(sayilar.index(7))
print(harfler.index("i"))

sayilar.clear()

print(sayilar)