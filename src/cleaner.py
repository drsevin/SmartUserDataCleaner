import re #regex importu

def clean_name(name: str) -> str: # girdisi ve çıktısı string olcak anlamında
    name = name.strip()
    name = name.lower()
    return name.title()

def clean_email(email: str) -> str:
    email = email.strip()
    return email.lower()

def clean_phone(phone: str) -> str:
    phone = phone.strip()
    phone = re.sub("\D","",phone) #sadece rakamlar

    if phone.startswith("0"):
        phone = "9" + phone # 0532 -> 90532
    if not phone.startswith("90"):
        phone = "90" + phone
    
    return "+" + phone

def clean_city(city: str) -> str:
    city = city.strip()
    city = city.lower()
    return city.title()

def clean_age(age: str):
    age = age.strip()
    if age.isdigit():
        return int(age)
    return None

def clean_user(user: dict) -> dict: #girdi user alıyo, user dictionary fonksiyonun dönüşü de dictionary
    return { #bozuk csv dosyası verilerini alır ilgili fonksiyonlara gönderir, temizlenmiş veriyel yeni bir dictionary oluşturur, orijinal veri duruyor temizlenmiş yeni veri üretiyoruz
        "name": clean_name(user["name"]),
        "email": clean_email(user["email"]),
        "phone": clean_phone(user["phone"]),
        "city": clean_city(user["city"]),
        "age": clean_age(user["age"]),
    }


