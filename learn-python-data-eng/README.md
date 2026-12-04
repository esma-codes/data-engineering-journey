# Python for Data Engineering

## Overview

This section is part of my Data Engineering learning journey.

The goal is to develop practical Python skills for building
efficient, reliable, maintainable, and reproducible data pipelines.

Rather than focusing only on Python syntax, this section
emphasizes real-world data processing and fundamental
Data Engineering principles.

The learning process combines theoretical knowledge,
practical programming exercises, real-world datasets,
reliability testing, and technical documentation.

## Learning Objectives

- Write readable and efficient Python code.
- Process large datasets incrementally.
- Work with files and directories.
- Read and write structured data formats.
- Validate data structures and individual records.
- Handle exceptions and pipeline failures.
- Implement logging and performance monitoring.
- Build reliable and reproducible ETL pipelines.
- Manage Python environments and dependencies.
- Separate runtime configuration from application logic.
- Retrieve real-world data through REST APIs.
- Implement pagination and bounded retry mechanisms.
- Optimize data retrieval through server-side field selection.
- Store and verify ingested data reliably.
- Build modular and testable data applications.
- Develop practical Data Engineering projects.

---

## Study Notes

| Topic | Description |
|---|---|
| [Pythonic Data Handling](pythonic-data-handling.md) | Iterators, generators, yield, comprehensions, unpacking, lambda, map, and filter |
| [Files and Paths](files-and-paths.md) | Pathlib, file operations, context managers, encoding, and temporary files |
| [CSV and JSON](csv-and-json.md) | CSV processing, JSON, JSONL, serialization, and format conversion |
| [Exceptions and Logging](exceptions-and-logging.md) | Exception handling, logging levels, exit codes, and execution time |
| [ETL and Pipeline Reliability](etl-and-pipeline-reliability.md) | ETL, data quality, schema validation, reconciliation, idempotency, and atomic file replacement |
| [Virtual Environments and Dependencies](virtual-environments-and-dependencies.md) | Virtual environments, pip, PyPI, dependency management, version pinning, and reproducibility |
| [Environment Variables and Secrets](environment-variables-and-secrets.md) | Bash environment variables, dotenv, external configuration, validation, and secrets management |
| [HTTP and REST API](http-and-rest-api.md) | HTTP, HTTPS, REST, methods, endpoints, headers, status codes, authentication, and authorization |
| [Python API Ingestion](python-api-ingestion.md) | Requests, response objects, JSON parsing, data extraction, and server-side field selection |
| [Pagination, Retry and API Reliability](pagination-retry-and-api-reliability.md) | Pagination, retry mechanisms, exponential backoff, rate-limit handling, JSONL storage, and reliability testing |

---

## Learning Progress

| Phase | Topic | Status |
|---|---|---|
| Phase 1 | Python Foundations for Data Engineering | Completed |
| Phase 2 | Files and Data Formats | Completed |
| Phase 3 | Exception Handling and Pipeline Reliability | Completed |
| Phase 4 | Python Environments and API Ingestion | Completed |
| Phase 5 | Software Engineering for Data Pipelines | Upcoming |
| Phase 6 | Advanced Data Processing | Not Started |
| Phase 7 | Final Python ETL Project | Not Started |

### Phase 1 — Python Foundations for Data Engineering

- [x] Iterables and iterators
- [x] Generators and yield
- [x] Lazy and eager evaluation
- [x] List and dictionary comprehensions
- [x] Generator expressions
- [x] Unpacking
- [x] Lambda functions
- [x] map() and filter()
- [x] Context managers

### Phase 2 — Files and Data Formats

- [x] Object-oriented path management with pathlib
- [x] Relative and absolute paths
- [x] File reading and writing
- [x] Memory-efficient file processing
- [x] Character encoding
- [x] CSV reader and writer
- [x] DictReader and DictWriter
- [x] JSON serialization and deserialization
- [x] CSV and JSON conversion
- [x] JSON Lines fundamentals

### Phase 3 — Exception Handling and Pipeline Reliability

- [x] Exception handling
- [x] Raising and re-raising exceptions
- [x] Process exit codes
- [x] Logging configuration
- [x] Logging severity levels
- [x] ETL fundamentals
- [x] Schema validation
- [x] Data quality validation
- [x] Data reconciliation
- [x] Execution time measurement
- [x] Idempotency fundamentals
- [x] Checksum fundamentals
- [x] Temporary file management
- [x] Atomic file replacement
- [x] Failure testing fundamentals

