kelime=input("analiz edilecek kelmiyi girin:")

uzunluk=len(kelime)
harfler=''

for harf in kelime:
    if harf not in harfler:
        harfler+=harf


sıklık=''

for h in harfler:
    sayaç=0
    for k in kelime:
        if h==k:
            sayaç+=1

            sıklık+=f"\n\t\t{h} harfi {sayaç} kez geçiyor"

print("\n**********************************************************************")
print(f"\tkelime {uzunluk} harften oluşuyor")

print("\tkelimede",end="")
print(*harfler, sep=",",end="")
print("harfleri bulunuyor")

print("\tkelimede:")
print(sıklık)
print("\n**********************************************************************")