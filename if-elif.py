# if else elif
# kinolar  3+ 16+ 18+
# 12 string -> integer int()
# yosh = int(input("Yosh:"))
# if yosh > 18:
#     print("18+ kinolar mumkin")
# elif yosh > 16:
#     print("16+ kinolar mumkin")
# elif yosh > 3:
#     print("3+ kinolar mumkin")  
# else:
#     print("Bu kino hamma uchun")  

# converter m=>km
# 1 m=>km 2 km=>m

# 1km = 1000m
# 1m = 100dm

# q 
#loop break/continue









# input soraladi  print orqali chiqarish garak bo'ri bo'ri , ayiq ayiq , juja juja , lochin bu qush menga yoqadi , 
# har qanday hayvon bo'lsa bu hayvon trui notanish

 # input = input(input("Hayvon nomini kiriting:"))
 # if input == "bori":
 #     print("bo'ri")
 # elif input == "ayiq":
 #     print("ayiq")
 # elif input == "juja":
 #     print("juja")
 # else:
 #     print("notanish hayvon")

# def husniya_uygavazifa():
#     son1 = int(input("son1:"))
#     son2 = int(input("son2:"))
#     print(son1 + son2)


# def ikki_sonni_yigindisi(son1,son2,son3,son4,son5):

#  ikki_sonni_yigindisi(10,20,30,40,50)
#  ikki_sonni_yigindisi(5,15,25,35,45)
#  ikki_sonni_yigindisi(1,2,3,4,5)
        
# def qiymat_qaytar(son1,son2):
#     ayirma = son1 - son2
#     return ayirma


# print(qiymat_qaytar(50,20))

# ayirma1 = qiymat_qaytar(100,40)
# kopaytma1 = qiymat_qaytarmaydi(25,3)
# print(ayirma1)
            



# katta_son = int(input("Katta sonni kiriting:"))
# kichik_son = int(input("Kichik sonni kiriting:"))
# if katta_son >= kichik_son:
#     print(f"{katta_son} katta son")
# elif kichik_son >= katta_son:
#     print(f"{kichik_son} kichik son")
# else:
#     print("Sonlar teng")
    

# def solishtir(son1,son2):
#     if son1 >son2
#     print(f"{son1} {son2} dan katta") 
# elif son1 < son2
#     print(f"{son1} {son2} dan katta") 
# elif son1 == son2
#    print(f"{son1} {son2} ga teng") 

# solishtir


# # 1. Ikki sonni ayirmasini topadigan funksiya
# def ayirma(a, b):
#     return a - b


# # 2. Ikki sonni ko‘paytmasini topadigan funksiya
# def kopaytma(a, b):
#     return a * b


# # 3. Ikki sonni bo‘linmasini topadigan funksiya
# def bolinma(a, b):
#     if b == 0:
#         return "0 ga bo‘lish mumkin emas"
#     return a / b


# # 4. Ikki parametr beriladi, qaysi so‘z uzunligi katta bo‘lsa shu chiqadi
# def uzun_soz(soz1, soz2):
#     if len(soz1) > len(soz2):
#         print(f"{soz1} so‘zi {soz2} so‘zidan uzunroq")
#     elif len(soz2) > len(soz1):
#         print(f"{soz2} so‘zi {soz1} so‘zidan uzunroq")
#     else:
#         print("Ikkala so‘z uzunligi teng")


# # Funksiyalarni chaqirish
# print(ayirma(10, 3))
# print(kopaytma(4, 5))
# print(bolinma(20, 4))
# uzun_soz("salom", "xayr")
  


# def unliharflarni(text):
#     unlilar = ["a","e","i","o","u","o"]

#     for unli in unlilar:
#         print(f"{text} ning ichida {text.lower().count(unli)} unli {unli} harfi bor")

# unliharflarni("Assalom")

# def yigindi(a,b):
#     return a + b

# javob = yigindi(5,6)
# print(javob)

# 3-darajaga ko'taruvchi funksiya
# def PowerA3(x):
#     return x ** 3

# # Test sonlari
# A = 2.6
# B = 3.1
# C = -1.3

# # Qo'shimcha test sonlari
# D = 5
# E = -2

# # Calculating cubes
# cube_A = PowerA3(A)
# cube_B = PowerA3(B)
# cube_C = PowerA3(C)
# cube_D = PowerA3(D)
# cube_E = PowerA3(E)

# # Displaying results
# print(f"A ning 3-darajasi: {cube_A}")
# print(f"B ning 3-darajasi: {cube_B}")
# print(f"C ning 3-darajasi: {cube_C}")
# print(f"D ning 3-darajasi: {cube_D}")3
# print(f"E ning 3-darajasi: {cube_E}")


# son = -34.26
# if son > 0:
#     print("siz kiritga son musbar")
# else:
#     print("siz kiritgan son manfiy")