### Phase 4 — Python Environments and API Ingestion

#### Environment and Dependency Management

- [x] Virtual environments
- [x] Python venv module
- [x] Virtual environment activation and deactivation
- [x] PATH and interpreter selection
- [x] pip and package management
- [x] PyPI
- [x] Standard library vs third-party packages
- [x] Direct and transitive dependencies
- [x] Dependency management
- [x] Dependency resolution
- [x] Package versioning and dependency pinning
- [x] requirements.txt
- [x] pip freeze, pip list, pip show, and pip check
- [x] Reproducible environment setup

#### Configuration and Secrets Management

- [x] Shell variables and environment variables
- [x] Bash export and unset
- [x] Parent and child process environments
- [x] Temporary environment variable overrides
- [x] os.getenv() and os.environ
- [x] Default configuration values
- [x] Configuration type conversion
- [x] Configuration validation
- [x] Fail Fast principle
- [x] .env configuration files
- [x] python-dotenv
- [x] load_dotenv()
- [x] Configuration precedence
- [x] Environment variable overrides
- [x] .env.example templates
- [x] Secrets management fundamentals

#### HTTP and REST APIs

- [x] Client-server architecture
- [x] HTTP fundamentals
- [x] HTTPS and TLS
- [x] REST APIs
- [x] URL structure and endpoints
- [x] HTTP methods
- [x] CRUD operations
- [x] HTTP request and response structure
- [x] Query parameters and headers
- [x] URL encoding
- [x] Accept and Content-Type headers
- [x] HTTP status codes
- [x] Authentication and authorization
- [x] API keys and tokens
- [x] Bearer tokens
- [x] Socrata application token fundamentals

#### Python API Ingestion

- [x] API requests with Python
- [x] Requests package
- [x] Response objects
- [x] Attributes, properties, and methods
- [x] HTTP error checking
- [x] Response headers
- [x] Bytes and decoded text
- [x] JSON response parsing
- [x] Data extraction
- [x] Missing field handling
- [x] Client-side field selection
- [x] Server-side field selection
- [x] Socrata Query Language fundamentals
- [x] Projection pushdown
- [x] Predicate pushdown fundamentals
- [x] API response size optimization
- [x] Configuration-driven API requests

#### Pagination and Reliability

- [x] Offset-based pagination
- [x] Dynamic page size calculation
- [x] Pagination termination conditions
- [x] Deterministic ordering
- [x] List accumulation with extend()
- [x] Network timeouts
- [x] HTTP exception handling
- [x] Retry mechanisms
- [x] Retryable and non-retryable failures
- [x] Maximum attempt limits
- [x] Exponential backoff
- [x] Numeric Retry-After handling
- [x] Basic request pacing
- [x] Duplicate identifier detection
- [x] Automated API ingestion pipeline
- [x] JSONL storage
- [x] Temporary file management
- [x] Atomic file replacement
- [x] Independent output verification
- [x] Data reconciliation
- [x] SHA-256 failure safety testing
- [x] Git ignore verification

### Phase 5 — Software Engineering for Data Pipelines

- [ ] Modular pipeline architecture
- [ ] Separation of concerns
- [ ] Functions and reusable components
- [ ] Python modules and packages
- [ ] Import mechanisms
- [ ] Entry points and main functions
- [ ] __name__ and __main__
- [ ] Type hints
- [ ] Configuration management
- [ ] Configuration objects
- [ ] Dependency injection fundamentals
- [ ] Unit testing with pytest
- [ ] Integration testing
- [ ] Test fixtures
- [ ] Mocking external dependencies
- [ ] Automated data validation tests
- [ ] Automated API reliability tests

### Phase 6 — Advanced Data Processing

- [ ] Large dataset processing
- [ ] Chunk-based processing
- [ ] Pandas for Data Engineering
- [ ] Series and DataFrames
- [ ] Data inspection
- [ ] Missing value handling
- [ ] Data type optimization
- [ ] Schema normalization
- [ ] Data transformation and aggregation
- [ ] Filtering and grouping
- [ ] Joining and merging datasets
- [ ] Vectorized operations
- [ ] Memory optimization
- [ ] Parquet file format
- [ ] Columnar storage
- [ ] Apache Arrow and PyArrow
- [ ] Compression
- [ ] Performance optimization

