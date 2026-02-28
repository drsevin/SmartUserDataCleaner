import csv
from src.cleaner import clean_user
from src.validator import validate_user
from src.deduplicator import deduplicate_users
from src.report import generate_report
from src.deduplicator import remove_duplicates
import random

def load_users(file_path):
    users = []
    with open(file_path, mode = 'r') as file:
        csvFile = csv.DictReader(file)

        for line in csvFile:
            users.append(line)

    return users


if __name__ == "__main__":
    users = load_users('data/raw_users.csv')

    cleaned_users = [clean_user(u) for u in users]

    #deduplicate kontrolü
    unique_users = deduplicate_users(cleaned_users, key_fields=["email","phone"])
    print(f"Toplam kullanıcı: {len(cleaned_users)}, Unique kullanıcı: {len(unique_users)}")

    #cleaned_users = []
    valid_users = []
    invalid_users = []


    for user in unique_users:
        #cleaned = clean_user(user)
        #cleaned_users.append(cleaned)
        validation = validate_user(user)

        #tüm valid alanlar True ise valid_users
        if all(validation.values()):
            valid_users.append(user)
        else:
            #invalid users için valid + validation info yazıyoruz
            invalid_users.append({**user,**validation})

    
  

    if valid_users:
        with open("data/valid_users.csv", mode = "w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=valid_users[0].keys())
            writer.writeheader()
            writer.writerows(valid_users)
        print("valid_users.csv oluşturuldu")
    
    if invalid_users:
        with open("data/invalid_users.csv", mode = "w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=invalid_users[0].keys())
            writer.writeheader()
            writer.writerows(invalid_users)
        print("invalid_users.csv oluşturuldu")

    # cleaned_users.csv tüm temiz kullanıcılar (unique + validation öncesi)
    if unique_users:
        with open("output/cleaned_users.csv", mode="w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=cleaned_users[0].keys())
            writer.writeheader()
            writer.writerows(unique_users)

        print("cleaned_users.csv (duplicate kaldırıldı) oluşturuldu")

    unique_users, duplicates_count = remove_duplicates(valid_users)

    generate_report(
        valid_users=unique_users,
        invalid_users=invalid_users,
        duplicates_count=duplicates_count,
        file_path="data/report_summary.csv"
    )