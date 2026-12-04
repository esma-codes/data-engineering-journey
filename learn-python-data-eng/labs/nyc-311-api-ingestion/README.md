# NYC 311 API Ingestion Pipeline

A configuration-driven Python data ingestion pipeline that
retrieves real NYC 311 service request records through a
public REST API, implements pagination and bounded retry
mechanisms, and stores the retrieved data in JSON Lines
format using atomic file replacement.

This project is part of my Data Engineering learning
journey and extends my previous NYC 311 CSV-based
ETL pipeline by automating the data extraction stage.

---

## Project Overview

Data Engineering pipelines frequently depend on external
APIs as data sources.

Retrieving data from an API reliably requires more than
sending a successful HTTP request.

This project addresses several practical ingestion
challenges:

- External configuration management
- Dependency isolation
- HTTP communication
- Server-side field selection
- Response structure validation
- Offset-based pagination
- Temporary network failures
- Bounded retry mechanisms
- Exponential backoff
- Basic rate-limit handling
- Duplicate identifier detection
- Reliable file storage
- Data integrity verification
- Failure reporting
- Version control hygiene

The pipeline uses real public data rather than a
synthetic dataset.

---

## Project Objectives

The primary objectives of this project are to:

1. Automate data retrieval from a real public REST API.
2. Separate runtime configuration from application logic.
3. Reduce unnecessary data retrieval.
4. Implement configurable pagination.
5. Handle temporary and permanent request failures.
6. Detect duplicate record identifiers.
7. Store retrieved records in JSONL format.
8. Protect existing output files during failed ingestion.
9. Verify the integrity of the generated output.
10. Build a foundation for future modular and testable
    Data Engineering applications.

---

## Data Source

| Property | Value |
|----------|-------|
| Provider | NYC Open Data |
| Dataset | 311 Service Requests from 2020 to Present |
| Dataset ID | erm2-nwe9 |
| API Platform | Socrata |
| Access Method | HTTPS REST API |
| Response Format | JSON |
| Authentication | Public access used in this project |
| Output Format | JSONL |

### Dataset Page

https://data.cityofnewyork.us/d/erm2-nwe9

### API Endpoint

```text
https://data.cityofnewyork.us/resource/erm2-nwe9.json
```

The dataset contains real service request records
submitted to New York City.

The ingestion pipeline performs read-only GET requests
and does not modify the source system.

---

## Technology Stack

| Technology | Responsibility |
|------------|----------------|
| Python | Pipeline implementation |
| Requests | HTTP communication |
| python-dotenv | Environment configuration loading |
| JSON | API response parsing and serialization |
| JSONL | Record-oriented data storage |
| pathlib | Filesystem path management |
| logging | Execution logging |
| os | Environment variable access |
| time | Retry delays and request spacing |
| Linux / WSL | Development environment |
| Bash | Command-line operations and testing |
| Git | Version control |
| GitHub | Project documentation and source code hosting |
| VS Code | Development environment |

### Development Environment

The project was developed using:

- Python 3.14.4
- Ubuntu running through WSL
- An isolated Python virtual environment
- Pinned Python package dependencies

---

## Pipeline Architecture

```mermaid
flowchart TD
    A["Environment Configuration"] --> B["Configuration Validation"]
    B --> C["Initialize Pagination"]
    C --> D["Calculate Page Limit and Offset"]
    D --> E["HTTP GET Request"]
    E --> F{"Request Outcome"}

    F -->|"Retryable failure"| G{"Attempts Remaining?"}
    G -->|"Yes"| H["Exponential Backoff"]
    H --> E
    G -->|"No"| X["Failed Execution"]

    F -->|"Non-retryable failure"| X

    F -->|"Success"| I["JSON Parsing"]
    I --> J["Response Structure Validation"]
    J --> K["Accumulate Records"]

    K --> L{"More Records Required?"}
    L -->|"Yes"| M["Update Offset and Apply Delay"]
    M --> D

    L -->|"No"| N["Duplicate Detection"]
    N --> O{"Basic Output Checks Passed?"}
    O -->|"No"| X
    O -->|"Yes"| P["Write Temporary JSONL File"]

    P --> Q["Atomic File Replacement"]
    Q --> R["Final JSONL Output"]
    R --> S["Independent Output Verification"]
```

