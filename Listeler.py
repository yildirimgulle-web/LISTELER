#list
gunler=["Pazartesi","Salı","Çarşamba","Perşembe"]
print(gunler[0])
print(gunler.count("Pazartesi"))
gunler.sort(reverse=True)
print(gunler)
gunler.pop(-1)
print(gunler)
gunler.remove("Salı")
print(gunler)
gunler.append("Cuma")
print(gunler)
gunler.insert(0,"Salı")
print(gunler)
days=gunler.copy()
print(days)
gunler.clear()
gunler.extend("HalilİbrahimKocabaşBighead")
print(gunler)

#Tuple
kullanicilar=("Melih","Halil","Şamil","Eren")
print(kullanicilar[0])
print(kullanicilar.count("Hali"))
print(kullanicilar.index("Halil"))

#Dictionary Sözlük
ulkeler={"Türkiye":"Ankara","Japonya":"Tokyo","Kolombiya":"Bogota"}
print(ulkeler["Türkiye"])
print(ulkeler.keys())
print(ulkeler.items())
print(ulkeler.values())
ulkeler.update({"Osmaniye","Adana"})
print(ulkeler)
ulkeler.get("Osmaniye")
print(ulkeler)