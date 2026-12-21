ogr_ad = "Yasin"
ogr_yas= 26
uni_ad = "YTÜ"
AGNO = 3.33
mezun_mu = True
print((ogr_ad), type(ogr_ad))
print((ogr_yas),  type(ogr_yas))
print((uni_ad), type(uni_ad))
print((AGNO), type(AGNO))
print((mezun_mu),type(mezun_mu))    

print("Ad:", ogr_ad)
print("Yaş:", ogr_yas)
print("Üniversite Adı:", uni_ad)
print("Genel Not Ortalaması:", AGNO)
print("Mezun mu:", mezun_mu)    

#%%
student_name = input("Lütfen isminizi giriniz: ")
student_age = int(input("Lütfen yaşınızı giriniz: "))
uni_name = input("Lütfen üniversitenizin adını giriniz: ")
AGNO_score = float(input("Lütfen Genel Not Ortalamanızı giriniz: "))
mezun_mu = input("Lütfen Mezun durumunuzu bildiriniz (True/False:) ")



print("Ad:", student_name)
print("Yaş:", student_age)
print("Üniversite Adı:", uni_name)
print("Genel Not Ortalaması:", AGNO_score)

mezun_mu = mezun_mu.strip().lower()

if mezun_mu== "true":
    print("Mezun mu:", "Evet")
elif mezun_mu=="false":
    print("Mezun mu:", "Hayır")
else:
    print("Hatalı Girdi.")