The architecture separates configuration, retrieval,
reliability mechanisms, storage, and verification
into identifiable processing stages.

The current implementation remains primarily within
a single ingestion script.

The verification program is executed independently
after successful ingestion.

---

## Project Structure

```text
nyc-311-api-ingestion/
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

The following paths are generated locally and
excluded from version control:

```text
.venv/
.env
__pycache__/
data/raw/
*.tmp
```

The data directory is created automatically
when the ingestion pipeline saves its output.

### File Responsibilities

| File | Responsibility |
|------|----------------|
| config_test.py | Environment variable and configuration experiments |
| api_test.py | HTTP response exploration and JSON field extraction |
| field_selection_test.py | Server-side field selection experiment |
| ingestion.py | Main automated ingestion pipeline |
| verify_output.py | Independent JSONL output verification |
| requirements.txt | Pinned Python dependencies |
| .env.example | Shareable configuration template |
| .gitignore | Version control exclusion rules |
| README.md | Project documentation |

---

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/esma-codes/data-engineering-journey.git
```

Enter the project directory:

```bash
cd data-engineering-journey/learn-python-data-eng/labs/nyc-311-api-ingestion
```

### 2. Create a Virtual Environment

```bash
python3 -m venv .venv
```

On Ubuntu, the appropriate Python venv system
package may need to be installed if virtual
environment creation fails.

For the Python 3.14 environment used during
this project:

```bash
sudo apt update
sudo apt install python3.14-venv
```

The required system package depends on the
installed Python version and Linux distribution.

### 3. Activate the Virtual Environment

```bash
source .venv/bin/activate
```

Verify the selected interpreter:

```bash
which python3
```

### 4. Install Dependencies

```bash
python3 -m pip install -r requirements.txt
```

Check dependency compatibility:

```bash
python3 -m pip check
```

Expected result:

```text
No broken requirements found.
```

### 5. Create Local Configuration

```bash
cp .env.example .env
```

Only create this file if a local configuration
does not already exist.

Do not overwrite an existing .env file that
contains important settings or credentials.

No private API token is required for the
public API requests demonstrated in this project.

---

## Configuration

The pipeline loads configuration through
environment variables and python-dotenv.

Default configuration template:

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

### Configuration Parameters

| Variable | Default Template Value | Description |
|----------|------------------------|-------------|
| PROJECT_NAME | NYC 311 API Ingestion | Project name used in logging |
| API_URL | NYC 311 API endpoint | Source API address |
| API_LIMIT | 1000 | Maximum records requested per page |
| API_TIMEOUT | 30 | Connection and read timeout in seconds |
| API_MAX_RECORDS | 2500 | Maximum target record count |
| API_MAX_ATTEMPTS | 3 | Maximum total attempts per page |
| API_BACKOFF_SECONDS | 2 | Initial retry delay in seconds |
| API_PAGE_DELAY | 1 | Delay between successful page requests |

Existing process environment variables take
precedence over values loaded from .env
under the default python-dotenv behavior.

This allows temporary configuration overrides
without modifying the source code or local
configuration file.

Example:

```bash
API_LIMIT=500 python3 ingestion.py
```

The pipeline validates required configuration
and basic numeric constraints before starting
API communication.

---

## Running the Pipeline

Activate the virtual environment:

```bash
source .venv/bin/activate
```

Execute the ingestion program:

```bash
python3 ingestion.py
```

The pipeline automatically:

1. Loads environment configuration.
2. Validates configuration values.
3. Prepares HTTP headers and query parameters.
4. Calculates the required page size.
5. Sends HTTP GET requests.
6. Handles supported temporary failures.
7. Parses JSON responses.
8. Accumulates the retrieved records.
9. Detects duplicate identifiers.
10. Writes records to a temporary JSONL file.
11. Replaces the final output after successful writing.
12. Reports execution results through logging.

The pipeline is programmatically automated but
currently requires manual execution.

No scheduling or workflow orchestration service
has been configured.

---

## Output Data Schema

The ingestion pipeline requests six fields
from the source API.

