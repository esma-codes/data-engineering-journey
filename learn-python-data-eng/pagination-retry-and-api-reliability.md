# Pagination, Retry and API Pipeline Reliability

## 1. Overview

Reliable API ingestion requires more than successfully
sending an HTTP request.

A Data Engineering pipeline must also manage:

- Large datasets
- Multiple API requests
- Temporary network failures
- HTTP errors
- API rate limits
- Configuration validation
- Duplicate records
- Missing data
- Reliable file storage
- Data integrity verification
- Failure recovery
- Execution logging

This document describes the reliability mechanisms
implemented in the NYC 311 API Ingestion project.

The project uses a real public dataset rather than
synthetic data for its primary ingestion experiments.

---

## 2. Project Data Source

Data provider:

NYC Open Data

Dataset:

311 Service Requests from 2020 to Present

Dataset identifier:

```text
erm2-nwe9
```

Dataset page:

https://data.cityofnewyork.us/d/erm2-nwe9

API endpoint:

```text
https://data.cityofnewyork.us/resource/erm2-nwe9.json
```

The project retrieves service request records
through HTTP GET requests.

The final pipeline requests six fields:

```text
unique_key
borough
status
created_date
incident_zip
closed_date
```

Server-side field selection reduces unnecessary
data retrieval.

The pipeline preserves the selected source records
in JSONL format for future processing.

---

## 3. Pagination

Pagination is the process of retrieving a dataset
through multiple smaller requests instead of
attempting to retrieve everything in one request.

Large API responses may increase:

- Memory consumption
- Network transfer requirements
- Request duration
- JSON parsing costs
- Timeout risk

APIs may also restrict the maximum number of
records returned by an individual request.

Pagination allows a client to retrieve data
in manageable groups.

### Common Pagination Terminology

| Term | Definition |
|------|------------|
| Page | A group of returned records |
| Page Size | Maximum requested records per page |
| Offset | Number of records skipped |
| Batch | A group of records processed together |
| Cursor | A value identifying a continuation position |
| Pagination | Retrieval through multiple pages |

---

## 4. Common Pagination Approaches

APIs may implement different pagination mechanisms.

| Approach | Description |
|----------|-------------|
| Offset-based | Uses a record offset and a limit |
| Page-based | Uses page numbers and page sizes |
| Cursor-based | Uses a continuation token or cursor |
| Keyset-based | Uses an ordered field to identify the next position |

The correct approach depends on the API.

The NYC 311 project uses offset-based pagination
because the Socrata API supports the following
query parameters:

```text
$limit
$offset
$order
```

Cursor-based and keyset-based pagination remain
potential topics for future ingestion projects.

---

## 5. The $limit Parameter

The $limit parameter specifies the maximum
number of requested records.

Example:

```python
params = {
    "$limit": 1000
}
```

This requests up to 1,000 records.

The API may return fewer records if fewer
matching records are available.

SQL equivalent:

```sql
SELECT *
FROM nyc_311
LIMIT 1000;
```

---

## 6. The $offset Parameter

The $offset parameter specifies how many
records should be skipped before returning
the requested results.

Example:

```python
params = {
    "$limit": 1000,
    "$offset": 2000
}
```

This request skips the first 2,000 records
in the selected ordering and requests up
to 1,000 additional records.

### Pagination Example

| Request | Limit | Offset |
|---------|-------|--------|
| 1 | 1000 | 0 |
| 2 | 1000 | 1000 |
| 3 | 1000 | 2000 |
| 4 | 1000 | 3000 |
| 5 | 1000 | 4000 |

The offset increases as records are retrieved.

---

## 7. Deterministic Ordering

Pagination should use a consistent ordering
whenever the data source supports it.

The NYC 311 pipeline uses:

```python
"$order": "unique_key DESC"
```

This establishes an ordering based on
record identifiers.

The source represents unique_key as text.

Therefore, this ordering should not automatically
be interpreted as numeric or chronological ordering.

### Why Ordering Matters

Without an explicit ordering, separate requests
may return records in an unexpected sequence.

However, deterministic ordering does not
guarantee a consistent snapshot when the
underlying dataset is changing.

For example:

```text
Request Page 1
       |
       v
Source Dataset Changes
       |
       v
Request Page 2
```

New or deleted source records may change
the positions of other records.

Potential consequences include:

- Duplicate records
- Skipped records
- Inconsistent results across pages

Duplicate detection helps identify one of these
problems but cannot prove that no records
were skipped.

---

## 8. Pagination Configuration

The project manages pagination through
environment variables.

Example:

```dotenv
API_LIMIT=1000
API_MAX_RECORDS=2500
API_TIMEOUT=30
```

### Configuration Responsibilities

| Variable | Purpose |
|----------|---------|
| API_LIMIT | Maximum requested records per page |
| API_MAX_RECORDS | Maximum total target records |
| API_TIMEOUT | Connection and read timeout configuration |

The page size and total target are
independent settings.

Python configuration:

```python
import os

api_limit = int(
    os.getenv("API_LIMIT", "1000")
)

api_max_records = int(
    os.getenv("API_MAX_RECORDS", "2500")
)
```

Configuration validation:

```python
if api_limit <= 0:
    raise ValueError("API_LIMIT must be positive.")

if api_max_records <= 0:
    raise ValueError("API_MAX_RECORDS must be positive.")
```

Positive values help ensure that the
pagination process can make progress.

---

## 9. Initializing Pagination State

The ingestion program initializes three
variables before entering the pagination loop.

```python
all_records = []

offset = 0

page_number = 1
```

### Variable Responsibilities

| Variable | Type | Purpose |
|----------|------|---------|
| all_records | list | Stores retrieved records |
| offset | int | Current API offset |
| page_number | int | Current page number for logging |

The all_records list accumulates records
from every successful request.

The offset controls which portion of
the dataset should be requested next.

The page number is used to make execution
logs easier to understand.

---

## 10. The Pagination While Loop

The pipeline continues requesting records
until the configured target is reached
or a termination condition occurs.

```python
while len(all_records) < api_max_records:
```

The len() built-in function returns the
number of accumulated records.

Example:

```text
Current records: 1000
Target records: 2500
Condition: True
```

After collecting 2,500 records:

```text
Current records: 2500
Target records: 2500
Condition: False
```

The loop terminates automatically when
the condition becomes false.

---

## 11. Remaining Records and min()

The final page may require fewer records
than the configured page size.

The pipeline calculates the remaining
number of required records.

```python
remaining = api_max_records - len(all_records)
```

The next request size is calculated using:

```python
page_limit = min(api_limit, remaining)
```

The min() function is a Python built-in
function that returns the smallest value
among its arguments.

Example:

```python
min(1000, 500)
```

Result:

```text
500
```

### Project Pagination Plan

| Page | Remaining Before Request | Limit | Offset |
|------|--------------------------|-------|--------|
| 1 | 2500 | 1000 | 0 |
| 2 | 1500 | 1000 | 1000 |
| 3 | 500 | 500 | 2000 |

