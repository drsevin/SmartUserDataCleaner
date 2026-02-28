import re

def is_valid_email(email:str) -> bool:
    pattern = r"^[\w\.-]+@[\w\.-]+\.\w+$"
    return re.match(pattern,email) is not None

def is_valid_phone(phone:str) -> bool:
    # +905xxxxxxxx formatı
    return phone.startswith("+90") and len(phone) == 13

def is_valid_age(age) -> bool:
    if age is None:
        return False
    return 0 < age < 120

def validate_user(user: dict) -> dict:
    return {
        "email_valid" : is_valid_email(user["email"]),
        "phone_valid": is_valid_phone(user["phone"]),
        "age_valid": is_valid_age(user["age"],)
    }