# son = int(input("ixtiyoriy son kiriting"))
# if son > 0:
#  print(son+1)
# else:
#  print("bu son manfiy")

# 3 ta son berilgan shu sonlarning ichida nechta musbat son borligini aniqlovchi funksiya yozing
# def count_positive_numbers(a, b, c):
#     count = 0
#     if a > 0:
#         count += 1
#     if b > 0:
#         count += 1
#     if c > 0:
#         count += 1
#     return count

# # Input three numbers from the user
# a = int(input("Birinchi sonni kiriting: "))
# b = int(input("Ikkinchi sonni kiriting: "))
# c = int(input("Uchinchi sonni kiriting: "))

# # Count positive numbers and display the result
# positive_count = count_positive_numbers(a, b, c)
# print(f"Musbat sonlar soni: {positive_count}")

# son1 = int(input)
# son2 = int(input)



# #6 misol

# a = int(input("a = "))
# b = int(input("b = "))

# if a > b:
#     print(a)
# else:
#     print(b)


# #7 misol

# a = int(input("a = "))
# b = int(input("b = "))

# if a < b:
#     print(1)
# else:
#     print(2)

# #8 misol

# a = int(input("a = "))
# b = int(input("b = "))

# if a > b:
#     print(a, b)
# else:
#     print(b, a)

# #9 misol

# A = float(input("A = "))
# B = float(input("B = "))

# if A > B:
#     A, B = B, A

# print("A =", A)
# print("B =", B)

# #10 misol

# A = int(input("A = "))
# B = int(input("B = "))

# if A != B:
#     s = A + B
#     A = s
#     B = s
# else:
#     A = 0
#     B = 0

# print("A =", A)
# print("B =", B)


# #11 misol

# A = int(input("A = "))
# B = int(input("B = "))

# if A != B:
#     m = max(A, B)
#     A = m
#     B = m
# else:
#     A = 0
#     B = 0

# print("A =", A)
# print("B =", B)


# #12 misol

# a = int(input("a = "))
# b = int(input("b = "))
# c = int(input("c = "))

# m = a
# if b < m:
#     m = b
# if c < m:
#     m = c

# print("Eng kichik son:", m)


# davomat = input("Muhammadjonning so'ligi qanday(yomon, o'rta, yaxshi):")

# if davomat == "yomon":
#     print("Ehh ustoz bugun MUhammadjon darsa galib bilmidi sababi uninig boshi og'rimoqda juda yomon ...")
# elif davomat == "o'rta":
#     print("Bilmadim bugun u kelmadimi yoki yoqmi")
# else:
#     print("Bugun darsda MUhammadjon eng faol o'quvchi bo'ladi sababi uning kayfiyati alo...")


# narx = int(input("AXV car shopping kampaniyasiga xush kelibsiz, sizga qanday mashina kerak:"))
# ism = input("iltimos ismingizni kiriting:")
# narx = int(input("Hozirda sizda necha mln so'm pul bor:"))
# print(f"Hurmatli {ism.capitalize()} sizning {narx} mln so'm pulingizga quyidagi avtomobillarni xarid qilishingiz mumkin:")

# if narx <= 10:
#     print("Lada Granta")
# elif narx <= 20:
#     print("Chevrolet Nexia")
# elif narx <= 30:
#     print("Hyundai Accent")
# elif narx <= 40:
#     print("Kia Rio")
# elif narx <= 50:
#     print("Toyota Camry")
# elif narx <= 60:
#     print("BMW 3 Series")
# elif narx <= 70:
#     print("Mercedes-Benz C-Class")
# elif narx <= 80:
#     print("Audi A4")
# elif narx <= 90:
#     print("Lexus IS")
# elif narx <= 100:
#     print("Porsche 911")
# else:
#     print("Sizning byudjetingizga mos avtomobil topilmadi, iltimos byudjetingizni oshiring yoki boshqa variantlarni ko'rib chiqing.")



# Smartphone shopping program
# print("Smartphone Shopping Kampaniyasiga Xush Kelibsiz!")
# ism = input("Iltimos, ismingizni kiriting: ")
# narx = int(input("Hozirda sizda qancha so'm pul bor: "))

# print(f"Hurmatli {ism.capitalize()}, sizning {narx} so'm pulingizga quyidagi smartfonlarni xarid qilishingiz mumkin:")