### Phase 7 — Final Python ETL Project

- [ ] Automated data ingestion
- [ ] Modular ETL architecture
- [ ] External configuration
- [ ] Data transformation
- [ ] Data quality validation
- [ ] Efficient data storage
- [ ] Error handling and logging
- [ ] Automated testing
- [ ] Reproducible execution
- [ ] Performance evaluation
- [ ] Project documentation

---

## Hands-On Projects

### 01 — NYC 311 ETL Pipeline

[View Project](labs/nyc-311-pipeline/)

**Status: Completed educational implementation**

A file-based batch ETL pipeline built using real-world
public service request data from NYC Open Data.

The initial dataset contains 10,000 service requests.

#### Technologies

- Python
- Python Standard Library
- pathlib
- csv
- logging
- time
- Linux
- Git and GitHub
- NYC Open Data API
- curl

#### Implemented Features

- Incremental CSV processing
- Required-column validation
- Record-level data quality checks
- Valid and invalid record separation
- Record count reconciliation
- Operational logging
- Exception handling
- Execution time measurement
- Idempotent output generation
- Temporary output files
- Individual atomic file replacement
- Temporary file cleanup

#### Pipeline Architecture

```text
NYC Open Data API
        |
        | Manual download with curl
        v
     Raw CSV
        |
        v
 Python ETL Pipeline
        |
        v
 Schema Validation
        |
        v
 Data Quality Validation
        |
        +----------------------+
        |                      |
        v                      v
  Valid Records         Invalid Records
        |                      |
        v                      v
  Temporary CSV          Temporary CSV
        |                      |
        +----------------------+
                   |
                   v
        Data Reconciliation
                   |
                   v
         File Replacement
                   |
         +---------+---------+
         |                   |
         v                   v
     cleaned.csv       rejected.csv
```

#### Observed Results

| Metric | Result |
|---|---:|
| Input records | 10,000 |
| Valid records | 10,000 |
| Invalid records | 0 |
| Missing incident ZIP codes | 102 |
| Example execution time | 0.251 seconds |

The missing ZIP codes were retained according to
the project's validation rules.

These results belong to the original downloaded
dataset snapshot.

Downloading newer records may produce different results.

#### Failure Testing

| Test | Status |
|---|---|
| Normal pipeline execution | Passed |
| Required-column validation with valid input | Passed |
| Missing unique_key | Passed |
| Missing created_date | Passed |
| Missing input file | Passed |
| Non-zero exit code on missing input | Passed |
| Record count reconciliation | Passed |
| Execution time logging | Passed |
| Repeated execution without record count growth | Passed |
| Checksum-based output comparison | Not yet verified |
| Simulated failure and temporary file cleanup | Not yet verified |

The project is an educational implementation and is not
intended to represent a complete production-ready system.

---

### 02 — NYC 311 API Ingestion Pipeline

[View Project](labs/nyc-311-api-ingestion/)

**Status: Completed educational implementation**

A configuration-driven Python ingestion pipeline that
retrieves real NYC 311 service request records through
a public REST API.

This project extends the previous file-based ETL pipeline
by automating data extraction and introducing pagination,
retry mechanisms, server-side optimization, and reliable
JSONL storage.

#### Data Source

| Property | Value |
|---|---|
| Provider | NYC Open Data |
| Dataset | 311 Service Requests from 2020 to Present |
| Dataset ID | erm2-nwe9 |
| API Platform | Socrata |
| Access Method | HTTPS REST API |
| Response Format | JSON |
| Output Format | JSONL |

Dataset page:

https://data.cityofnewyork.us/d/erm2-nwe9

API endpoint:

```text
https://data.cityofnewyork.us/resource/erm2-nwe9.json
```

The pipeline performs read-only GET requests.

No application token was required for the public
API requests demonstrated in this project.

#### Technologies

- Python 3.14.4
- Python Standard Library
- Requests
- python-dotenv
- pathlib
- os
- json
- logging
- time
- JSON Lines
- Linux / Ubuntu / WSL
- Bash
- Git and GitHub

#### Implemented Features

