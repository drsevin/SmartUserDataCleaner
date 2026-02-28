import csv
from collections import Counter

def generate_report(valid_users: list, invalid_users: list, duplicates_count: int, file_path="report_summary.csv"):
    total = len(valid_users) + len(invalid_users) + duplicates_count

    # Hangi alanlarda hata var
    field_errors = Counter()
    for user in invalid_users:
        for key, value in user.items():
            if key.endswith("_valid") and not value:
                field_errors[key] += 1

    # CSV’ye yaz
    with open(file_path, mode="w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["Metric", "Count"])
        writer.writerow(["Total Users", total])
        writer.writerow(["Valid Users", len(valid_users)])
        writer.writerow(["Invalid Users", len(invalid_users)])
        writer.writerow(["Duplicate Users Removed", duplicates_count])
        writer.writerow([])
        writer.writerow(["Field Error", "Count"])
        for field, count in field_errors.items():
            writer.writerow([field, count])
    
    print(f"Rapor oluşturuldu: {file_path}")

    