| Field | Expected Representation | Description |
|-------|-------------------------|-------------|
| unique_key | String | Service request identifier |
| borough | String | New York City borough |
| status | String | Service request status |
| created_date | Timestamp string | Request creation date |
| incident_zip | String | Incident ZIP code |
| closed_date | Timestamp string | Request closure date |

The current pipeline preserves the selected
source records without normalizing all fields.

Optional or unavailable fields may be absent
from individual JSON objects.

ZIP codes are kept as strings rather than
being converted into integers.

This preserves their identifier-like
representation, including possible leading zeros.

### Example Observed Record

```json
{
    "unique_key": "71342315",
    "borough": "BRONX",
    "status": "In Progress",
    "created_date": "2026-12-02T20:48:36.000",
    "incident_zip": "10468"
}
```

The closed_date field was absent from this
particular source record.

The example contains only the selected fields
and does not include incident street addresses.

---

## Server-Side Field Selection

The project includes an experiment comparing
full API responses with selected-field responses.

Run the experiment:

```bash
python3 field_selection_test.py
```

### Approach 1: Client-Side Selection

Request all available fields and select the
required fields after retrieval.

### Approach 2: Server-Side Selection

Request only the required fields using
the Socrata $select parameter.

```python
params = {
    "$limit": 100,
    "$order": "unique_key DESC",
    "$select": "unique_key,borough,status,created_date,incident_zip,closed_date"
}
```

This approach is related to projection pushdown.

### Observed Optimization Results

| Metric | Full Response | Selected Fields |
|--------|---------------|-----------------|
| Records | 100 | 100 |
| Decoded response body | 116298 bytes | 14457 bytes |
| Matching record IDs | Yes | Yes |

### Response Size Reduction

```text
Saved bytes: 101841
Size reduction: 87.57%
```

The selected-field response contained
approximately 12.43% of the original
decoded response body size.

### Measurement Method

```python
full_size = len(full_response.content)

selected_size = len(selected_response.content)

saved_bytes = full_size - selected_size

reduction_percentage = (
    saved_bytes / full_size
) * 100
```

The experiment measures decoded HTTP response
body size, not total compressed network traffic.

HTTP headers, TLS overhead, CPU consumption,
peak memory usage, and overall execution time
were not benchmarked.

Matching record identifiers also do not guarantee
that every field value remained unchanged between
requests against the live API.

The observed reduction applies to this experiment
and is not a universal performance guarantee.

---

## Pagination Strategy

The pipeline uses offset-based pagination
with explicit ordering.

Supported query parameters:

```text
$limit
$offset
$select
$order
```

The request size is calculated dynamically.

```python
remaining = api_max_records - len(all_records)

page_limit = min(api_limit, remaining)
```

The offset increases according to the
actual number of received records.

```python
offset += len(data)
```

### Observed Pagination Results

With a page size of 1,000 and a target
of 2,500 records:

| Page | Limit | Offset | Received | Total |
|------|-------|--------|----------|-------|
| 1 | 1000 | 0 | 1000 | 1000 |
| 2 | 1000 | 1000 | 1000 | 2000 |
| 3 | 500 | 2000 | 500 | 2500 |

The final page requests only the remaining
500 records.

Pagination terminates when:

- The configured target is reached.
- An empty response is received.
- A response contains fewer records than requested.

The partial-page termination condition assumes
that the API uses a short page to indicate
the end of the available results.

The pipeline uses explicit unique_key ordering.

However, offset-based pagination against a
changing source dataset may still skip or
repeat records.

---

## Retry and Failure Handling

The pipeline implements bounded retries
for supported temporary failures.

### Retryable HTTP Status Codes

```python
retryable_status_codes = {
    429, 500, 502, 503, 504
}
```

| Status Code | Description |
|-------------|-------------|
| 429 | Too Many Requests |
| 500 | Internal Server Error |
| 502 | Bad Gateway |
| 503 | Service Unavailable |
| 504 | Gateway Timeout |

Connection failures and timeout exceptions
also use the bounded retry mechanism.

TLS verification failures, invalid URLs,
invalid JSON responses, and unsupported
HTTP failures terminate execution.

### Exponential Backoff

```python
delay = api_backoff_seconds * (
    2 ** (attempt - 1)
)
```

Default retry behavior:

| Attempt | Behavior After Failure |
|---------|------------------------|
| 1 | Wait 2 seconds and retry |
| 2 | Wait 4 seconds and retry |
| 3 | Terminate with an exception |

Three maximum attempts represent one
initial request and up to two retries.

### Retry-After Handling

When a supported numeric Retry-After
header is present, the pipeline uses
the larger of the calculated backoff
and the requested waiting period.

```python
delay = max(delay, int(retry_after))
```

The implementation does not yet support
HTTP-date Retry-After values.

A required waiting period above 60 seconds
causes the current execution to terminate.

### Request Spacing

A configurable delay is applied between
successful pagination requests.

```dotenv
API_PAGE_DELAY=1
```

This provides basic request pacing.

It is not a comprehensive distributed
rate-limiting mechanism.

---

## Data Quality and Validation

The ingestion pipeline performs basic
checks before publishing its output.

These include:

- Expected top-level JSON list structure
- Nonempty accumulated output
- Duplicate record identifier detection
- Warning when fewer records are received
  than the configured target

Duplicate identifiers cause the pipeline
to fail rather than silently remove records.

### Independent Output Verification

After ingestion, run:

```bash
python3 verify_output.py
```

The verification script checks:

- Successful JSON parsing for every line
- Dictionary record structure
- Required unique_key presence
- Required created_date presence
- Expected record count
- Absence of duplicate identifiers

The verifier currently expects exactly
2,500 records.

If the configured target is changed,
the verifier's expected count must also
be adjusted.

This verification happens after the
ingestion program publishes its output.

Comprehensive record-level schema validation
before publication remains a future improvement.

---

## Reliable JSONL Storage

Generated output:

```text
data/raw/nyc_311_api.jsonl
```

JSON Lines stores one independent JSON
value per line.

The project stores one service request
object per line.

### Storage Strategy

The pipeline does not immediately
overwrite the final output file.

Instead, it writes to:

```text
data/raw/nyc_311_api.jsonl.tmp
```

After successful writing, the temporary
file replaces the final output.

```python
temp_path.replace(output_path)
```

Temporary file cleanup is attempted
through a finally block.

```python
finally:
    temp_path.unlink(missing_ok=True)
```

This pattern improves file publication
reliability and protects an existing
output from many failures occurring
before replacement.

Atomic replacement depends on filesystem
behavior.

It does not guarantee full durability
after power loss or provide protection
against simultaneous writers.

### Repeated Execution

Each successful run replaces the previous
output rather than appending records
to the existing JSONL file.

Because the source is live, repeated runs
may retrieve different records.

Identical file contents across successful
runs are not guaranteed.

---

## Execution Results

The completed pipeline was executed
against the real NYC 311 API on
December 4, 2026.

### Observed Results

| Metric | Result |
|--------|--------|
| Target records | 2500 |
| Retrieved records | 2500 |
| Unique identifiers | 2500 |
| Duplicate identifiers | 0 |
| Successful page requests | 3 |
| Saved JSONL records | 2500 |
| Output file size | 400842 bytes |
| Elapsed time between first and final logs | 9.124 seconds |

The execution duration was calculated
from application log timestamps.

It is a single observed execution,
not a formal performance benchmark.

### Ingestion Summary

```text
INFO | --- INGESTION SUMMARY ---
INFO | Target records: 2500
INFO | Total records: 2500
INFO | Unique records: 2500
INFO | Duplicate IDs: 0
```

### Storage Summary

```text
INFO | --- STORAGE SUMMARY ---
INFO | Saved records: 2500
INFO | File size: 400842 bytes
INFO | API ingestion completed successfully.
```

### Verification Results

```text
Total records: 2500
Unique IDs: 2500
Duplicate IDs: 0
Data integrity test passed.
```

All observed record counts matched across
ingestion, storage, and independent
output verification.

---

## Reliability Testing

The project was evaluated using manual
integration experiments and an independent
output verification script.

### Failure Safety Test

Calculate the existing output checksum:

```bash
sha256sum data/raw/nyc_311_api.jsonl
```

Introduce an invalid API URL temporarily:

```bash
API_URL=invalid-url python3 ingestion.py
```

Observed failure:

```text
requests.exceptions.MissingSchema
```