This prevents the final request from
unnecessarily exceeding the configured
target record count, assuming the API
respects the requested limit.

---

## 12. Dynamic Query Parameters

The request parameters are constructed
inside the pagination loop.

```python
params = {
    "$limit": page_limit,
    "$offset": offset,
    "$select": "unique_key,borough,status,created_date,incident_zip,closed_date",
    "$order": "unique_key DESC"
}
```

The dictionary combines:

- Pagination
- Server-side field selection
- Deterministic ordering

The requests library converts these
parameters into an appropriately
encoded URL query.

The pipeline logs each request:

```python
logging.info(
    f"Fetching page {page_number} | "
    f"Limit: {page_limit} | Offset: {offset}"
)
```

This makes the ingestion process
observable during execution.

---

## 13. append() vs extend()

Python lists provide different methods
for adding elements.

### append()

The append() method adds one object
to the end of a list.

```python
a = [1, 2]

b = [3, 4]

a.append(b)
```

Result:

```python
[1, 2, [3, 4]]
```

The second list becomes a single
nested list element.

### extend()

The extend() method adds the elements
of an iterable individually.

```python
a = [1, 2]

b = [3, 4]

a.extend(b)
```

Result:

```python
[1, 2, 3, 4]
```

### Comparison

| Method | Behavior |
|--------|----------|
| append() | Adds one object |
| extend() | Adds elements from an iterable |

The ingestion pipeline uses:

```python
all_records.extend(data)
```

Each API response contains a list
of records.

The extend() method combines those
records into one flat list.

---

## 14. Updating the Offset

After a successful page request,
the offset is increased.

```python
offset += len(data)

page_number += 1
```

The following expressions are equivalent
for these integer variables:

```python
offset += len(data)
```

```python
offset = offset + len(data)
```

The offset is increased using the
actual number of received records.

This is more explicit than assuming
that every request always returns
the configured page size.

---

## 15. Pagination Termination Conditions

A pagination loop must have clear
termination conditions.

The current pipeline uses three
main stopping conditions.

### Condition 1: Target Reached

```python
while len(all_records) < api_max_records:
```

The loop ends when the target
record count is reached.

### Condition 2: Empty Response

```python
if not data:

    logging.info("No more records available.")

    break
```

An empty list is falsy in Python.

The break keyword terminates
the current loop.

### Condition 3: Partial Final Page

```python
if len(data) < page_limit:

    logging.info("Last page reached.")

    break
```

The current implementation assumes
that a partial page indicates the
end of the available results.

This assumption depends on the
behavior of the target API.

### Pagination Flow

```text
Initialize Pagination
         |
         v
Check Target Record Count
         |
         v
Calculate Remaining Records
         |
         v
Calculate Page Limit
         |
         v
Send API Request
         |
         v
Validate Response
         |
         |--- Empty Response ---> Stop
         |
         v
Accumulate Records
         |
         |--- Partial Page -----> Stop
         |
         v
Increase Offset
         |
         v
Repeat Until Target Reached
```

---

## 16. Response Structure Validation

Successfully parsed JSON does not
necessarily contain the expected
data structure.

The ingestion pipeline checks:

```python
if not isinstance(data, list):

    raise ValueError("Expected a list of records.")
```

The isinstance() function is a
Python built-in function.

It checks whether an object is
an instance of a specified type
or class.

The current ingestion code checks
the top-level list structure.

A separate verification script
checks individual record types
and required fields.

Full record-level schema validation
before publishing the output remains
a potential improvement.

---

## 17. Observed Pagination Results

The completed pipeline was tested
against the real NYC 311 API.

Configuration:

```text
Page size: 1000
Target records: 2500
```

Observed request sequence:

| Page | Requested | Offset | Received | Accumulated |
|------|-----------|--------|----------|-------------|
| 1 | 1000 | 0 | 1000 | 1000 |
| 2 | 1000 | 1000 | 1000 | 2000 |
| 3 | 500 | 2000 | 500 | 2500 |

Observed summary:

```text
Target records: 2500
Total records: 2500
Unique records: 2500
Duplicate IDs: 0
```

The pipeline successfully collected
the target number of records through
three paginated requests.

---

## 18. Retry Mechanisms

A retry mechanism repeats a failed
operation under controlled conditions.

External services may experience
temporary failures.

Examples include:

- Temporary network interruptions
- Connection failures
- Read timeouts
- Temporary server overload
- Service unavailability
- API rate-limit responses

A reliable ingestion system should
distinguish temporary failures
from permanent or configuration-related
failures.

Retrying every failure is not
an appropriate strategy.

---

## 19. Retryable vs Non-Retryable Errors

The project uses the following
HTTP status codes as retryable
conditions for GET requests.

```python
retryable_status_codes = {
    429, 500, 502, 503, 504
}
```

### HTTP Retry Policy

| Status Code | Meaning | Project Policy |
|-------------|---------|----------------|
| 400 | Bad Request | Do not retry |
| 401 | Unauthorized | Do not retry |
| 403 | Forbidden | Do not retry |
| 404 | Not Found | Do not retry |
| 429 | Too Many Requests | Bounded retry |
| 500 | Internal Server Error | Bounded retry |
| 502 | Bad Gateway | Bounded retry |
| 503 | Service Unavailable | Bounded retry |
| 504 | Gateway Timeout | Bounded retry |

The policy is designed for the
project's read-only GET requests.

Other APIs may require different
retry rules.

Non-idempotent operations, such as
some POST requests, require extra
care because retries may repeat
server-side operations.

---

## 20. Maximum Attempts

An ingestion pipeline should not
retry failed requests indefinitely.

The project defines:

```dotenv
API_MAX_ATTEMPTS=3
```

Python configuration:

```python
api_max_attempts = int(
    os.getenv("API_MAX_ATTEMPTS", "3")
)
```

The retry loop uses:

```python
for attempt in range(1, api_max_attempts + 1):
```

The range() built-in function
excludes its stop value.

Example:

```python
range(1, 4)
```

Produces:

```text
1, 2, 3
```

Three attempts mean:

- One initial request
- Up to two additional retries

The initial request counts toward
the configured maximum.

---

## 21. Exponential Backoff

Exponential backoff increases the
waiting time between retry attempts.

Repeatedly sending requests without
waiting may create additional load
on an already struggling service.

The project calculates the delay:

```python
delay = api_backoff_seconds * (
    2 ** (attempt - 1)
)
```

The ** operator performs exponentiation.

With an initial delay of two seconds:

| Failed Attempt | Calculated Delay |
|----------------|------------------|
| 1 | 2 seconds |
| 2 | 4 seconds |
| 3 | 8 seconds |
| 4 | 16 seconds |
| 5 | 32 seconds |

The table illustrates exponential growth.