# if narx <= 10:
#     print("Redmi 9A")
# elif narx <= 20:
#     print("Samsung Galaxy A03")
# elif narx <= 30:
#     print("Realme C21")
# elif narx <= 40:
#     print("Samsung Galaxy A21s")
# elif narx <= 50:
#     print("VIVO Y21e")
# elif narx <= 60:
#     print("Samsung Galaxy A50")
# elif narx <= 70:
#     print("S25 UTRA")
# elif narx <= 80:
#     print("iPHONE 15 PRO MAX")
# elif narx <= 90:
#     print("IPHONE 16 PRO MAX")
# elif narx <= 10:
#     print("iPHONE 17 PRO MAX")
# else:
#     print("Sizning byudjetingizga mos smartfon topilmadi. Iltimos, byudjetingizni oshiring yoki boshqa variantlarni ko'rib chiqing.")



# son = 1
# while True:
#     kitob = input("Yaxshi ko'rgan kitobingizni kiriting :")
#     print(f"{kitob.title()} juda zo'r kitob")
# if kitob =="stop":
#     break
# print("Dastur tugadi")


# yosh = int(input("Salom yoshingiz nechada men sizga shunga qarab chipta narxini aytaman "))
# if yosh < 7:
#     print("sizga kirish 2000 so'm bo'ladi")
# elif 7<= yosh < 18:
#     print("sizga kirish 3000 so'm boladi")
# elif 18 <= yosh < 65 :
#     print("sizga kirish 10.000 so'm boladi")
# else:
#     print("sizga kirish bepul")

# telefonlar = []
# print("Telefonlar nomini kiriting : (malumot kiritishi xoxlamasangiz)")
# son = 1
# while True:
#     telefon =input(f"{son} - telefonni kiriting :")
#     if telefon == 'yoq':
#         break
#     telefonlar.append(telefon)
#     son += 1
# print(telefonlar)

# uzunlik = len(telefonlar)
# son2 = 0

# while son2 <= uzunlik:
#     savol = telefonlar.pop()
#     print(f"{savol} zo'r telefon amma ko'pchilikga yoqadi")
#     son2+=1



# def yigindi(a,b,c):
#     yigindi = a + b + c
#     print(yigindi)

# yigindi(154,356,554)

# # print(f"{natija} ** 2 = {natija**2}")

# def kopaytma(a,b,c,d):
#     """a,b,c,d qiymatlarni kopayma ko'rinishida chiqaruvchi function"""

# def darajaga_oshirish(a,b):
#     """a sonini b inchi darajasini aniqlovchi function"""

# def maxsimum(a,b):
#     """a va b sonlaridan kattasini aniqlovchi function"""

# def ishorani_aniqlash(a):
#     """a sonini manfiy yoki musbat yoki nolga teng ekanini aniqlovchi function """
    
# def salom_ber(ism):
#     """Foydalanuvchidan  ismni qabul qilib, unga salom beruvchi function"""

# def oliy_talimga_kirish(kirish_bali,ozingizning_balingiz):
#     """Oliy talimga kirishni aniqlash(sirtqi )"""


# def kopaytma(a, b, c, d):
#     """a,b,c,d qiymatlarni kopaytma ko'rinishida chiqaruvchi function"""
#     natija = a * b * c * d
#     return natija


# def darajaga_oshirish(a, b):
#     """a sonini b inchi darajasini aniqlovchi function"""
#     return a ** b


# def maksimum(a, b):
#     """a va b sonlaridan kattasini aniqlovchi function"""
#     if a > b:
#         return a
#     else:
#         return b


# def ishorani_aniqlash(a):
#     """a sonini manfiy yoki musbat yoki nolga teng ekanini aniqlovchi function"""
#     if a > 0: 
#         return "Musbat"
#     elif a < 0:
#         return "Manfiy"
#     else:
#         return "Nol"


# def salom_ber(ism):
#     """Foydalanuvchidan ismni qabul qilib, unga salom beruvchi function"""
#     return f"Salom, {ism}!"



# def yoshni_aniqlash(t_yil):
#     ism = input("Ismingiz nima ?: ")
#     familya = input("kimning erkatoy nabirasisiz ?: ")
#     """yoshni aniqlash function"""
#     natija = 2026 - t_yil
#     return f"Hurmatli {familya.title ()} {ism.title()} siz {natija} yoshdasiz"

# print(yoshni_aniqlash(2011))


# def qoshish_ayirish_kopaytirish(a,b,c):
#     """a,b,c sonlarini qoshish, ayirish, kopaytirish function"""
#     yigindi = a + b + c
#     ayirma = a - b - c
#     kopaytma = a * b * c
#     return f"Yig'indi: {yigindi}, Ayirma: {ayirma}, Kopaytma: {kopaytma}"

# print(qoshish_ayirish_kopaytirish(5, 3, 2))


# def yoshini_aniqlash(*son):

# def qoshish_ayirish_kopaytirish(a,b,c,d,e):
#     """orta geometrikni aniqlash"""
#     kopaytma = a * b * c * d * e
#     daraja =( 1/5)
#     natija = f"{a,b,}"
# def orta_geometrik(a,b,c,d,e,f,j):
#     """orta arfimetikni aniqlash"""
# print(orta_geometrik(5, 10, 15, 20, 25, 30, 35))