Check the exit code immediately:

```bash
echo $?
```

Observed result:

```text
1
```

Calculate the checksum again:

```bash
sha256sum data/raw/nyc_311_api.jsonl
```

The SHA-256 digests calculated before
and after the failed execution were
identical.

This confirmed that the invalid API
request did not modify the existing
output file.

### Retry Failure Test

A local connection failure can be
introduced without sending unnecessary
failed requests to the external API.

```bash
API_URL=http://127.0.0.1:1 python3 ingestion.py
```

Expected behavior:

```text
WARNING | Timeout or connection error.
WARNING | Attempt 1 failed. Retrying in 2 seconds.
WARNING | Timeout or connection error.
WARNING | Attempt 2 failed. Retrying in 4 seconds.
WARNING | Timeout or connection error.
ERROR | Maximum attempts reached.
```

The expected retry behavior was confirmed
during development, although the complete
terminal output was not retained.

### Temporary File Check

```bash
find data/raw/ -name "*.tmp"
```

No remaining temporary files were observed
after the completed tests.

### Test Summary

| Test | Status |
|------|--------|
| Real API communication | Passed |
| Configuration-driven requests | Passed |
| Server-side field selection | Passed |
| Offset-based pagination | Passed |
| Final partial page calculation | Passed |
| Duplicate ID detection | Passed for observed output |
| JSONL file generation | Passed |
| Record count reconciliation | Passed |
| JSON parsing verification | Passed |
| Required field presence | Passed |
| Invalid URL handling | Passed |
| Non-retryable failure handling | Passed |
| Bounded connection retries | Developer-confirmed |
| Nonzero exit code reporting | Passed |
| Existing output preservation | Passed |
| Temporary file absence | Passed |
| Git ignore verification | Passed |
| Repeated successful execution | Final rerun not recorded |
| HTTP 429 retry simulation | Not yet tested directly |
| HTTP 503 retry simulation | Not yet tested directly |
| Duplicate-containing input simulation | Not yet tested directly |
| File-writing failure simulation | Not yet tested directly |

Implemented behavior and experimentally
verified behavior are documented separately.

---

## Logging and Observability

The pipeline uses Python's standard
logging module.

Log format:

```text
TIMESTAMP | LEVEL | MESSAGE
```

Execution logs include:

- Project initialization
- Configured page size
- Target record count
- Page numbers and offsets
- Received record counts
- Retry attempts
- Retry waiting periods
- Duplicate identifier counts
- Output file location
- Output file size
- Successful or failed execution status

Logging provides visibility into the
pipeline's behavior and supports
troubleshooting.

The current implementation uses
terminal-based logging.

Centralized logging, metrics collection,
monitoring, and alerting are outside
the current project scope.

---

## Security and Version Control

Local runtime configuration and generated
artifacts are excluded from version control.

The project uses:

```gitignore
.venv/
.env
__pycache__/
/data/raw/
*.tmp
```

### Verify Ignore Rules

```bash
git check-ignore -v .env .venv/ data/raw/nyc_311_api.jsonl
```

Check for tracked files matching
ignore rules:

```bash
git ls-files -ci --exclude-standard
```

The expected configuration and generated
data paths were successfully ignored
during project testing.

No currently tracked files matched the
standard ignore rules at the time
of verification.

The repository shares:

- Source code
- Dependency specifications
- Configuration templates
- Learning documentation

The repository does not intentionally
include downloaded raw datasets or
local secret configuration.

---

## Current Limitations

This project is an educational
Data Engineering implementation.

It is not a fully production-ready
distributed ingestion system.

Current limitations include:

- All retrieved records are accumulated
  in memory before storage.
- Offset-based pagination does not
  guarantee a consistent source snapshot.
- Duplicate detection does not establish
  complete source coverage.
- Missing optional fields are not normalized.
- Full schema validation is not implemented
  before output publication.
- The independent verifier uses a fixed
  expected record count.
- Numeric Retry-After values are supported,
  but HTTP-date values are not.
- Retry jitter is not implemented.
- Persistent HTTP sessions are not used.
- The fixed temporary filename does not
  support concurrent pipeline executions safely.
- The pipeline replaces one output file
  rather than maintaining historical snapshots.
