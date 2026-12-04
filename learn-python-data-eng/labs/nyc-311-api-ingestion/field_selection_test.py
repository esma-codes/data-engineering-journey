import requests

url = "https://data.cityofnewyork.us/resource/erm2-nwe9.json"


# Client-side: Request all fields

full_params = {
    "$limit": 100,
    "$order": "unique_key DESC"
}

full_response = requests.get(
    url,
    params=full_params,
    timeout=30
)

full_response.raise_for_status()

full_size = len(full_response.content)
full_data = full_response.json()


# Server-side: Request selected fields

selected_params = {
    "$limit": 100,
    "$order": "unique_key DESC",
    "$select": "unique_key,borough,status,created_date,incident_zip,closed_date"
}

selected_response = requests.get(
    url,
    params=selected_params,
    timeout=30
)

selected_response.raise_for_status()

selected_size = len(selected_response.content)
selected_data = selected_response.json()


# Check record IDs

full_ids = [record["unique_key"] for record in full_data]

selected_ids = [record["unique_key"] for record in selected_data]

print("Same record IDs:", full_ids == selected_ids)


# Calculate reduction

saved_bytes = full_size - selected_size

reduction_percentage = (saved_bytes / full_size) * 100


# Display results

print("\n--- CLIENT-SIDE ---")
print(f"Records: {len(full_data)}")
print(f"Response size: {full_size} bytes")

print("\n--- SERVER-SIDE ---")
print(f"Records: {len(selected_data)}")
print(f"Response size: {selected_size} bytes")

print("\n--- OPTIMIZATION RESULTS ---")
print(f"Saved bytes: {saved_bytes}")
print(f"Size reduction: {reduction_percentage:.2f}%")