Because the current project allows only
three attempts, it normally waits for
two seconds after the first failure
and four seconds after the second.

There is no additional retry wait after
the final failed attempt.

### Formula

```text
Delay = Base Delay × 2^(Attempt - 1)
```

Exponential backoff helps reduce
the frequency of repeated failed
requests.

---

## 22. Jitter

Jitter introduces a random variation
into retry waiting periods.

Without jitter, many clients using
the same retry strategy may send
their requests at approximately
the same time.

Illustrative example:

```python
import random

delay = base_delay * (2 ** (attempt - 1))

delay += random.uniform(0, 1)
```

This introduces a small randomized
waiting component.

Jitter is useful in distributed
systems where multiple workers may
experience the same temporary failure.

The current NYC 311 pipeline does
not implement jitter.

It remains a future improvement.

---

## 23. The time Module

The time module is part of the
Python standard library.

```python
import time
```

No additional package installation
is required.

The project uses:

```python
time.sleep(delay)
```

The sleep() function suspends the
current execution thread for the
specified duration.

Example:

```python
time.sleep(2)
```

This waits for approximately
two seconds before continuing.

### Component Breakdown

| Expression | Type |
|------------|------|
| time | Standard library module |
| sleep() | Module function |
| delay | Developer-defined variable |

The function is used for both
retry backoff and request spacing.

---

## 24. Rate Limiting

Rate limiting controls the frequency
of requests sent to an external
service.

API providers may impose limits
based on:

- IP address
- Application identity
- User account
- Access token
- Subscription plan
- Time interval

An exceeded rate limit may
produce the following response:

```http
HTTP/1.1 429 Too Many Requests
Retry-After: 10
```

The client should avoid sending
immediate repeated requests.

The applicable rate limits depend
on the API provider's policies.

---

## 25. The Retry-After Header

The Retry-After response header
provides information about how
long a client should wait before
making a subsequent request.

Examples:

```http
Retry-After: 10
```

```http
Retry-After: Fri, 04 Dec 2026 10:00:00 GMT
```

The header may contain a number
of seconds or an HTTP date.

The current pipeline retrieves
the header using:

```python
retry_after = error.response.headers.get(
    "Retry-After"
)
```

If the header is absent, get()
returns None.

### Numeric Retry-After Handling

```python
if retry_after is not None:

    if not retry_after.isdecimal():

        raise ValueError(
            "Unsupported Retry-After format."
        )

    delay = max(delay, int(retry_after))
```

The isdecimal() method checks
whether a string contains only
decimal characters.

The int() built-in converts the
string into an integer.

The max() built-in selects the
largest value.

Example:

```python
max(2, 10)
```

Result:

```text
10
```

The pipeline waits for at least
the larger of its calculated
backoff delay and the supported
numeric Retry-After value.

### Current Limitations

The current implementation supports
numeric Retry-After values only.

HTTP-date parsing has not yet been
implemented.

The pipeline also stops if the
required retry delay exceeds
60 seconds:

```python
if delay > 60:

    raise RuntimeError(
        "Retry delay exceeds the allowed limit."
    )
```

This is a project-specific safety
decision, not a universal HTTP rule.

---

## 26. Proactive Request Spacing

The pipeline adds a delay between
successful page requests.

Configuration:

```dotenv
API_PAGE_DELAY=1
```

Implementation:

```python
if len(all_records) < api_max_records:

    time.sleep(api_page_delay)
```

This reduces the frequency of
consecutive page requests.

No additional page delay is applied
when the configured target has
already been reached.

### Request Spacing vs Retry

| Mechanism | Purpose |
|-----------|---------|
| Request Spacing | Reduce request frequency during normal execution |
| Retry | Repeat a failed operation |
| Backoff | Wait between failed attempts |
| Rate Limit Handling | Respond appropriately to provider limits |

A fixed one-second delay does not
guarantee compliance with every
possible API rate-limit policy.

The current project implements
basic request pacing rather than
a complete rate-limiting algorithm.

---

## 27. Requests Exception Handling

The requests library provides
specialized exception classes.

| Exception | Meaning |
|-----------|---------|
| HTTPError | HTTP status validation failed |
| Timeout | Network timeout |
| ConnectionError | Connection-related failure |
| SSLError | TLS or SSL-related failure |
| JSONDecodeError | Invalid JSON content |
| MissingSchema | Missing URL scheme |
| RequestException | General requests exception base class |

The pipeline uses specialized
exception handlers to determine
the appropriate response.

### Exception Object Access

```python
except requests.exceptions.HTTPError as error:
```

The as keyword binds the exception
object to the variable error.

The HTTP status code can then
be retrieved:

```python
status_code = error.response.status_code
```

The project checks whether the
status code belongs to the retryable
status code set.

```python
if status_code not in retryable_status_codes:

    logging.error(
        f"Non-retryable HTTP error: {status_code}"
    )

    raise
```

The bare raise statement re-raises
the currently handled exception.

---

## 28. TLS Verification Failures

The retry implementation handles
SSLError separately.

```python
except requests.exceptions.SSLError:

    logging.error("SSL verification failed.")

    raise
```

SSLError may indicate certificate
verification problems or other
TLS-related failures.

The pipeline does not automatically
retry this class of error.

The exception handler appears before
the broader ConnectionError handler.

This is important because more
specific exception classes should
normally be handled before their
parent classes.

TLS certificate verification should
not be disabled merely to make
a failed request succeed.

---

## 29. Handling Multiple Exceptions

A single except block may handle
multiple exception classes.

```python
except (
    requests.exceptions.Timeout,
    requests.exceptions.ConnectionError
):

    logging.warning("Timeout or connection error.")
```

The exception classes are grouped
inside a tuple.

Both failures use the project's
bounded retry policy.

If the maximum number of attempts
has been reached:

```python
if attempt == api_max_attempts:

    logging.error("Maximum attempts reached.")

    raise
```

The program reports failure rather
than continuing with incomplete
request results.

---

## 30. The fetch_page() Function

The HTTP request and retry logic
are separated into a function.

```python
def fetch_page(url, params, headers, timeout):
```

The def keyword defines a function.

Fetch means to retrieve information.

The function receives:

- API URL
- Query parameters
- Request headers
- Timeout configuration

It returns parsed JSON content
when the request succeeds.

### Project Retry Implementation

```python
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

                logging.error(
                    f"Non-retryable HTTP error: {status_code}"
                )

                raise

            logging.warning(
                f"Retryable HTTP error: {status_code}"
            )

            retry_after = error.response.headers.get(
                "Retry-After"
            )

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

        delay = api_backoff_seconds * (
            2 ** (attempt - 1)
        )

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
```

The function uses configuration values
defined at the module level.

Passing retry configuration explicitly
to the function would reduce its
dependency on global state.

That improvement will be explored
during modular Python architecture.

---

## 31. Understanding return

A successful request executes:

```python
return response.json()
```

