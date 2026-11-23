from datetime import date

print("Merhaba! Yaş hesaplama programına hoş geldin.")

ad = input("Adın nedir? ")
dogum_yili = int(input("Doğum yılın nedir? "))

su_an = date.today().year

if dogum_yili > su_an:
    print("Hata: Gelecekte bir doğum yılı giremezsin!")
else:
    yas = su_an - dogum_yili
    print(f"Merhaba {ad}! {yas} yaşındasın. Hoş geldin!")
