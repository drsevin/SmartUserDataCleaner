from collections import defaultdict

def deduplicate_users(users:list, key_fields: list = ["email","phone"]) -> list:
    """
    users: list of dictionaries
    key_fields: hangi alanlara göre duplicate kontrolü yapılacak
    """

    seen = defaultdict(set)
    unique_users = []

    for user in users:
        # her kullanıcı için key tuple oluştur
        key = tuple(user[field].lower().strip() for field in key_fields if field in user)

        if key not in seen["keys"]:
            seen["keys"].add(key)
            unique_users.append(user)
    
    return unique_users

def remove_duplicates(users: list):
    """
    Email ve telefon bazlı duplicate kayıtları temizler.
    Returns:
        unique_users: list of dict (duplicates removed)
        duplicates_count: int
    """
    seen = set()
    unique_users = []
    for u in users:
        # Email ve telefon kombinasyonunu anahtar olarak al
        key = (u.get("email", "").lower(), u.get("phone", ""))
        if key not in seen:
            unique_users.append(u)
            seen.add(key)
    
    duplicates_count = len(users) - len(unique_users)
    return unique_users, duplicates_count