The return keyword performs two
important actions:

1. Returns the parsed data to the caller.
2. Terminates the current function execution.

Therefore, a successful request does
not continue through the remaining
retry attempts.

The pagination loop calls the function:

```python
data = fetch_page(
    api_url,
    params,
    headers,
    api_timeout
)
```

The returned records are assigned
to the data variable.

Separating the fetch operation
into a function reduces repeated
request-handling code.

---

## 32. Retry and Pagination Integration

Retry is performed at the individual
page-request level.

Consider a temporary failure while
retrieving the second page.

```text
Page 1
   |
   | Success: 1000 records
   v
Page 2
   |
   | Temporary Failure
   v
Wait
   |
   v
Retry Page 2
   |
   | Success: 1000 records
   v
Page 3
   |
   | Success: 500 records
   v
Total: 2500 records
```

The retry mechanism does not
restart the entire pagination loop
after each temporary failure.

Previously collected records remain
in memory while the current page
is retried.

Records are accumulated only after
fetch_page() successfully returns.

If all retry attempts fail, the
pipeline terminates.

Because the current project does
not implement persistent checkpoints,
a completely failed process must
start a new ingestion run.

---

## 33. Duplicate Detection

A duplicate is a repeated record
or repeated identifier.

The pipeline uses unique_key as
its record identifier.

Extract the record identifiers:

```python
record_ids = [
    record["unique_key"]
    for record in all_records
]
```

This is a list comprehension.

Convert the identifiers into a set:

```python
unique_ids = set(record_ids)
```

A set stores distinct hashable
elements.

Calculate repeated identifiers:

```python
duplicate_count = (
    len(record_ids) - len(unique_ids)
)
```

Example:

```python
record_ids = [101, 102, 103, 101]

unique_ids = set(record_ids)

duplicate_count = (
    len(record_ids) - len(unique_ids)
)

print(duplicate_count)
```

Result:

```text
1
```

The calculation counts occurrences
beyond the first occurrence of each ID.

### Project Policy

```python
if duplicate_count > 0:

    raise ValueError(
        "Duplicate record IDs detected."
    )
```

The current pipeline rejects output
containing repeated identifiers.

It does not silently remove duplicates.

Duplicate detection helps protect
the output from repeated records,
but it cannot establish that every
expected source record was collected.

---

## 34. Data Storage

Data retrieved from an API initially
exists in application memory.

If the application terminates
without saving its results, the
in-memory data is lost.

Data storage makes the retrieved
information available for future
processing.

Common storage formats include:

| Format | Description |
|--------|-------------|
| CSV | Delimited tabular data |
| JSON | Structured JSON document |
| JSONL | One JSON value per line |
| Parquet | Column-oriented binary data format |

The NYC 311 ingestion pipeline
stores records in JSONL format.

---

## 35. JSON Lines

JSONL stands for JSON Lines.

Each line contains an independent
JSON value.

The project stores one JSON object
per line.

### JSON Example

```json
[
    {"id": 101},
    {"id": 102},
    {"id": 103}
]
```

### JSONL Example

```jsonl
{"id": 101}
{"id": 102}
{"id": 103}
```

JSONL is convenient for:

- Line-by-line processing
- Record-oriented storage
- Incremental file writing
- Streaming data processing
- Large dataset handling

The current pipeline still collects
all API records in memory before
writing its JSONL file.

Using JSONL makes streaming possible,
but does not automatically make the
entire pipeline a streaming system.

---

## 36. JSON Serialization and Deserialization

Serialization converts an in-memory
object into a format suitable for
storage or transmission.

Deserialization converts stored or
transmitted information back into
an in-memory representation.

The Python standard library provides
the json module.

```python
import json
```

### Common JSON Functions

| Function | Purpose |
|----------|---------|
| json.dumps() | Python object to JSON string |
| json.loads() | JSON string to Python object |
| json.dump() | Serialize Python object to file-like object |
| json.load() | Deserialize JSON from file-like object |

### Serialization Example

```python
record = {
    "unique_key": "101",
    "closed_date": None
}

serialized = json.dumps(record)

print(serialized)
```

Output:

```json
{"unique_key": "101", "closed_date": null}
```

Python None becomes JSON null.

The original Python object and
its serialized JSON representation
are different data types.

---

## 37. Writing JSONL Records

The basic JSONL writing operation
is implemented as follows:

```python
with output_path.open(
    "w",
    encoding="utf-8"
) as file:

    for record in all_records:

        file.write(
            json.dumps(
                record,
                ensure_ascii=False
            ) + "\n"
        )
```

### Component Responsibilities

| Expression | Purpose |
|------------|---------|
| with | Manages the file context |
| open() | Opens the target file |
| "w" | Write mode |
| encoding="utf-8" | Character encoding |
| json.dumps() | Serializes each record |
| ensure_ascii=False | Preserves readable non-ASCII characters |
| "\n" | Adds a newline |
| file.write() | Writes the serialized content |

The with statement ensures that
the file is closed when execution
leaves the context, including
when an exception occurs.

Write mode replaces the existing
contents of the opened file.

For reliability, the final
pipeline writes to a temporary
file instead of directly opening
the final output file.

---

## 38. File Paths with pathlib

The pathlib module provides an
object-oriented interface for
filesystem paths.

```python
from pathlib import Path
```

The project determines its base
directory using:

```python
base_dir = Path(__file__).resolve().parent
```

This identifies the directory
containing the Python script.

Prepare the output directory:

```python
output_dir = base_dir / "data" / "raw"

output_dir.mkdir(
    parents=True,
    exist_ok=True
)
```

Prepare the output file:

```python
output_path = (
    output_dir / "nyc_311_api.jsonl"
)
```

### Path Operations

| Expression | Type | Purpose |
|------------|------|---------|
| Path() | Class constructor | Creates a path object |
| __file__ | Module attribute | Script or module file location |
| resolve() | Method | Resolves an absolute path |
| parent | Property | Parent directory |
| / | Overloaded operator | Combines path components |
| mkdir() | Method | Creates directories |
| parents=True | Keyword argument | Creates missing parent directories |
| exist_ok=True | Keyword argument | Allows an existing directory |

Using a script-relative path avoids
depending on the terminal's current
working directory for output storage.

---

## 39. Atomic File Replacement

Writing directly to an existing
output file may destroy a previous
successful result before the new
write operation completes.

Consider the following failure:

```text
Existing Valid File
        |
        v
Open in Write Mode
        |
        v
Write Partial Data
        |
        v
Application Failure
        |
        v
Incomplete Output File
```

A safer approach is to write the
new contents to a temporary file
and replace the final output only
after successful writing.

```text
Existing Valid File
        |
        v
Write Temporary File
        |
        |--- Failure ---> Preserve Existing File
        |
        v
Close Temporary File
        |
        v
Replace Final Output
```

This approach separates file
construction from publication.

