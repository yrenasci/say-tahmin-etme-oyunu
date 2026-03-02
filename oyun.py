# deneme
import random
print ("SAYI TAHMİN OYUNUNA HOŞ GELDİNİZ ! LÜTFEN 1-100 ARASINDA SAYI GİRİNİZ :)")
sayi = random.randint(0,100)
sayi_tahmin_hakki = 15
while 1:

    tahmin = int(input("tahmin : "))
    
    if tahmin == sayi :
        print("Tebrikler ! Random Sayi : " + str(sayi))
    else:
        print(" Tekrar Sayı Giriniz :")
        sayi_tahmin_hakki -= 1

    if sayi_tahmin_hakki == 0:
        print("Tahmin Hakkınız Bitmiştir. Bilgisayarın seçtiği sayı :" + str(sayi))