- Isolated Python virtual environment
- Pinned Python dependencies
- Environment-based configuration
- Configuration validation
- Automated HTTP GET requests
- Server-side field selection
- JSON response parsing
- Offset-based pagination
- Dynamic request sizing
- Explicit record ordering
- Configurable network timeouts
- Bounded retry mechanisms
- Exponential backoff
- Numeric Retry-After handling
- Configurable request spacing
- HTTP exception handling
- Duplicate identifier detection
- JSONL output generation
- Temporary file writing
- Atomic file replacement
- Temporary file cleanup
- Independent data integrity verification
- SHA-256 failure safety testing
- Execution logging
- Nonzero exit codes on failures
- Version control protection

#### Pipeline Architecture

```mermaid
flowchart TD
    A["Environment Configuration"] --> B["Configuration Validation"]
    B --> C["Prepare HTTP Request"]
    C --> D["NYC 311 REST API"]
    D --> E{"Request Result"}

    E -->|"Retryable Failure"| F{"Attempts Remaining?"}
    F -->|"Yes"| G["Exponential Backoff"]
    G --> C
    F -->|"No"| X["Failed Execution"]

    E -->|"Non-retryable Failure"| X

    E -->|"Success"| H["JSON Parsing and Structure Validation"]
    H --> I["Record Accumulation"]
    I --> J{"More Records Required?"}

    J -->|"Yes"| K["Update Offset and Apply Delay"]
    K --> C

    J -->|"No"| L["Duplicate Detection"]
    L --> M{"Basic Output Checks Passed?"}

    M -->|"No"| X
    M -->|"Yes"| N["Temporary JSONL File"]

    N --> O["Atomic File Replacement"]
    O --> P["Final JSONL Output"]
    P --> Q["Independent Data Integrity Verification"]
```

The output verification script is executed
separately after successful ingestion.

#### Configuration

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

Runtime configuration is separated from
application logic.

Existing environment variables take precedence
over dotenv values under the default configuration
loading behavior.

#### Selected Data Fields

The ingestion pipeline requests six fields:

| Field | Description |
|---|---|
| unique_key | Service request identifier |
| borough | New York City borough |
| status | Service request status |
| created_date | Request creation timestamp |
| incident_zip | Incident ZIP code |
| closed_date | Request closure timestamp |

The raw output preserves the selected source records.

Unavailable fields may be absent from individual
JSON objects.

#### Server-Side Optimization Experiment

A separate experiment compared full API responses
with responses containing only six required fields.

Both requests retrieved 100 records using the
same explicit record ordering.

The returned record identifiers matched.

| Metric | Observed Result |
|---|---:|
| Full response records | 100 |
| Selected response records | 100 |
| Full response body size | 116,298 bytes |
| Selected response body size | 14,457 bytes |
| Saved bytes | 101,841 bytes |
| Response body size reduction | 87.57% |

This experiment demonstrates the practical
benefit of server-side field selection and
projection pushdown.

The measurement used:

```python
len(response.content)
```

Therefore, the observed reduction represents
decoded HTTP response body size rather than
total compressed network traffic.

The experiment does not establish an equivalent
reduction in execution time, CPU usage, or
memory consumption.

The observed percentage is specific to the
tested records and request conditions.

#### Pagination Results

The completed pipeline uses a page size of
1,000 records and a target of 2,500 records.

| Page | Limit | Offset | Received | Accumulated |
|---|---:|---:|---:|---:|
| 1 | 1000 | 0 | 1000 | 1000 |
| 2 | 1000 | 1000 | 1000 | 2000 |
| 3 | 500 | 2000 | 500 | 2500 |

The final page dynamically requests only
the remaining 500 records.

#### Observed Results

The completed ingestion pipeline was executed
against the real NYC 311 API on December 4, 2026.

| Metric | Result |
|---|---:|
| Target records | 2,500 |
| Retrieved records | 2,500 |
| Unique identifiers | 2,500 |
| Duplicate identifiers | 0 |
| Successful page requests | 3 |
| Saved JSONL records | 2,500 |
| Independently verified records | 2,500 |
| Output file size | 400,842 bytes |
| Elapsed time between first and final logs | 9.124 seconds |

The execution duration represents a single
observed run and is not a formal benchmark.

#### Generated Output

```text
data/raw/nyc_311_api.jsonl
```

The pipeline stores one JSON object per line.

Successful execution replaces the existing output
rather than continuously appending records.

Because the source dataset changes over time,
successful runs may produce different contents.

#### Data Integrity Verification

The independent verification script is:

```text
verify_output.py
```

Observed verification output:

```text
Total records: 2500
Unique IDs: 2500
Duplicate IDs: 0
Data integrity test passed.
```