When replacement is atomic on the
underlying filesystem, readers can
observe the previous file or the
new file rather than a partially
replaced file.

Atomic replacement does not by
itself guarantee full durability
after a power failure.

---

## 40. Temporary File Paths

The temporary file is created
in the same directory as the
final output.

```python
temp_path = output_path.with_suffix(
    ".jsonl.tmp"
)
```

The with_suffix() method returns
a new path with a modified
filename suffix.

### Final File

```text
nyc_311_api.jsonl
```

### Temporary File

```text
nyc_311_api.jsonl.tmp
```

Keeping the temporary file in the
same directory avoids cross-filesystem
replacement issues in the normal
project setup.

---

## 41. Reliable File Writing Implementation

The final ingestion program uses
the following storage pattern:

```python
logging.info("Saving records to JSONL file.")

try:

    with temp_path.open(
        "w",
        encoding="utf-8"
    ) as file:

        for record in all_records:

            file.write(
                json.dumps(
                    record,
                    ensure_ascii=False
                ) + "\n"
            )

    temp_path.replace(output_path)

except OSError:

    logging.error("Failed to save records.")

    raise

finally:

    temp_path.unlink(missing_ok=True)
```

### replace()

```python
temp_path.replace(output_path)
```

The replace() method replaces the
destination with the temporary file.

The final output is replaced only
after the writing context exits
successfully.

### unlink()

```python
temp_path.unlink(missing_ok=True)
```

The unlink() method removes a file.

The missing_ok=True argument
prevents FileNotFoundError when
the temporary file is already absent.

### finally

The finally block executes when
control leaves the try statement
during normal execution or exception
handling.

It is used to clean up temporary
files.

Forced process termination or
system failure may prevent the
finally block from executing.

---

## 42. Output File Metadata

The pipeline retrieves the final
file size using:

```python
file_size = output_path.stat().st_size
```

### Component Breakdown

| Expression | Type | Purpose |
|------------|------|---------|
| stat() | Path method | Retrieves filesystem metadata |
| st_size | Attribute | File size in bytes |
| file_size | Variable | Stores the measured size |

The output information is logged:

```python
logging.info(f"Saved records: {len(all_records)}")

logging.info(f"Output file: {output_path}")

logging.info(f"File size: {file_size} bytes")
```

This improves execution observability
and provides information for
verification and troubleshooting.

---

## 43. Idempotency and Repeated Execution

Idempotency describes an operation
whose intended effect remains the
same when repeated.

A common pipeline problem occurs
when repeated execution unintentionally
appends duplicate data.

### Append-Based Behavior

```text
Run 1: 2500 records
Run 2: 5000 records
Run 3: 7500 records
```

### Replacement-Based Behavior

```text
Run 1: Up to 2500 records
Run 2: Up to 2500 records
Run 3: Up to 2500 records
```

The current pipeline replaces its
previous output after a successful
execution.

It does not continuously append
new records to the same file.

This provides an overwrite-based
snapshot behavior.

Because the external API is a
changing data source, the actual
records and file checksum may
differ between successful runs.

Therefore, identical output content
across repeated executions is not
guaranteed.

---

## 44. Logging and Observability

Observability is the ability to
understand the behavior of a system
using information it produces.

The project uses Python logging
to record execution progress.

```python
import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s"
)
```

### Logging Levels

| Level | Purpose |
|-------|---------|
| DEBUG | Detailed diagnostic information |
| INFO | Normal execution events |
| WARNING | Potential problems or recoverable failures |
| ERROR | Failed operations |
| CRITICAL | Severe application failures |

The ingestion pipeline records:

- Project start
- Page size
- Target record count
- Requested page number
- Current offset
- Received record count
- Accumulated record count
- Retry attempts
- Retry waiting periods
- Duplicate identifiers
- Storage results
- Final execution status

The current implementation logs
primarily to the terminal.

Persistent logs, metrics, dashboards,
and distributed tracing remain
potential future improvements.

---

## 45. Final Environment Configuration

The project uses the following
configuration template.

```dotenv
PROJECT_NAME="NYC 311 API Ingestion"
API_URL=https://data.cityofnewyork.us/resource/erm2-nwe9.json
API_LIMIT=1000
API_TIMEOUT=30
API_MAX_RECORDS=2500
API_MAX_ATTEMPTS=3
API_BACKOFF_SECONDS=2
API_PAGE_DELAY=1
```

### Configuration Summary

| Variable | Value | Purpose |
|----------|-------|---------|
| API_LIMIT | 1000 | Records requested per page |
| API_TIMEOUT | 30 | Connection and read timeout |
| API_MAX_RECORDS | 2500 | Maximum target records |
| API_MAX_ATTEMPTS | 3 | Total attempts per page |
| API_BACKOFF_SECONDS | 2 | Initial retry delay |
| API_PAGE_DELAY | 1 | Delay between successful pages |

The .env file contains the local
runtime configuration.

The .env.example file documents
the expected configuration.

Both files support the separation
of application logic and runtime
settings.

---

## 46. Real Pipeline Execution Results

The completed pipeline was executed
against the real NYC 311 API on
December 4, 2026.

### Observed Pagination Logs

```text
INFO | Starting project: NYC 311 API Ingestion
INFO | Page size: 1000
INFO | Target records: 2500

INFO | Fetching page 1 | Limit: 1000 | Offset: 0
INFO | Records received: 1000
INFO | Total records: 1000

INFO | Fetching page 2 | Limit: 1000 | Offset: 1000
INFO | Records received: 1000
INFO | Total records: 2000

INFO | Fetching page 3 | Limit: 500 | Offset: 2000
INFO | Records received: 500
INFO | Total records: 2500
```

### Observed Ingestion Summary

```text
INFO | --- INGESTION SUMMARY ---
INFO | Target records: 2500
INFO | Total records: 2500
INFO | Unique records: 2500
INFO | Duplicate IDs: 0
```

### Observed Storage Summary

```text
INFO | --- STORAGE SUMMARY ---
INFO | Saved records: 2500
INFO | File size: 400842 bytes
INFO | API ingestion completed successfully.
```

Timestamps and the absolute local output
path have been omitted from these excerpts.

### Results Table

| Metric | Observed Result |
|--------|-----------------|
| Target records | 2500 |
| Received records | 2500 |
| Unique identifiers | 2500 |
| Duplicate identifiers | 0 |
| Successful pages | 3 |
| Saved records | 2500 |
| Output file size | 400842 bytes |
| Output format | JSONL |
| Elapsed time between first and final log entries | 9.124 seconds |

The elapsed time was calculated
from the observed log timestamps.

It is not a formal performance
benchmark.

Network conditions and source data
may vary between executions.

---

## 47. Inspecting the Generated Output

The generated file is located at:

```text
data/raw/nyc_311_api.jsonl
```

Inspect the output directory:

```bash
ls -lh data/raw/
```

Observed file size displayed by Linux:

```text
392K nyc_311_api.jsonl
```

Count the file's lines:

```bash
wc -l data/raw/nyc_311_api.jsonl
```

Observed result:

```text
2500 data/raw/nyc_311_api.jsonl
```

Inspect the first record:

```bash
head -n 1 data/raw/nyc_311_api.jsonl
```

Observed record:

```json
{"unique_key": "71342315", "borough": "BRONX", "status": "In Progress", "created_date": "2026-12-02T20:48:36.000", "incident_zip": "10468"}
```

The closed_date field is absent
from this particular record.

Although the API request selected
six fields, individual response
objects may omit unavailable fields.

The current raw ingestion stage
preserves the selected source
representation.

Schema normalization will be
performed in future transformation
work.

---

## 48. Data Integrity Verification

Data integrity refers to maintaining
the expected consistency and validity
of data.

Counting file lines is useful,
but it is not sufficient to prove
that each line contains valid JSON.

The project includes a separate
verification script:

```text
verify_output.py
```

The script validates:

- JSON parsing for every line
- Dictionary record structure
- Required unique_key values
- Required created_date values
- Expected record count
- Absence of repeated identifiers

### Complete Verification Script

```python
import json

from pathlib import Path


base_dir = Path(__file__).resolve().parent

file_path = (
    base_dir
    / "data"
    / "raw"
    / "nyc_311_api.jsonl"
)

record_count = 0

unique_ids = set()

with file_path.open(
    "r",
    encoding="utf-8"
) as file:

    for line in file:

        record = json.loads(line)

        if not isinstance(record, dict):

            raise ValueError(
                "Expected a dictionary."
            )

        if not record.get("unique_key"):

            raise ValueError(
                "Missing unique key."
            )

        if not record.get("created_date"):

            raise ValueError(
                "Missing created date."
            )

        unique_ids.add(record["unique_key"])

        record_count += 1


duplicate_count = (
    record_count - len(unique_ids)
)

print(f"Total records: {record_count}")

print(f"Unique IDs: {len(unique_ids)}")

print(f"Duplicate IDs: {duplicate_count}")

if record_count != 2500:

    raise ValueError(
        "Unexpected record count."
    )

if duplicate_count > 0:

    raise ValueError(
        "Duplicate records detected."
    )

print("Data integrity test passed.")
```

The verifier reads one line at a
time instead of loading the entire
JSONL file into a list.

However, it retains the unique
identifiers in a set for duplicate
detection.

The expected record count of 2500
is hardcoded for the current project
test configuration.

It should become configurable in
a more general-purpose verifier.

---

## 49. The set.add() Method

The verification script uses:

```python
unique_ids.add(record["unique_key"])
```

The add() method inserts an element
into a set.

Example:

```python
ids = set()

ids.add("101")

ids.add("102")

ids.add("101")
```

The set contains only two
distinct identifiers.

### Collection Methods

| Collection | Method | Purpose |
|------------|--------|---------|
| list | append() | Add one element |
| list | extend() | Add elements from an iterable |
| set | add() | Add one distinct element |

Sets are useful for membership
checks and duplicate detection.

---

## 50. Observed Data Integrity Test

The verification script was executed:

```bash
python3 verify_output.py
```

Actual output:

```text
Total records: 2500
Unique IDs: 2500
Duplicate IDs: 0
Data integrity test passed.
```

This verified that:

- All 2,500 lines were successfully parsed.
- Every parsed record was a dictionary.
- Required unique_key values were present.
- Required created_date values were present.
- No duplicate identifiers were detected.
- The expected record count was satisfied.

This test does not establish
complete business-level data quality.

For example, timestamp validity,
field types, category correctness,
and source completeness are not
fully verified by this script.

---

## 51. Data Reconciliation

Data reconciliation compares
expected and observed results
across processing stages.

The project compared the number
of received records, saved records,
file lines, and verified records.

| Stage | Record Count |
|-------|--------------|
| Target | 2500 |
| API ingestion | 2500 |
| Storage | 2500 |
| JSONL line count | 2500 |
| Verified records | 2500 |
| Unique identifiers | 2500 |

All observed counts matched.

This provides evidence that no
records were lost between the
observed in-memory ingestion
result and the saved output file.

It does not prove that the API
returned every expected source
record or a perfectly consistent
snapshot of the underlying dataset.

---

## 52. Checksum and SHA-256

A checksum or hash digest can be
used to compare file contents.

SHA stands for Secure Hash Algorithm.

SHA-256 produces a 256-bit digest,
commonly displayed as 64 hexadecimal
characters.

Calculate a file's SHA-256 digest:

```bash
sha256sum data/raw/nyc_311_api.jsonl
```

A content modification will
normally produce a different
digest.

Hash comparison is useful for:

- File integrity verification
- Detecting unexpected modifications
- Failure safety testing
- Comparing generated artifacts

The project uses SHA-256 to verify
that a failed ingestion attempt
does not modify an existing file.

---

## 53. Failure Safety Test

The purpose of this test is to
verify that an unsuccessful API
request does not damage previously
saved data.

### Step 1: Calculate the Original Hash

```bash
sha256sum data/raw/nyc_311_api.jsonl
```

Observed digest:

```text
6112ed82720756cbc8a623c1a3318fe3b3a498c432a5ddbaf4670d7da4581a7a
```

### Step 2: Introduce an Invalid API URL

```bash
API_URL=invalid-url python3 ingestion.py
```

The temporary environment override
does not modify the local .env file.

Observed error:

```text
ERROR | Non-retryable request error.
```

Observed exception:

```text
requests.exceptions.MissingSchema
```

The invalid URL did not contain
a supported scheme such as HTTPS.

The request preparation failed
before contacting the API server.

### Step 3: Inspect the Exit Code

```bash
echo $?
```

Observed result:

```text
1
```

A nonzero exit code indicates
unsuccessful process execution.

### Step 4: Recalculate the Hash

```bash
sha256sum data/raw/nyc_311_api.jsonl
```

Observed digest:

```text
6112ed82720756cbc8a623c1a3318fe3b3a498c432a5ddbaf4670d7da4581a7a
```

### Result

```text
Original SHA-256 = Final SHA-256
```

The file remained unchanged
during the failed execution.

This verifies preservation of the
previous output during an API-stage
configuration failure.

It does not directly test an error
occurring while writing the temporary
file or replacing the destination.

---

## 54. Exit Codes

An exit code communicates the
result of a process to the
operating system.

| Exit Code | Common Meaning |
|-----------|----------------|
| 0 | Successful execution |
| Nonzero | Unsuccessful execution or exceptional condition |

Bash provides the exit code of
the previous command through:

```bash
echo $?
```

The value should be inspected
immediately after the relevant
command.

Running another command may
replace the value of $?.

Reliable failure reporting is
important for future integration
with workflow orchestration tools.

An orchestrator can use process
exit information to distinguish
successful and failed tasks.

