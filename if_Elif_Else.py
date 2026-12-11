
# a = 10
# b = 10

# if (a < b):
#     print( "b Değeri a Değerinden büyük")
# elif ( a == b):
#     print (" a ve b değeri birbirine eşit")
# else:
#     print( "a Değeri b değerinden ")


karne_notu = 80

if ( karne_notu < 50):
    print("Sınıfta Kaldın")
else:
    print( " Sınıfı Geçtin")
    if(karne_notu < 70 ):
        print(" Belge Alamadın")
    elif(karne_notu > 70) and (karne_notu < 85):
        print("Teşekkür Belgesi Aldn")
    else:
        print(" Takdir Belgesi Aldın")