# mahsulot = ['olma', 'xoddoq','ruchka','pecheniya']
# print(f"Hush kelibsiz Bufertimizga bizda hozir {mahsulot} maxsulotlar mavjud siz qaysi mahsulotni xohlaysiz ?")

# def savdogarlik(mahsulot):
#     if maxsulot == 'olma':
#         print(f"Bizda {mahsulot} 10 ming so'm.      olasizmi?")
#     elif maxsulot == 'xoddoq':
#         print(f"Bizda {mahsulot} 5 ming so'm.      olasizmi?")
#     elif maxsulot == 'ruchka':
#         print(f"Bizda {mahsulot} 2 ming so'm.      olasizmi?")
#     elif maxsulot == 'pecheniya':
#         print(f"Bizda {mahsulot} 3 ming so'm.      olasizmi?")
#     else:
#         print("Kechirasiz, bizda bu mahsulot mavjud emas. Iltimos, boshqa mahsulot tanlang.")


# def transport_tanlash(masofa):
#     """Masofaga qarab transport vositasini tanlash funksiyasi"""
#     if masofa <= 5:
#         return "Piyoda boring (peshkom)."
#     elif masofa <= 10:
#         return "Velosipedda boring."
#     elif masofa <= 20:
#         return "Skuterda borish."
#     elif masofa <= 30:
#         return "Mashina bilan boring."
#     else:
#         return "Masofa juda uzoq, boshqa transport vositasini tanlang."

# # Foydalanuvchidan masofani so'rash
# masofa = int(input("Masofani kiriting (km): "))
# natija = transport_tanlash(masofa)
# print(natija)    


 

#add(a, b) – Ikki sonni qo‘shib qaytarsin.

# def add(a, b):
#     """Ikki sonni qo‘shib natijasini qaytaruvchi funksiya"""
#     return a + b

# # Funksiyani chaqirish
# son1 = int(input("Birinchi sonni kiriting: "))
# son2 = int(input("Ikkinchi sonni kiriting: "))

# natija = add(son1, son2)
# print(f"{son1} + {son2} = {natija}")


# def add(a, b):
#     """Ikki sonni ayirish natijasini qaytaruvchi funksiya"""
#     return a - b

# # Funksiyani chaqirish
# son1 = int(input("Birinchi sonni kiriting: "))
# son2 = int(input("Ikkinchi sonni kiriting: "))

# natija = add(son1, son2)
# print(f"{son1} - {son2} = {natija}")



# #sum_to_n(n) – 1 dan n gacha yig‘indini toping (while).
# def sum_to_n(n):
#     """1 dan n gacha yig‘indini topish funksiyasi"""
#     total = 0
#     i = 1
#     while i <= n:
#         total += i
#         i += 1
#     return total
# print(sum_to_n(65))  # 1 dan 10 gacha yig‘indini hisoblash



# # factorial(n) – n faktorialini hisoblasin.
# def factorial(n):
#     """n faktorialini hisoblash funksiyasi"""
#     if n < 0:
#         return "Faktorial faqat musbat sonlar uchun mavjud."
#     elif n == 0 or n == 1:
#         return 1
#     else:
#         result = 1
#         for i in range(9, n + 1):
#             result *= i
#         return result
    
# print(factorial(12))  # 6 faktorialini hisoblash

# count_digits(n) – Son nechta xonali ekanini toping.
# def count_digits(n):
#     """Son nechta xonali ekanini topish funksiyasi"""
#     if n < 0:
#         n = -n  # Manfiy sonni musbatga aylantirish
#     count = 0
#     while n > 0:
#         n //= 10  # Sonni 10 ga bo‘lib, xonalarni kamaytirish
#         count += 1
#     return count
# print(count_digits(1223321))  # Son nechta xonali ekanini hisoblash

# alo = input("Ixtiyoriy soz kiriting men uni bosh harflar bilan taqdim qilaman : ")

# def bosh_harfga_otkazish(alo):
#     natija = alo.upper()
#     return natija

# print(bosh_harfga_otkazish(alo))  


# alo = input("Ixtiyoriy soz kiriting men uni bosh harflar bilan taqdim qilaman : ")

# def bosh_harfga_otkazish(alo):
#     natija = alo.title()
#     return natija

# print(bosh_harfga_otkazish(alo))  



# def geometrik(*sonlar):
#    kopaytma = 1
#    daraja = len(sonlar)
#    for i in sonlar:
#     kopaytma = kopaytma * i
#     return f"{sonlar} royhat elementlarining orta  geometriki = {kopaytma**(1/daraja)}"

# print(geometrik(27,1,1))