---

## 55. Retry Failure Test

A connection failure test was
designed using a local address
where no service was expected
to be listening.

```bash
API_URL=http://127.0.0.1:1 python3 ingestion.py
```

127.0.0.1 is a loopback address
associated with the local machine.

Using a local connection failure
avoids unnecessarily generating
failed requests against the
external NYC 311 API.

### Expected Behavior

```text
WARNING | Timeout or connection error.
WARNING | Attempt 1 failed. Retrying in 2 seconds.

WARNING | Timeout or connection error.
WARNING | Attempt 2 failed. Retrying in 4 seconds.

WARNING | Timeout or connection error.
ERROR | Maximum attempts reached.
```

Expected exit code:

```text
1
```

The developer confirmed that
the observed result matched
the expected retry behavior.

The complete terminal log for
this specific test was not
retained in the learning record.

The test demonstrates bounded
retries for a connection failure.

It does not verify actual HTTP
429, 500, or 503 responses.

---

## 56. Temporary File Cleanup Test

After successful execution, the
output directory should not contain
an unnecessary temporary file.

Inspect the directory:

```bash
ls -la data/raw/
```

Search for temporary files:

```bash
find data/raw/ -name "*.tmp"
```

The find command searches for
matching files and directories.

The -name option matches names
against the supplied pattern.

The wildcard * represents an
arbitrary sequence of characters.

Observed result:

```text
No matching files were displayed.
```

The final JSONL file was present,
and no .tmp file remained.

This verifies the observed
filesystem state after the
completed tests.

Cleanup during a simulated
file-writing failure has not
yet been directly tested.

---

## 57. Git Ignore Verification

The project's .gitignore file
contains:

```gitignore
.venv/
.env
__pycache__/
/data/raw/
*.tmp
```

The project excludes:

- Virtual environments
- Local configuration
- Generated Python cache files
- Downloaded raw data
- Temporary files

Verify the ignore rules:

```bash
git check-ignore -v \
    .env \
    .venv/ \
    data/raw/nyc_311_api.jsonl
```

The observed output confirmed
that the three paths were
correctly ignored.

Check for already tracked files
that match ignore rules:

```bash
git ls-files -ci --exclude-standard
```

Observed result:

```text
No output.
```

This verified that no currently
tracked files matched the standard
ignore rules at the time of the test.

Git ignore rules do not remove
previously committed sensitive
information from repository history.

---

## 58. Final Reliability Test Summary

| Test | Result | Evidence |
|------|--------|----------|
| Successful API ingestion | Passed | 2500 records received |
| Pagination | Passed | Three successful pages |
| Final partial page | Passed | Last request contained 500 records |
| Duplicate ID check | Passed | Zero duplicate IDs |
| JSONL storage | Passed | Output file created |
| Data reconciliation | Passed | All observed counts matched |
| JSON parsing verification | Passed | 2500 valid record objects |
| Required field presence | Passed | Verifier completed successfully |
| Invalid URL handling | Passed | MissingSchema exception |
| Non-retryable failure handling | Passed | No unnecessary retry |
| Bounded connection retries | Developer-confirmed | Expected retry behavior reported |
| Process failure reporting | Passed | Exit code 1 |
| Existing output preservation | Passed | Identical SHA-256 hashes |
| Temporary file absence | Passed | No matching .tmp files |
| Git ignore verification | Passed | Expected paths ignored |
| Tracked ignored file check | Passed | Empty output |
| Repeated successful execution | Not independently confirmed | Final rerun output not recorded |
| HTTP 429 retry test | Not tested directly | Implementation only |
| HTTP 503 retry test | Not tested directly | Implementation only |
| Simulated file-writing failure | Not tested directly | Implementation only |

The distinction between implemented
behavior and verified behavior
is important in engineering
documentation.

A successful test of one failure
condition does not automatically
validate every other failure path.

---

## 59. Final Pipeline Architecture

```text
.env / Process Environment
             |
             v
Configuration Loading
             |
             v
Configuration Validation
             |
             v
Initialize Pagination
             |
             v
Calculate Page Limit and Offset
             |
             v
Build HTTP Request
             |
             v
NYC 311 REST API
             |
             |--- Temporary Error
             |          |
             |          v
             |    Retry and Backoff
             |          |
             |          v
             |    Repeat Page Request
             |
             v
HTTP Status Validation
             |
             v
JSON Parsing
             |
             v
Response Structure Validation
             |
             v
Accumulate Records
             |
             |--- More Records Required
             |          |
             |          v
             |    Increase Offset
             |          |
             |          v
             |    Request Spacing
             |          |
             |          v
             |    Request Next Page
             |
             v
Duplicate Detection
             |
             v
Output Validation
             |
             v
Write Temporary JSONL File
             |
             v
Atomic File Replacement
             |
             v
Final JSONL Output
             |
             v
Independent Data Integrity Verification
```

The final verifier is executed
separately after the ingestion
program has completed.

---

## 60. Project Directory Structure

```text
nyc-311-api-ingestion/
├── .venv/
├── .env
├── .env.example
├── .gitignore
├── requirements.txt
├── config_test.py
├── api_test.py
├── field_selection_test.py
├── ingestion.py
├── verify_output.py
├── README.md
└── data/
    └── raw/
        └── nyc_311_api.jsonl
```

### File Responsibilities

| File | Purpose |
|------|---------|
| config_test.py | Configuration experiments |
| api_test.py | HTTP and JSON response exploration |
| field_selection_test.py | Server-side optimization experiment |
| ingestion.py | Main automated ingestion program |
| verify_output.py | Independent output verification |
| requirements.txt | Python package dependencies |
| .env.example | Configuration template |
| .gitignore | Version control exclusion rules |
| README.md | Project setup and documentation |

The virtual environment, local
configuration, and generated
raw data are excluded from Git.

---

## 61. Running the Completed Pipeline

Enter the project directory:

```bash
cd ~/data-engineering-journey/learn-python-data-eng/labs/nyc-311-api-ingestion
```

Activate the virtual environment:

```bash
source .venv/bin/activate
```

For a newly cloned repository,
create the environment first
if it does not already exist:

```bash
python3 -m venv .venv
```

Install dependencies if necessary:

```bash
python3 -m pip install -r requirements.txt
```

Create local configuration if
it does not already exist:

```bash
cp .env.example .env
```

Do not overwrite an existing
configuration containing important
settings or credentials.

Run the ingestion program:

```bash
python3 ingestion.py
```

Inspect the output:

```bash
ls -lh data/raw/
```

Count the records:

```bash
wc -l data/raw/nyc_311_api.jsonl
```

Run verification:

```bash
python3 verify_output.py
```

The verifier expects 2,500 records
under the current project configuration.

Deactivate the environment when finished:

```bash
deactivate
```

---

## 62. Current Implementation Limitations

The project is an educational
Data Engineering pipeline.