- Persistent checkpoints are not implemented.
- Source freshness is not independently enforced.
- Automated unit tests and controlled failure
  injection are not yet implemented.
- Automatic scheduling is not configured.

These limitations define the boundary
of the current learning project and
provide opportunities for future work.

---

## Future Improvements

### Modular Python Architecture

- Separate configuration management.
- Extract reusable HTTP client functions.
- Separate pagination and storage logic.
- Reduce dependencies on global state.
- Introduce type hints.
- Implement a clear application entry point.

### Automated Testing

- Introduce pytest.
- Mock external API responses.
- Test pagination termination conditions.
- Simulate duplicate identifiers.
- Test retry and timeout behavior.
- Simulate HTTP 429 and 503 responses.
- Test file-writing failures.
- Make output verification configurable.

### Data Processing

- Implement streaming or page-by-page storage.
- Normalize and validate record schemas.
- Introduce pandas for data transformation.
- Explore Parquet and PyArrow.
- Implement larger dataset processing.

### Data Platform Integration

- Integrate PostgreSQL.
- Introduce incremental ingestion.
- Maintain historical snapshots.
- Implement persistent checkpoints.
- Containerize the pipeline.
- Introduce workflow orchestration.
- Add monitoring and alerting.

These improvements will be explored in
later stages of the Data Engineering
learning journey.

---

## Related Learning Notes

This project applies concepts documented
in the Python for Data Engineering section
of the repository.

### Phase 4 Notes

- [Virtual Environments and Dependencies](../../virtual-environments-and-dependencies.md)
- [Environment Variables and Secrets](../../environment-variables-and-secrets.md)
- [HTTP and REST API](../../http-and-rest-api.md)
- [Python API Ingestion](../../python-api-ingestion.md)
- [Pagination, Retry and API Reliability](../../pagination-retry-and-api-reliability.md)

### Previous Learning Notes

- [Pythonic Data Handling](../../pythonic-data-handling.md)
- [Files and Paths](../../files-and-paths.md)
- [CSV and JSON](../../csv-and-json.md)
- [Exceptions and Logging](../../exceptions-and-logging.md)
- [ETL and Pipeline Reliability](../../etl-and-pipeline-reliability.md)

### Previous Project

- [NYC 311 CSV ETL Pipeline](../nyc-311-pipeline/README.md)

---

## Reference Documentation

- [NYC Open Data](https://data.cityofnewyork.us/)
- [NYC 311 Dataset](https://data.cityofnewyork.us/d/erm2-nwe9)
- [Socrata Developer Documentation](https://dev.socrata.com/)
- [Python Requests Documentation](https://requests.readthedocs.io/)
- [Python-dotenv](https://pypi.org/project/python-dotenv/)
- [Python Standard Library](https://docs.python.org/3/library/)
- [HTTP Semantics — RFC 9110](https://www.rfc-editor.org/rfc/rfc9110)
- [JSON Lines](https://jsonlines.org/)

---

## Learning Outcomes

Through this project, I practiced:

- Python virtual environment management
- Dependency installation and version pinning
- Environment-based application configuration
- Secrets management fundamentals
- HTTP and REST API communication
- Response object inspection
- JSON parsing and field extraction
- Server-side field selection
- Projection pushdown concepts
- Offset-based pagination
- Retry policies and exponential backoff
- Basic rate-limit handling
- Exception handling and logging
- Duplicate identifier detection
- JSONL serialization
- Atomic file replacement
- Data integrity verification
- SHA-256-based failure safety testing
- Git repository hygiene
- Technical project documentation

The project successfully retrieved and
stored 2,500 real NYC 311 records with
zero duplicate identifiers in the
observed output.

A separate field selection experiment
demonstrated an 87.57% reduction in
decoded response body size.

The completed work provides a foundation
for modular Python architecture,
automated testing, database integration,
large-scale data processing, and
workflow orchestration.

---

## Project Status

Completed educational implementation.

The core API ingestion, pagination, retry,
JSONL storage, and independent output
verification components are implemented.

Remaining limitations and untested failure
scenarios are documented for future
development.

Part of the Data Engineering Journey:

https://github.com/esma-codes/data-engineering-journey