The verifier checks:

- Valid JSON parsing for every line
- Dictionary record structure
- Required unique_key presence
- Required created_date presence
- Expected record count
- Duplicate identifiers

All observed record counts matched across
ingestion, storage, and output verification.

The verifier currently expects 2,500 records
and does not provide comprehensive field-level
or business-rule validation.

#### Failure Testing

| Test | Status |
|---|---|
| Normal API ingestion | Passed |
| Configuration-driven requests | Passed |
| Server-side field selection | Passed |
| Offset-based pagination | Passed |
| Dynamic final page calculation | Passed |
| JSONL output generation | Passed |
| Record count reconciliation | Passed |
| JSON parsing verification | Passed |
| Required field presence | Passed |
| Duplicate ID check | Passed for observed output |
| Invalid URL handling | Passed |
| Non-retryable failure handling | Passed |
| Bounded connection retries | Developer-confirmed |
| Nonzero exit code reporting | Passed |
| Existing output preservation | Passed |
| SHA-256 checksum comparison | Passed |
| Temporary file absence | Passed |
| Git ignore verification | Passed |
| Tracked ignored file check | Passed |
| Repeated successful execution | Final rerun not recorded |
| HTTP 429 retry simulation | Not yet tested directly |
| HTTP 503 retry simulation | Not yet tested directly |
| Duplicate-containing input simulation | Not yet tested directly |
| Simulated file-writing failure | Not yet tested directly |

The complete terminal output for the bounded
connection retry test was not retained.

The invalid URL failure test returned exit code 1.

SHA-256 checksums calculated before and after
the failed execution were identical.

This verified that an API-stage failure did not
modify the previously generated output file.

Failure during temporary file writing has not
yet been directly simulated.

#### Current Limitations

The project is an educational implementation.

Current limitations include:

- All retrieved records are accumulated in memory.
- Offset-based pagination does not guarantee a
  consistent snapshot of a changing source dataset.
- Duplicate detection does not prove source completeness.
- Missing optional fields are not normalized.
- Full schema validation before publication is not implemented.
- The independent verifier uses a fixed expected record count.
- HTTP-date Retry-After values are not supported.
- Randomized retry jitter is not implemented.
- Persistent HTTP sessions are not used.
- Simultaneous executions are not supported safely.
- Historical output snapshots are not maintained.
- Persistent checkpoints are not implemented.
- Source freshness is not independently enforced.
- Automated unit tests have not yet been introduced.
- Automatic scheduling is not configured.

These limitations provide opportunities for
future modularization, testing, optimization,
and workflow orchestration.

---

## Project Progression

The hands-on projects build on previously
learned concepts.

| Capability | Project 01 | Project 02 |
|---|---|---|
| Data source | NYC 311 | NYC 311 |
| Data retrieval | Manual CSV download | Automated API requests |
| Input format | CSV | JSON |
| Output format | CSV | JSONL |
| Configuration | Python code | Environment variables |
| Processing approach | Incremental CSV processing | Paginated retrieval and in-memory accumulation |
| Schema validation | Required columns and selected record rules | Basic response checks and post-write verification |
| Data quality checks | Valid and invalid record separation | Required field and duplicate ID verification |
| Network timeout handling | Outside pipeline scope | Implemented |
| Retry mechanisms | Outside pipeline scope | Implemented |
| Server-side optimization | Outside pipeline scope | Implemented |
| Logging | Implemented | Implemented |
| Atomic file replacement | Implemented | Implemented |
| SHA-256 failure verification | Not yet verified | Verified for API-stage failure |
| Automated unit tests | Future work | Future work |

The second project extends automated data
retrieval and reliability mechanisms.

The first project focuses more directly on
file-based data validation and transformation.

Both projects contribute complementary
skills to the Data Engineering learning journey.

---

## Directory Structure

