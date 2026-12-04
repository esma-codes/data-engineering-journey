import os
import time
import json
import logging
import requests

from pathlib import Path
from dotenv import load_dotenv


# Configure logging

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s"
)


# Load configuration

load_dotenv()

project_name = os.getenv("PROJECT_NAME")
api_url = os.getenv("API_URL")
api_limit = int(os.getenv("API_LIMIT", "1000"))
api_timeout = int(os.getenv("API_TIMEOUT", "30"))
api_max_records = int(os.getenv("API_MAX_RECORDS", "2500"))

api_max_attempts = int(os.getenv("API_MAX_ATTEMPTS", "3"))
api_backoff_seconds = int(os.getenv("API_BACKOFF_SECONDS", "2"))
api_page_delay = int(os.getenv("API_PAGE_DELAY", "1"))


# Validate configuration

if not api_url:
    raise ValueError("API_URL is required.")

if api_limit <= 0:
    raise ValueError("API_LIMIT must be positive.")

if api_timeout <= 0:
    raise ValueError("API_TIMEOUT must be positive.")

if api_max_records <= 0:
    raise ValueError("API_MAX_RECORDS must be positive.")

if api_max_attempts <= 0:
    raise ValueError("API_MAX_ATTEMPTS must be positive.")

if api_backoff_seconds <= 0:
    raise ValueError("API_BACKOFF_SECONDS must be positive.")

if api_page_delay < 0:
    raise ValueError("API_PAGE_DELAY cannot be negative.")


# Retry configuration

retryable_status_codes = {
    429, 500, 502, 503, 504
}


# Fetch a page with retry

def fetch_page(url, params, headers, timeout):

    for attempt in range(1, api_max_attempts + 1):

        retry_after = None

        try:
            response = requests.get(
                url,
                params=params,
                headers=headers,
                timeout=timeout
            )

            response.raise_for_status()

            return response.json()

        except requests.exceptions.HTTPError as error:

            status_code = error.response.status_code

            if status_code not in retryable_status_codes:
                logging.error(f"Non-retryable HTTP error: {status_code}")
                raise

            logging.warning(f"Retryable HTTP error: {status_code}")

            retry_after = error.response.headers.get("Retry-After")

            if attempt == api_max_attempts:
                logging.error("Maximum attempts reached.")
                raise

        except requests.exceptions.SSLError:

            logging.error("SSL verification failed.")
            raise

        except (
            requests.exceptions.Timeout,
            requests.exceptions.ConnectionError
        ):

            logging.warning("Timeout or connection error.")

            if attempt == api_max_attempts:
                logging.error("Maximum attempts reached.")
                raise

        except requests.exceptions.JSONDecodeError:

            logging.error("Invalid JSON response.")
            raise

        except requests.exceptions.RequestException:

            logging.error("Non-retryable request error.")
            raise


        # Calculate exponential backoff

        delay = api_backoff_seconds * (2 ** (attempt - 1))

        if retry_after is not None:

            if not retry_after.isdecimal():
                raise ValueError(
                    "Unsupported Retry-After format."
                )

            delay = max(delay, int(retry_after))

        if delay > 60:
            raise RuntimeError(
                "Retry delay exceeds the allowed limit."
            )

        logging.warning(
            f"Attempt {attempt} failed. "
            f"Retrying in {delay} seconds."
        )

        time.sleep(delay)


# Prepare headers

headers = {
    "Accept": "application/json",
    "User-Agent": "NYC311-Pipeline"
}


# Initialize pagination

all_records = []
offset = 0
page_number = 1

logging.info(f"Starting project: {project_name}")
logging.info(f"Page size: {api_limit}")
logging.info(f"Target records: {api_max_records}")


# Pagination loop

while len(all_records) < api_max_records:

    remaining = api_max_records - len(all_records)
    page_limit = min(api_limit, remaining)

    params = {
        "$limit": page_limit,
        "$offset": offset,
        "$select": "unique_key,borough,status,created_date,incident_zip,closed_date",
        "$order": "unique_key DESC"
    }

    logging.info(
        f"Fetching page {page_number} | "
        f"Limit: {page_limit} | Offset: {offset}"
    )

    data = fetch_page(
        api_url,
        params,
        headers,
        api_timeout
    )


    # Validate response structure

    if not isinstance(data, list):
        raise ValueError("Expected a list of records.")


    # Check for empty response

    if not data:
        logging.info("No more records available.")
        break


    # Accumulate records

    all_records.extend(data)

    logging.info(f"Records received: {len(data)}")
    logging.info(f"Total records: {len(all_records)}")


    # Check for last page

    if len(data) < page_limit:
        logging.info("Last page reached.")
        break


    # Move to next page

    offset += len(data)
    page_number += 1


    # Delay between successful pages

    if len(all_records) < api_max_records:
        time.sleep(api_page_delay)


# Check duplicate IDs

record_ids = [
    record["unique_key"] for record in all_records
]

unique_ids = set(record_ids)

duplicate_count = len(record_ids) - len(unique_ids)


# Ingestion summary

logging.info("--- INGESTION SUMMARY ---")
logging.info(f"Target records: {api_max_records}")
logging.info(f"Total records: {len(all_records)}")
logging.info(f"Unique records: {len(unique_ids)}")
logging.info(f"Duplicate IDs: {duplicate_count}")

if duplicate_count > 0:
    logging.warning("Duplicate record IDs detected.")


# Validate records before saving

if not all_records:
    raise ValueError("No records available to save.")

if duplicate_count > 0:
    raise ValueError("Duplicate record IDs detected.")

if len(all_records) < api_max_records:
    logging.warning("Fewer records received than requested.")


# Prepare output paths

base_dir = Path(__file__).resolve().parent

output_dir = base_dir / "data" / "raw"

output_dir.mkdir(parents=True, exist_ok=True)

output_path = output_dir / "nyc_311_api.jsonl"

temp_path = output_path.with_suffix(".jsonl.tmp")


# Save records using atomic replacement

logging.info("Saving records to JSONL file.")

try:

    with temp_path.open("w", encoding="utf-8") as file:

        for record in all_records:

            file.write(
                json.dumps(record, ensure_ascii=False) + "\n"
            )

    temp_path.replace(output_path)

except OSError:

    logging.error("Failed to save records.")
    raise

finally:

    temp_path.unlink(missing_ok=True)


# Storage summary

file_size = output_path.stat().st_size

logging.info("--- STORAGE SUMMARY ---")
logging.info(f"Saved records: {len(all_records)}")
logging.info(f"Output file: {output_path}")
logging.info(f"File size: {file_size} bytes")

logging.info("API ingestion completed successfully.")
