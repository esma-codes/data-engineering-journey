import requests

url = "https://data.cityofnewyork.us/resource/erm2-nwe9.json"

params = {
    "$limit": 5
}

response = requests.get(url, params=params, timeout=30)

print(response)
print(type(response))
print(response.status_code)
print(response.url)

response.raise_for_status()


# Headers
print("\n--- HEADERS ---")

print(response.headers)
print(type(response.headers))
print(response.headers.get("Content-Type"))


# Text
print("\n--- TEXT ---")

print(response.text[:300])
print(type(response.text))


# Content
print("\n--- CONTENT ---")

print(response.content[:300])
print(type(response.content))


# JSON Parsing
print("\n--- JSON ---")

data = response.json()

print(type(data))
print(len(data))
print(type(data[0]))


# Data Extraction - First Record
print("\n--- FIRST RECORD ---")

first_record = data[0]

print(first_record["unique_key"])
print(first_record["created_date"])
print(first_record["complaint_type"])


# Data Extraction - All Records
print("\n--- ALL RECORDS ---")

for record in data:
    unique_key = record.get("unique_key")
    borough = record.get("borough")
    status = record.get("status")
    created_date = record.get("created_date")

    print(unique_key, borough, status, created_date)


# Creating a New Dataset
print("\n--- EXTRACTED RECORDS ---")

extracted_records = []

for record in data:
    extracted_record = {
        "unique_key": record.get("unique_key"),
        "borough": record.get("borough"),
        "status": record.get("status"),
        "created_date": record.get("created_date"),
        "incident_zip": record.get("incident_zip"),
        "closed_date": record.get("closed_date")
    }

    extracted_records.append(extracted_record)

print(extracted_records)
print(len(extracted_records))