```text
learn-python-data-eng/
├── README.md
├── pythonic-data-handling.md
├── files-and-paths.md
├── csv-and-json.md
├── exceptions-and-logging.md
├── etl-and-pipeline-reliability.md
├── virtual-environments-and-dependencies.md
├── environment-variables-and-secrets.md
├── http-and-rest-api.md
├── python-api-ingestion.md
├── pagination-retry-and-api-reliability.md
└── labs/
    ├── nyc-311-pipeline/
    │   ├── README.md
    │   ├── .gitignore
    │   ├── pipeline.py
    │   ├── data/
    │   │   ├── raw/
    │   │   └── processed/
    │   └── logs/
    │
    └── nyc-311-api-ingestion/
        ├── README.md
        ├── .gitignore
        ├── .env.example
        ├── requirements.txt
        ├── config_test.py
        ├── api_test.py
        ├── field_selection_test.py
        ├── ingestion.py
        ├── verify_output.py
        ├── .env
        ├── .venv/
        └── data/
            └── raw/
                └── nyc_311_api.jsonl
```

The directory structure includes local runtime
files and generated output directories.

The following items are intended to remain
outside version control:

- Raw datasets
- Generated output files
- Temporary files
- Runtime logs
- Local environment configuration
- Python virtual environments
- Generated Python cache files

Source code, dependency specifications, configuration
templates, and technical documentation are tracked.

---

## Engineering Principles

Throughout this learning journey, I focus on:

- Memory efficiency
- Data quality
- Reliability
- Reproducibility
- Maintainability
- Observability
- Idempotency
- Configuration separation
- Dependency isolation
- Efficient data retrieval
- Server-side optimization
- Bounded failure recovery
- Safe file publication
- Data integrity verification
- Secure configuration handling
- Clear documentation
- Safe failure handling
- Practical problem-solving

Implemented features and experimentally
verified behavior are documented separately.

The projects are educational implementations
that progressively introduce real-world
Data Engineering principles.

---

## Learning Approach

Each topic follows a structured learning process:

1. Understand the fundamental concept.
2. Study practical Python examples.
3. Implement the concept in code.
4. Apply it to real-world data.
5. Test normal and failure scenarios.
6. Analyze observed results.
7. Identify limitations and future improvements.
8. Document the knowledge.
9. Track progress with Git and GitHub.

The primary objective is to understand
not only how a solution works, but also
why a particular engineering approach
is appropriate.

---

## Current Learning Status

Four of the seven planned Python learning
phases have been completed.

| Milestone | Status |
|---|---|
| Pythonic data handling | Completed |
| File and data format processing | Completed |
| ETL and pipeline reliability | Completed |
| Python environment management | Completed |
| External configuration | Completed |
| REST API communication | Completed |
| Automated API ingestion | Completed |
| Pagination and bounded retry mechanisms | Completed |
| Reliable JSONL storage | Completed |
| Modular pipeline architecture | Upcoming |
| Automated testing | Upcoming |
| Advanced data processing | Planned |
| Final Python ETL project | Planned |

### Practical Achievements

- Completed two hands-on projects using real NYC 311 data.
- Processed 10,000 records in the file-based ETL project.
- Automated the retrieval of 2,500 records through three API requests.
- Verified 2,500 unique JSONL records with zero duplicate identifiers.
- Observed an 87.57% reduction in decoded response body size
  through server-side field selection.
- Verified output preservation during an API-stage failure
  using SHA-256 checksum comparison.
- Prepared ten technical Markdown learning notes.
- Documented project architecture, execution results,
  limitations, and reliability tests.

---

## Next Steps

### Phase 5 — Software Engineering for Data Pipelines

The next phase focuses on transforming the current
API ingestion program into a modular, reusable,
maintainable, and testable Python application.

Planned topics include:

- Python modules and packages
- Separation of concerns
- Reusable functions
- Application entry points
- Import mechanisms
- Type hints
- Configuration objects
- Dependency injection fundamentals
- Unit testing with pytest
- Test fixtures
- Mocking
- Integration testing
- Automated API reliability tests

The NYC 311 API Ingestion Pipeline will provide
the practical foundation for these exercises.

### Phase 6 — Advanced Data Processing

Future work will introduce:

- Pandas
- Large dataset processing
- Chunk-based processing
- Data transformation
- Schema normalization
- Memory optimization
- Apache Parquet
- Apache Arrow
- PyArrow
- Columnar data storage

### Phase 7 — Final Python ETL Project

The final Python project will combine:

- Automated data ingestion
- Modular application architecture
- External configuration
- Data validation
- Data transformation
- Efficient storage
- Logging
- Exception handling
- Automated testing
- Technical documentation

Future stages of the broader Data Engineering
learning journey will introduce containerization,
database integration, workflow orchestration,
cloud infrastructure, and scalable data processing.

---

Part of my long-term Data Engineering learning journey.