It is not a complete production-ready
distributed ingestion platform.

### Memory Management

All received records are accumulated
in memory before storage.

Large-scale ingestion would benefit
from page-by-page processing and
incremental temporary file writing.

### Pagination Consistency

Offset-based pagination against a
changing dataset may skip or repeat
records.

Duplicate detection does not prove
source completeness.

### Retry Behavior

The implementation supports bounded
retries and numeric Retry-After values.

The following are not implemented:

- HTTP-date Retry-After parsing
- Randomized jitter
- Persistent retry checkpoints
- Distributed rate limiting
- Advanced circuit breaker policies

### HTTP Connections

The project uses requests.get()
for individual requests.

It does not explicitly maintain
a reusable requests.Session object.

Persistent sessions may improve
connection reuse in future projects.

### Validation

Basic structure validation occurs
during ingestion.

Detailed field presence and count
verification occurs after output
publication.

Pre-publication record validation
could be strengthened.

### Storage

The pipeline replaces a single
output file rather than maintaining
historical snapshots.

It does not implement concurrent
writer protection.

The fixed temporary filename is
not designed for simultaneous runs.

Atomic replacement is not equivalent
to full transactional storage or
power-loss durability.

### Testing

The project uses manual integration
experiments and an independent
verification script.

Automated unit tests and controlled
failure injection have not yet
been implemented.

### Scheduling

The pipeline is programmatically
automated but manually triggered.

No automatic execution schedule
or workflow orchestrator has
been configured.

---

## 63. Future Improvements

Potential next steps include:

- Modular Python architecture
- Explicit configuration objects
- Type hints
- Reusable HTTP client functions
- Persistent HTTP sessions
- Unit testing with pytest
- Mocking external API responses
- Automated retry tests
- Controlled storage failure tests
- Streaming JSONL storage
- Improved schema validation
- Data freshness checks
- Incremental ingestion
- Historical snapshot management
- Checkpointing
- Database integration
- Parquet storage
- Workflow orchestration
- Containerized deployment

These improvements will be explored
in later stages of the Data
Engineering learning journey.

---

## 64. Technical Terminology

| Term | Definition |
|------|------------|
| Pagination | Retrieving data through multiple pages |
| Page Size | Maximum requested records per page |
| Offset | Number of records skipped |
| Batch | Group of records |
| Cursor | Continuation position or token |
| Deterministic Ordering | Explicit and consistent record ordering |
| Accumulation | Collecting results into a shared structure |
| Retry | Repetition of a failed operation |
| Attempt | An individual execution try |
| Transient Error | Temporary failure condition |
| Backoff | Waiting between retry attempts |
| Exponential Backoff | Increasing retry delay exponentially |
| Jitter | Random variation in retry delay |
| Rate Limit | Restriction on request frequency |
| Request Spacing | Delay between consecutive requests |
| Timeout | Configured network waiting limit |
| Retry-After | HTTP header describing a waiting period |
| Duplicate | Repeated record or identifier |
| Set | Collection of distinct hashable elements |
| Serialization | Conversion to a storage or transmission format |
| Deserialization | Reconstruction from serialized content |
| JSONL | JSON Lines |
| Atomic Replacement | Publishing a new file through a replacement operation |
| Temporary File | Intermediate file used during processing |
| Data Integrity | Consistency and validity of data |
| Data Reconciliation | Comparing counts or results across processing stages |
| Checksum | Value used to detect content changes |
| SHA-256 | Cryptographic hash algorithm producing a 256-bit digest |
| Exit Code | Process result reported to the operating system |
| Idempotency | Same intended effect from repeated operations |
| Observability | Ability to understand system behavior from its outputs |
| Checkpoint | Saved execution progress used for recovery |
| Failure Safety | Protection of existing valid results during failures |
| Orchestration | Coordination and execution of workflow tasks |
| Streaming | Processing data incrementally rather than all at once |

---

## 65. Reference Documentation

### Socrata Developer Documentation

https://dev.socrata.com/

### Socrata Pagination

https://dev.socrata.com/docs/paging.html

### Python Requests

https://requests.readthedocs.io/

### HTTP Semantics

https://www.rfc-editor.org/rfc/rfc9110

### Python JSON Module

https://docs.python.org/3/library/json.html

### Python pathlib Module

https://docs.python.org/3/library/pathlib.html

### Python time Module

https://docs.python.org/3/library/time.html

### Python Logging Module

https://docs.python.org/3/library/logging.html

### JSON Lines

https://jsonlines.org/

### NYC 311 Data Source

https://data.cityofnewyork.us/d/erm2-nwe9

---

## 66. Key Takeaways

- Pagination retrieves large datasets through
  multiple smaller API requests.

- Offset-based pagination requires careful
  ordering and termination conditions.

- The min() function prevents unnecessary
  requests beyond the remaining target.

- The extend() method combines returned
  page records into a flat list.

- Retry mechanisms should distinguish
  retryable and non-retryable failures.

- Maximum attempt limits prevent
  uncontrolled retry loops.

- Exponential backoff increases waiting
  periods between failed attempts.

- Retry-After headers should be handled
  according to their supported format.

- Request spacing helps reduce request
  frequency but does not guarantee
  compliance with every rate limit.

- Duplicate detection identifies repeated
  record identifiers.

- JSONL supports record-oriented storage
  and line-by-line processing.

- Temporary file writing and atomic
  replacement help protect existing output.

- SHA-256 comparison can verify that
  a failed execution did not modify a file.

- Data reconciliation compares results
  across ingestion and storage stages.

- Successful HTTP communication does not
  guarantee complete or valid source data.

- Logging improves pipeline observability
  and failure investigation.

- Nonzero exit codes communicate failure
  to the operating system.

- Manual verification provides useful
  evidence but does not replace a complete
  automated testing strategy.

- Engineering documentation should clearly
  distinguish verified results, implemented
  features, and remaining limitations.

---

## Learning Outcome

Designed and implemented a configuration-driven
API ingestion pipeline using a real public
NYC 311 dataset.

Applied offset-based pagination, dynamic
request sizing, bounded retry mechanisms,
exponential backoff, request spacing,
HTTP exception handling, and logging.

Successfully retrieved 2,500 real service
request records through three paginated
API requests.

Detected zero duplicate record identifiers
and stored the retrieved records in a
400,842-byte JSONL file.

Implemented temporary file writing and
atomic file replacement to improve
output reliability.

Developed an independent verification
script that successfully parsed and
validated all 2,500 saved records.

Verified that a failed API request did
not modify an existing output file by
comparing SHA-256 checksums before
and after the failure.

Confirmed that local configuration,
virtual environments, and downloaded
raw data were excluded from Git.

Combined Python programming, HTTP
communication, external configuration,
data validation, reliability patterns,
and filesystem operations into a
complete educational ingestion project.

Established the foundation for modular
Python applications, automated testing,
large-scale data processing, and
workflow orchestration.