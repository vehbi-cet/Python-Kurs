
# sayi = int(input("Sayı Giriniz: "))

# if ( sayi > 0):
#     if( sayi % 2 == 0):
#         print("Sayı hem pozitif hem de çift.")
#     else:
#         print("Sayı hem pozitif hem de tek")
# else:
#     print("Sayı Negatif")

# Uygulama - 2

# x = int(input("x : "))
# y = int(input("y : "))
# z = int(input("z : "))

# if( x > y) and (x > z):
#     print("x en büyük sayı")
# elif(y > x) and (y > z):
#     print("y en büyük sayı")
# else:
#     print("Z en büyük sayı")

# Uygulama 3

isim = (input("İsiminiz : "))
yas = int(input("Yaşınız : "))
egitim = input("Eğitim : ")

if(yas >= 18):
    if ( egitim == "lise" or egitim == "üniversite"):
        print("Ehliyet Alabilirsiniz")
    else:
        print(f'{isim} ehliyet alamıyorsun çünkü eğitim durumunuz yetersiz')
else:
    print(f'{isim} ehliyet aamıyorsun çünkü yaşınız yetmiyor.')