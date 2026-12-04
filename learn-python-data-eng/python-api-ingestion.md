# Python API Ingestion with Requests

## 1. Overview

API ingestion is the process of retrieving data from an
external Application Programming Interface and bringing
that data into a processing or storage system.

In Data Engineering, API ingestion is commonly part of
the extraction stage of an ETL or ELT pipeline.

Typical API ingestion responsibilities include:

- Connecting to external data sources
- Preparing HTTP requests
- Retrieving structured data
- Inspecting HTTP responses
- Parsing JSON content
- Selecting required data fields
- Validating response structures
- Handling network and HTTP errors
- Managing configuration
- Optimizing data retrieval
- Preparing records for downstream processing

This document describes the Python API ingestion
techniques practiced using the real NYC 311 dataset.

---

## 2. Project Data Source

The project uses public data provided by NYC Open Data.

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

The dataset contains real service request records
submitted to New York City.

This project continues the previous NYC 311 CSV-based
ETL pipeline by introducing automated data retrieval
through an API.

### Manual vs Automated Ingestion

| Manual Ingestion | Automated API Ingestion |
|------------------|-------------------------|
| Download files manually | Retrieve data programmatically |
| Manually repeat downloads | Automate repeated retrieval |
| Work with existing snapshots | Request available source records |
| Limited request customization | Configure query parameters |
| Manual error investigation | Programmatic error handling |

---

## 3. The Requests Package

Requests is a third-party Python package used
for HTTP communication.

It provides a convenient interface for sending
HTTP requests and inspecting HTTP responses.

### Installation

```bash
pip install requests
```

Alternatively:

```bash
python3 -m pip install requests
```

The package should normally be installed inside
the project's virtual environment.

### Importing Requests

```python
import requests
```

### Common HTTP Functions

```python
requests.get(url)
requests.post(url)
requests.put(url)
requests.patch(url)
requests.delete(url)
```

These functions correspond to HTTP methods.

The NYC 311 project primarily uses requests.get()
because its purpose is to retrieve public data.

---

## 4. Preparing the Development Environment

Project location:

```text
learn-python-data-eng/
└── labs/
    └── nyc-311-api-ingestion/
```

Enter the project directory:

```bash
cd ~/data-engineering-journey/learn-python-data-eng/labs/nyc-311-api-ingestion
```

Activate the existing virtual environment:

```bash
source .venv/bin/activate
```

Check the Python interpreter:

```bash
which python3
```

Check installed dependencies:

```bash
pip list
pip check
```

Open the project:

```bash
code .
```

The required third-party packages are:

- requests
- python-dotenv

The Python standard library provides the remaining
functionality used in the ingestion program.

---

## 5. Sending the First API Request

The initial API experiment was implemented
in the following file:

```text
api_test.py
```

Python code:

```python
import requests

url = "https://data.cityofnewyork.us/resource/erm2-nwe9.json"

params = {
    "$limit": 5
}

response = requests.get(
    url,
    params=params,
    timeout=30
)

print(response)
print(type(response))
print(response.status_code)
print(response.url)
```

### Observed Output

```text
<Response [200]>
<class 'requests.models.Response'>
200
https://data.cityofnewyork.us/resource/erm2-nwe9.json?%24limit=5
```

This confirmed that the Python application successfully
communicated with the real NYC 311 API.

---

## 6. Understanding requests.get()

Consider the following expression:

```python
response = requests.get(
    url,
    params=params,
    timeout=30
)
```

### Component Breakdown

| Component | Type | Responsibility |
|-----------|------|----------------|
| requests | Package | Provides HTTP functionality |
| get() | Package function | Sends an HTTP GET request |
| url | Variable | Stores the API endpoint |
| params | Dictionary variable | Stores query parameters |
| params= | Keyword argument | Supplies query parameters |
| timeout= | Keyword argument | Configures timeout behavior |
| response | Variable | References the returned Response object |

The requests.get() function does not directly
return a Python list containing the requested data.

It returns a Response object containing the
HTTP response and related information.

---

## 7. Keyword Arguments vs Variable Names

Consider:

```python
params = {
    "$limit": 5
}

response = requests.get(
    url,
    params=params
)
```

The two occurrences of params have different roles.

```text
params=params
   |      |
   |      +-- Developer-defined variable
   |
   +--------- Function parameter name
```

The parameter name on the left is defined
by the requests library.

The variable name on the right is selected
by the developer.

An equivalent implementation is:

```python
query_parameters = {
    "$limit": 5
}

response = requests.get(
    url,
    params=query_parameters
)
```

This distinction is important when using
functions from third-party libraries.

---

## 8. Query Parameters as Dictionaries

Python dictionaries are useful for preparing
API query parameters.

Example:

```python
params = {
    "$limit": 100,
    "$select": "unique_key,borough,status",
    "$where": "borough='BROOKLYN'",
    "$order": "created_date DESC"
}
```

The requests library converts the dictionary
into URL query parameters.

```python
response = requests.get(
    url,
    params=params,
    timeout=30
)
```

### Benefits

- Avoid manually constructing complex URLs
- Improve code readability
- Simplify configuration changes
- Automatically encode parameter values
- Support dynamic query construction

The supported parameter names are defined
by the target API.

---

## 9. URL Encoding

The requests library automatically performs
URL encoding when query parameters are supplied
through the params argument.

Original parameter:

```text
$limit=5
```

Observed URL:

```text
https://data.cityofnewyork.us/resource/erm2-nwe9.json?%24limit=5
```

The dollar sign was represented as:

```text
%24
```

This is a percent-encoded representation
of the same character.

### Common Encodings

| Character | Percent Encoding |
|-----------|------------------|
| $ | %24 |
| Space | %20 |
| ' | %27 |
| = | %3D |
| & | %26 |

Encoding depends on the character's role
and position within the URL.

In form-style query encoding, spaces may
also be represented using a plus sign.

Automatic URL encoding reduces errors
associated with manually constructed queries.

---

## 10. Sending HTTP Headers

HTTP request headers can also be represented
using a Python dictionary.

```python
headers = {
    "Accept": "application/json",
    "User-Agent": "NYC311-Pipeline"
}
```

Send the headers with the request:

```python
response = requests.get(
    url,
    params=params,
    headers=headers,
    timeout=30
)
```

### Header Responsibilities

| Header | Purpose |
|--------|---------|
| Accept | Specifies acceptable response media types |
| User-Agent | Identifies the requesting application |
| Authorization | Carries supported authentication credentials |
| X-App-Token | Identifies an application on the Socrata platform |

The completed NYC 311 pipeline uses Accept
and User-Agent headers.

An application token was not required
for the public data requests performed
during the project.

---

## 11. The Response Object

The Response object represents the HTTP
response received from the server.

```python
response = requests.get(url, timeout=30)
```

Inspect its type:

```python
print(type(response))
```

Observed result:

```text
<class 'requests.models.Response'>
```

### Class and Object Relationship

| Component | Meaning |
|-----------|---------|
| requests | Python package |
| models | Module inside requests |
| Response | Class |
| response | Variable referencing a Response instance |

The Response class provides attributes,
properties, and methods for inspecting
and processing the HTTP response.

### Common Response Interfaces

| Interface | Type | Purpose |
|-----------|------|---------|
| response.status_code | Attribute | HTTP status code |
| response.url | Attribute | Response URL |
| response.headers | Attribute | HTTP response headers |
| response.content | Property | Body as bytes |
| response.text | Property | Body as decoded text |
| response.json() | Method | Parse JSON content |
| response.raise_for_status() | Method | Raise an HTTP error when appropriate |

---

## 12. Attributes vs Methods

An attribute represents information
associated with an object.

Example:

```python
response.status_code
```

A method represents behavior provided
by an object's class.

Example:

```python
response.json()
```

### Comparison

```python
print(response.status_code)

data = response.json()
```

The first expression accesses an attribute.

The second expression calls a method.

Properties also use attribute access syntax,
even when their values are computed internally.

For example:

```python
response.text
response.content
```

These interfaces do not require parentheses.

Understanding this distinction helps connect
Object-Oriented Programming concepts with
practical Python library usage.

---

## 13. Inspecting HTTP Status Codes

The HTTP status code can be accessed using:

```python
print(response.status_code)
```

Observed result:

```text
200
```

A status code of 200 indicates that
the HTTP request succeeded.

However, successful HTTP communication
does not guarantee:

- Valid JSON content
- Expected response structure
- Complete data
- Fresh data
- Correct field values
- Absence of duplicate records

Application-level validation is still required.

---

## 14. The raise_for_status() Method

The requests library does not automatically
raise HTTPError merely because a server
returns a 4xx or 5xx response.

An explicit check can be performed:

```python
response.raise_for_status()
```

This method raises an HTTPError for
4xx and 5xx HTTP status codes.

Example:

```python
response = requests.get(
    url,
    params=params,
    timeout=30
)

response.raise_for_status()

data = response.json()
```

The HTTP status is checked before
the response body is parsed.

This prevents many HTTP error responses
from being processed as successful data.

The method does not validate the JSON
content or the expected response schema.

---

## 15. Inspecting Response Headers

Response headers can be accessed through:

```python
print(response.headers)

print(type(response.headers))
```

Observed type:

```text
<class 'requests.structures.CaseInsensitiveDict'>
```

A CaseInsensitiveDict is a dictionary-like
structure that supports case-insensitive
header name lookups.

Example:

```python
response.headers.get("Content-Type")
```

Equivalent lookup:

```python
response.headers.get("content-type")
```

Both expressions access the same header.

### Observed Content-Type

```text
application/json;charset=utf-8
```

This indicates that the returned content
was identified as JSON using UTF-8.

### Observed Response Metadata

```http
Server: nginx
Content-Type: application/json;charset=utf-8
Content-Encoding: gzip
Transfer-Encoding: chunked
```

The API also returned:

```http
X-SODA2-Data-Out-Of-Date: true
```

Provider-specific freshness indicators
should be interpreted using the relevant
API documentation.

The project observed this header but
did not implement a freshness validation policy.

---

## 16. Understanding Different get() Functions

Several Python interfaces use the name get.

However, they have different responsibilities.

```python
requests.get(url)

response.headers.get("Content-Type")

record.get("borough")

os.getenv("API_LIMIT")
```

### Comparison

| Expression | Type | Responsibility |
|------------|------|----------------|
| requests.get() | Package function | Sends an HTTP GET request |
| response.headers.get() | Mapping method | Retrieves a header value |
| record.get() | Dictionary method | Retrieves a dictionary value |
| os.getenv() | Module function | Retrieves an environment variable |

Similar function or method names do not
necessarily indicate identical behavior.

The object or module providing the
interface determines its meaning.

---

## 17. Response Content as Bytes

The response body can be accessed as bytes.

```python
print(response.content[:300])

print(type(response.content))
```

Observed type:

```text
<class 'bytes'>
```

Example:

```python
b'[{"unique_key":"71314476"}]'
```

The b prefix indicates a bytes literal.

Bytes represent binary data.

This interface is particularly useful
when working with:

- Images
- PDF documents
- ZIP archives
- Binary data formats
- Downloaded files

When using supported content compression
such as gzip, requests normally decodes
that compression automatically.

Therefore, response.content does not
necessarily represent the exact compressed
bytes transmitted across the network.

---

## 18. Response Content as Text

The response body can also be accessed
as decoded text.

```python
print(response.text[:300])

print(type(response.text))
```

Observed type:

```text
<class 'str'>
```

Example:

```python
'[{"unique_key":"71314476"}]'
```

Although the string contains JSON syntax,
it is still a Python string.

It must be parsed before individual
JSON records can be accessed as Python
dictionaries.

### Slicing

The expression:

```python
response.text[:300]
```

returns up to the first 300 characters.

Similarly:

```python
response.content[:300]
```

returns up to the first 300 bytes.

Slicing was used during API exploration
to avoid printing the entire response body.

---

## 19. JSON Parsing

JSON parsing converts JSON content
into usable Python data structures.

The Response class provides the json() method.

```python
data = response.json()
```

Inspect the returned object:

```python
print(type(data))

print(len(data))

print(type(data[0]))
```

### Observed Output

```text
<class 'list'>
5
<class 'dict'>
```

The API returned a JSON array containing
five JSON objects.

After parsing, Python represented that
structure as a list of dictionaries.

JSON parsing does not guarantee that
the resulting object is always a list.

The returned Python type depends on
the actual JSON structure.

---

## 20. JSON Type Mapping

| JSON Type | Python Type |
|-----------|-------------|
| Object | dict |
| Array | list |
| String | str |
| Integer number | int |
| Fractional number | float |
| true | True |
| false | False |
| null | None |

Example JSON:

```json
[
    {
        "unique_key": "71314476",
        "borough": "MANHATTAN",
        "closed_date": null
    }
]
```

Equivalent Python representation:

```python
[
    {
        "unique_key": "71314476",
        "borough": "MANHATTAN",
        "closed_date": None
    }
]
```

JSON null becomes Python None.

A missing JSON property is different
from an explicitly null-valued property.

---

## 21. Bytes, Text, and Parsed JSON

The following three interfaces provide
different representations of the response content.

### Bytes

```python
response.content
```

Example:

```python
b'[{"borough":"BROOKLYN"}]'
```

Type:

```text
bytes
```

### Text

```python
response.text
```

Example:

```python
'[{"borough":"BROOKLYN"}]'
```

Type:

```text
str
```

### Parsed JSON

```python
response.json()
```

Example:

```python
[{"borough": "BROOKLYN"}]
```

Type:

```text
list
```

### Conceptual Transformation

```text
Response Body as Bytes
          |
          | Character Decoding
          v
Response Body as Text
          |
          | JSON Parsing
          v
Python Data Structures
```

Decoding and parsing are different operations.

Decoding converts bytes into text.

Parsing interprets structured text
and constructs corresponding data structures.

The diagram represents the conceptual
relationship between these interfaces;
response.json() does not need to access
response.text first in every implementation.

---

## 22. response.json() vs json.loads()

Python's standard library provides
the json module.

Example:

```python
import json

data = json.loads(response.text)
```

The requests library provides a convenient
alternative:

```python
data = response.json()
```

Both approaches can parse valid JSON
into Python data structures.

The Response method handles the JSON
conversion through the requests library.

Using response.json() does not require
an additional import of the json module.

However, the json module is still useful
for reading and writing JSON files.

---

## 23. Inspecting the First Record

The parsed data is a list containing
dictionary objects.

```python
first_record = data[0]
```

The index 0 accesses the first list element.

Individual fields can then be accessed:

```python
print(first_record["unique_key"])

print(first_record["created_date"])

print(first_record["complaint_type"])
```

### Observed Output

```text
71314476
2026-12-01T03:01:01.000
Street Condition
```

These values were obtained from a real
NYC 311 API response during the project.

A list index should only be accessed
when the list contains the required element.

The initial exploration assumed that
at least one record was returned.

Reliable pipeline implementations
must handle empty responses explicitly.

---

## 24. Dictionary Access and Missing Fields

Python dictionaries support several
ways to retrieve values.

### Direct Key Access

```python
record["borough"]
```

If the key does not exist, Python
raises KeyError.

### Optional Key Access

```python
record.get("borough")
```

If the key does not exist, the method
returns None by default.

### Optional Access with a Default

```python
record.get("borough", "UNKNOWN")
```

If the key does not exist, the method
returns the specified default value.

### Comparison

| Expression | Missing Key Behavior |
|------------|----------------------|
| record["borough"] | Raises KeyError |
| record.get("borough") | Returns None |
| record.get("borough", "UNKNOWN") | Returns UNKNOWN |

The default value is used when the key
is absent, not necessarily when the
existing value is None or an empty string.

Missing required fields should not
be silently ignored.

---

## 25. Iterating Through API Records

A for loop can process every record
in the returned list.

```python
for record in data:

    unique_key = record.get("unique_key")
    borough = record.get("borough")
    status = record.get("status")
    created_date = record.get("created_date")

    print(
        unique_key,
        borough,
        status,
        created_date
    )
```

During each iteration, the record
variable references the next dictionary.

### Observed Output

```text
71314476 MANHATTAN Open 2026-12-01T03:01:01.000
71304476 Unspecified In Progress 2026-12-01T02:06:05.000
71309836 BROOKLYN In Progress 2026-12-01T02:05:18.000
71304519 MANHATTAN In Progress 2026-12-01T02:04:14.000
71309292 QUEENS In Progress 2026-12-01T02:03:51.000
```

This demonstrated the practical use
of Python lists, dictionaries, and loops
with real API data.

---

## 26. Data Extraction and Field Selection

The API may return more fields than
the pipeline requires.

The project selects six fields:

```text
unique_key
borough
status
created_date
incident_zip
closed_date
```

These fields were selected to maintain
compatibility with the requirements
of the previous NYC 311 CSV pipeline.

### Client-Side Field Selection

```python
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
```

The original data list remains unchanged.

A new list containing selected fields
is constructed.

---

## 27. Understanding append()

The append() method adds one element
to the end of a Python list.

```python
extracted_records.append(extracted_record)
```

In this example:

| Component | Type |
|-----------|------|
| extracted_records | List variable |
| append() | List method |
| extracted_record | Dictionary variable |

Each selected dictionary becomes
one element in the output list.

Example:

```python
records = []

records.append({"id": 101})

records.append({"id": 102})
```

Result:

```python
[
    {"id": 101},
    {"id": 102}
]
```

The method modifies the existing list.

---

## 28. Real Data Quality Observations

The initial five-record experiment
revealed several data quality conditions.

### Observed Results

| Metric | Result |
|--------|--------|
| Total records | 5 |
| Selected fields per constructed dictionary | 6 |
| Missing ZIP code | 1 |
| Unspecified borough | 1 |
| Open records | 1 |
| In Progress records | 4 |
| Closed records | 0 |

These measurements apply only to the
five records retrieved during the exercise.

They should not be interpreted as statistics
for the entire NYC 311 dataset.

### Missing Values

One extracted record contained:

```python
"incident_zip": None
```

Another observed value was:

```python
"borough": "Unspecified"
```

These values are different.

| Value | Python Type | Interpretation |
|-------|-------------|----------------|
| None | NoneType | Missing or null value |
| "Unspecified" | str | Explicit unspecified category |
| "" | str | Empty string |

Data quality rules must distinguish
between these conditions when necessary.

---

## 29. Missing Fields vs Null Values

Consider two JSON objects.

### Missing Field

```json
{
    "unique_key": "101"
}
```

### Explicit Null

```json
{
    "unique_key": "101",
    "closed_date": null
}
```

These objects are structurally different.

Python dictionary access using get()
returns None for both cases by default.

```python
record.get("closed_date")
```

To distinguish between them, check
whether the key exists.

```python
if "closed_date" in record:

    print("Field exists.")

else:

    print("Field is absent.")
```

The initial extraction exercise constructed
a consistent dictionary containing all
six selected fields.

The final ingestion pipeline instead
preserves the selected API response
records without normalizing absent fields.

Schema normalization can be performed
during a later transformation stage.

---

## 30. Client-Side vs Server-Side Field Selection

Two approaches were compared during
the project.

### Client-Side Field Selection

```text
API Server
    |
    | All available fields
    v
Python Application
    |
    | Select required fields
    v
Smaller Dataset
```

The client receives the original records
and removes unnecessary fields afterward.

### Server-Side Field Selection

```text
API Server
    |
    | Select required fields
    |
    | Return selected fields
    v
Python Application
```

The client requests only the fields
required by the pipeline.

Server-side field selection may reduce:

- Response body size
- Network transfer requirements
- Client memory usage
- JSON parsing workload
- Unnecessary data processing

The exact benefit depends on the
API implementation and data characteristics.

---

## 31. Projection Pushdown

Projection means selecting required
columns or fields.

Pushdown means delegating a supported
operation to the data source.

Projection pushdown moves column selection
closer to the data source.

In the Socrata API, the following parameter
provides server-side field selection:

```python
params = {
    "$select": "unique_key,borough,status"
}
```

Equivalent SQL concept:

```sql
SELECT unique_key,
       borough,
       status
FROM nyc_311;
```

### Projection vs Predicate Pushdown

| Technique | Purpose | Socrata Parameter |
|-----------|---------|-------------------|
| Projection Pushdown | Select required fields | $select |
| Predicate Pushdown | Filter required records | $where |

These concepts are also important in
database systems, query engines, and
columnar data processing.

---

## 32. Field Selection Experiment

The optimization experiment was implemented
in the following file:

```text
field_selection_test.py
```

### Experiment Objective

Compare the decoded response body size
when requesting all fields and when
requesting only six required fields.

Both requests use:

- The same API endpoint
- A limit of 100 records
- The same record ordering
- The same timeout configuration

The experiment additionally compares
the returned record identifiers.

### Complete Experiment Code

```python
import requests

url = "https://data.cityofnewyork.us/resource/erm2-nwe9.json"


# Request all fields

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


# Request selected fields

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


# Compare record identifiers

full_ids = [
    record["unique_key"]
    for record in full_data
]

selected_ids = [
    record["unique_key"]
    for record in selected_data
]

print("Same record IDs:", full_ids == selected_ids)


# Calculate response size reduction

saved_bytes = full_size - selected_size

reduction_percentage = (
    saved_bytes / full_size
) * 100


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
```

The experiment assumes that the successful
full response has a nonzero body size.

---

## 33. List Comprehensions

The optimization experiment uses
list comprehensions to extract record IDs.

```python
full_ids = [
    record["unique_key"]
    for record in full_data
]
```

Equivalent loop implementation:

```python
full_ids = []

for record in full_data:

    full_ids.append(record["unique_key"])
```

List comprehensions provide a concise
way to construct lists from iterable objects.

The comparison:

```python
full_ids == selected_ids
```

checks whether both lists contain
equal values in the same order.

Matching IDs make the response size
comparison more meaningful.

However, matching identifiers do not
guarantee that every other field value
remained unchanged between requests.

---

## 34. Measuring Response Body Size

The response body size was measured using:

```python
full_size = len(full_response.content)

selected_size = len(selected_response.content)
```

Because response.content returns bytes,
len() reports the number of bytes.

The saved amount was calculated using:

```python
saved_bytes = full_size - selected_size
```

The percentage reduction was calculated:

```python
reduction_percentage = (
    saved_bytes / full_size
) * 100
```

Formula:

```text
Size Reduction (%) =
    (Original Size - Optimized Size)
    / Original Size
    * 100
```

The measurements represent decoded
response body sizes.

They do not directly measure:

- Compressed network traffic
- HTTP header sizes
- TLS overhead
- Total network utilization
- Execution time
- CPU usage
- Peak memory usage

These metrics would require additional
measurement techniques.

---

## 35. Observed Optimization Results

The experiment was executed against
the real NYC 311 API.

### Actual Terminal Output

```text
Same record IDs: True

--- CLIENT-SIDE ---
Records: 100
Response size: 116298 bytes

--- SERVER-SIDE ---
Records: 100
Response size: 14457 bytes

--- OPTIMIZATION RESULTS ---
Saved bytes: 101841
Size reduction: 87.57%
```

### Results Summary

| Metric | Observed Result |
|--------|-----------------|
| Full response records | 100 |
| Selected response records | 100 |
| Matching record IDs | True |
| Full response body size | 116298 bytes |
| Selected response body size | 14457 bytes |
| Saved bytes | 101841 bytes |
| Response body reduction | 87.57% |

### Interpretation

Server-side field selection reduced
the decoded response body size by
approximately 87.57% in this experiment.

The selected-field response was
approximately 8.04 times smaller
than the full response.

The result demonstrates the practical
benefit of avoiding unnecessary data
retrieval when the source supports
field selection.

The measured percentage is specific
to this sample and is not guaranteed
for every dataset or request.

---

## 36. Estimated Impact at Larger Scale

The observed measurements can be used
to illustrate potential effects at
larger record counts.

Assuming the same average response
body size per record:

| Record Count | All Fields | Selected Fields |
|--------------|------------|-----------------|
| 100 | 116.30 KB | 14.46 KB |
| 10,000 | 11.63 MB | 1.45 MB |
| 100,000 | 116.30 MB | 14.46 MB |
| 1,000,000 | 1.16 GB | 144.57 MB |

The table uses decimal storage units.

These are linear estimates based on
the observed 100-record experiment.

They are not measurements from actual
large-scale ingestion tests.

Real results may vary because of:

- Record length differences
- Missing fields
- Changing source data
- JSON serialization overhead
- Response compression
- Pagination behavior

---

## 37. F-Strings and Numeric Formatting

The experiment uses formatted string
literals to display results.

```python
print(f"Records: {len(full_data)}")
```

F-string means formatted string literal.

Expressions enclosed in curly braces
are evaluated and inserted into the string.

### Floating-Point Formatting

```python
print(
    f"Size reduction: {reduction_percentage:.2f}%"
)
```

The format specifier .2f displays
the value using fixed-point notation
with two digits after the decimal point.

Example:

```python
value = 87.5698

print(f"{value:.2f}")
```

Output:

```text
87.57
```

Formatting changes the displayed
representation of the value rather
than permanently modifying the
original variable.

---

## 38. Configuration-Driven API Requests

The initial experiments used hardcoded
configuration values.

Example:

```python
response = requests.get(
    url,
    params={"$limit": 5},
    timeout=30
)
```

The ingestion program later retrieves
configuration from environment variables.

Example .env file:

```dotenv
PROJECT_NAME="NYC 311 API Ingestion"
API_URL=https://data.cityofnewyork.us/resource/erm2-nwe9.json
API_LIMIT=100
API_TIMEOUT=30
```

Python implementation:

```python
import os
import requests

from dotenv import load_dotenv

load_dotenv()

api_url = os.getenv("API_URL")

api_limit = int(
    os.getenv("API_LIMIT", "100")
)

api_timeout = int(
    os.getenv("API_TIMEOUT", "30")
)

params = {
    "$limit": api_limit,
    "$select": "unique_key,borough,status,created_date,incident_zip,closed_date",
    "$order": "unique_key DESC"
}

response = requests.get(
    api_url,
    params=params,
    timeout=api_timeout
)

response.raise_for_status()

data = response.json()
```

This approach separates request
configuration from ingestion logic.

The completed ingestion program extends
this configuration with pagination
and retry settings.

---

## 39. Configuration Validation

External configuration should be
validated before sending API requests.

```python
if not api_url:

    raise ValueError("API_URL is required.")

if api_limit <= 0:

    raise ValueError("API_LIMIT must be positive.")

if api_timeout <= 0:

    raise ValueError("API_TIMEOUT must be positive.")
```

Invalid numeric strings can also raise
ValueError during integer conversion.

The current pipeline validates required
values and basic numeric constraints.

It does not implement comprehensive
URL validation or a centralized
configuration class.

Those improvements can be introduced
during modular application development.

---

## 40. Basic Response Validation

A successful JSON parse does not
guarantee the expected structure.

The ingestion program checks whether
the returned object is a list.

```python
if not isinstance(data, list):

    raise ValueError("Expected a list of records.")
```

### Understanding isinstance()

```python
isinstance(data, list)
```

isinstance() is a Python built-in function.

It checks whether an object is an
instance of a specified type or class.

The result is a Boolean value:

```text
True or False
```

Additional validation may include:

```python
for record in data:

    if not isinstance(record, dict):

        raise ValueError("Expected a dictionary.")

    if not record.get("unique_key"):

        raise ValueError("Missing unique key.")
```

The final output verification script
checks dictionary structure and required
unique_key and created_date values.

Comprehensive record schema validation
inside the ingestion stage remains
a potential improvement.

---

## 41. Timeout Configuration

Network operations may fail or take
longer than expected.

The requests package accepts a
timeout argument.

```python
response = requests.get(
    url,
    timeout=30
)
```

Separate timeout values can also be used:

```python
response = requests.get(
    url,
    timeout=(5, 30)
)
```

The tuple represents:

- Connection timeout: 5 seconds
- Read timeout: 30 seconds

A timeout is not necessarily a maximum
total execution duration for the request.

The completed ingestion pipeline uses
an externally configured timeout value.

---

## 42. Requests Exception Classes

The requests package provides exception
classes for different failures.

| Exception | Purpose |
|-----------|---------|
| Timeout | Network timeout |
| ConnectionError | Connection-related failure |
| HTTPError | Unsuccessful HTTP status check |
| JSONDecodeError | Invalid JSON content |
| MissingSchema | URL scheme is missing |
| SSLError | TLS or SSL-related failure |
| RequestException | General requests exception base class |

The specialized exceptions derive
directly or indirectly from RequestException.

This is an example of inheritance
in Object-Oriented Programming.

Specific exception handlers should
normally appear before broader handlers.

---

## 43. Exception Handling Example

```python
try:

    response = requests.get(
        url,
        params=params,
        timeout=30
    )

    response.raise_for_status()

    data = response.json()

except requests.exceptions.Timeout:

    print("API request timed out.")
    raise

except requests.exceptions.ConnectionError:

    print("Connection failed.")
    raise

except requests.exceptions.HTTPError:

    print("HTTP error occurred.")
    raise

except requests.exceptions.JSONDecodeError:

    print("Invalid JSON response.")
    raise

except requests.exceptions.RequestException:

    print("Unexpected request error.")
    raise
```

### Important Concepts

| Expression | Meaning |
|------------|---------|
| try | Execute code that may raise an exception |
| except | Handle a matching exception |
| raise | Raise or re-raise an exception |
| RequestException | General requests-related exception class |

The bare raise statement re-raises
the currently handled exception.

This prevents failed ingestion operations
from being reported as successful.

The completed pipeline also distinguishes
non-retryable errors from retryable errors.

---

## 44. Logging API Operations

The logging module provides structured
application event reporting.

```python
import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s"
)
```

Example:

```python
logging.info("API request started.")

logging.warning("Retryable HTTP error.")

logging.error("API request failed.")
```

### Useful Ingestion Log Information

- Pipeline start time
- Requested record count
- Pagination progress
- HTTP failure information
- Retry attempts
- Received record count
- Duplicate ID count
- Output file path
- Output file size

The current project primarily writes
log messages to the terminal.

Production applications may additionally
use persistent or centralized logging.

Credentials and sensitive information
should not be included in logs.

---

## 45. Observed Configuration Integration Test

The ingestion program was tested
with the following configuration:

```text
API_LIMIT=100
API_TIMEOUT=30
```

Observed execution results:

```text
Status code: 200
Records received: 100
Response size: 13965 bytes
API ingestion completed successfully.
```

This demonstrated successful integration
of external configuration, HTTP requests,
JSON parsing, and logging.

The response size differed from the
earlier optimization experiment because
the requests were performed at different
times against a live data source.

---

## 46. Observed Invalid URL Test

A temporary environment override was
used to test invalid configuration.

```bash
API_URL=invalid-url python3 ingestion.py
```

Observed error:

```text
ERROR | Unexpected request error.
```

Exception:

```text
requests.exceptions.MissingSchema
```

The invalid address did not contain
a valid URL scheme such as https://.

The requests package failed while
preparing the request.

The exit code was inspected:

```bash
echo $?
```

Observed result:

```text
1
```

This verified that the application
reported the failed execution through
a nonzero process exit code.

In the later retry-enabled implementation,
the same error was correctly classified
as non-retryable.

---

## 47. Project Files

The API ingestion lab contains
several Python programs.

```text
nyc-311-api-ingestion/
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

| File | Responsibility |
|------|----------------|
| config_test.py | Environment configuration experiments |
| api_test.py | HTTP response exploration and field extraction |
| field_selection_test.py | Client-side vs server-side optimization experiment |
| ingestion.py | Automated API ingestion pipeline |
| verify_output.py | Output data integrity verification |
| requirements.txt | Python dependency specification |
| .env | Local runtime configuration |
| .env.example | Shareable configuration template |
| .gitignore | Version control exclusion rules |
| README.md | Project documentation |

The raw data file and the local
virtual environment are excluded
from version control.

---

## 48. API Ingestion Architecture

```text
Environment Configuration
            |
            v
Configuration Validation
            |
            v
Prepare API URL
            |
            v
Prepare Query Parameters
            |
            v
Prepare HTTP Headers
            |
            v
Send HTTP GET Request
            |
            v
Receive Response Object
            |
            v
Check HTTP Status
            |
            v
Parse JSON Content
            |
            v
Validate Response Structure
            |
            v
Collect Records
            |
            v
Data Quality Checks
            |
            v
JSONL Storage
```

This architecture combines previously
learned Python programming concepts
with practical API communication.

Pagination, retry mechanisms, rate-limit
handling, and reliable file storage extend
this basic ingestion architecture.

---

## 49. Current Implementation Limitations

The project is an educational ingestion
pipeline rather than a production-ready
distributed data platform.

Current limitations include:

- Records are accumulated in memory.
- A live API does not provide a guaranteed
  consistent snapshot across requests.
- Duplicate detection does not prove that
  no source records were skipped.
- Missing optional fields are not normalized
  in the final raw output.
- Freshness-related response headers are
  observed but not enforced.
- The optimization experiment does not
  measure total network traffic.
- Persistent HTTP sessions are not used.
- Automated unit and integration tests
  have not yet been implemented.
- Full schema validation remains a future
  improvement.

These limitations provide opportunities
for future modularization, testing,
streaming, and pipeline reliability work.

---

## 50. Common Mistakes

### Assuming requests.get() Returns JSON Directly

Incorrect:

```python
data = requests.get(url)
```

The returned value is a Response object.

Use:

```python
response = requests.get(url, timeout=30)

response.raise_for_status()

data = response.json()
```

### Confusing Text with Parsed JSON

```python
response.text
```

returns a string.

```python
response.json()
```

returns parsed Python data structures.

### Forgetting HTTP Error Checking

Use:

```python
response.raise_for_status()
```

before processing successful response data.

### Forgetting Timeout Configuration

Specify appropriate timeouts for
network operations.

### Accessing Missing Dictionary Keys

Optional fields may require get().

Required fields should be validated
explicitly.

### Accessing an Empty List

The following expression assumes that
at least one record exists:

```python
data[0]
```

Check the list before accessing
its first element.

### Retrieving Unnecessary Fields

Use server-side field selection when
supported and appropriate.

### Misinterpreting Performance Measurements

Decoded response body size is not
equivalent to total network traffic.

### Treating Successful JSON Parsing as Schema Validation

Valid JSON may still contain an
unexpected structure or invalid values.

Validate application-level requirements
separately.

---

## 51. Technical Terminology

| Term | Definition |
|------|------------|
| Ingestion | Bringing data into a processing or storage system |
| Extraction | Retrieving required information |
| Response Object | Python object representing an HTTP response |
| Class | Definition of object structure and behavior |
| Instance | Object created from a class |
| Attribute | Named information associated with an object |
| Property | Managed attribute access interface |
| Method | Behavior associated with an object's class |
| Function | Callable operation |
| Keyword Argument | Argument supplied using a parameter name |
| Dictionary | Mapping of keys to values |
| CaseInsensitiveDict | Dictionary-like structure with case-insensitive keys |
| Bytes | Binary data representation |
| String | Text data representation |
| Decoding | Converting encoded data into another representation |
| Parsing | Interpreting structured content |
| Slicing | Selecting a portion of a sequence |
| Field Selection | Selecting required data fields |
| Projection | Selection of columns or fields |
| Predicate | Condition used to filter records |
| Pushdown | Delegation of supported operations to the data source |
| Payload | Data content carried through communication |
| Optimization | Improving resource efficiency |
| Missing Value | Unavailable or absent information |
| Schema | Expected data structure |
| Validation | Checking defined requirements |
| Exception | Object representing an exceptional condition |
| Traceback | Information about the execution path associated with an exception |
| Exit Code | Process execution status reported to the operating system |
| Logging | Recording application events |
| Configuration | Settings controlling application behavior |

---

## 52. Reference Documentation

### Python Requests

https://requests.readthedocs.io/

### Python JSON Module

https://docs.python.org/3/library/json.html

### Python Built-in Functions

https://docs.python.org/3/library/functions.html

### Socrata Developer Documentation

https://dev.socrata.com/

### Socrata SELECT Documentation

https://dev.socrata.com/docs/queries/select

### NYC 311 Data Source

https://data.cityofnewyork.us/d/erm2-nwe9

---

## 53. Key Takeaways

- Python requests provides an interface for
  HTTP communication.
- requests.get() returns a Response object.
- Query parameters and headers can be represented
  using Python dictionaries.
- Keyword argument names and variable names
  have different responsibilities.
- Response attributes provide HTTP metadata.
- Response methods perform operations such as
  JSON parsing and HTTP error checking.
- response.content represents bytes.
- response.text represents decoded text.
- response.json() returns parsed Python data.
- JSON arrays commonly become Python lists.
- JSON objects become Python dictionaries.
- Missing fields require careful handling.
- Required data fields should be validated.
- Client-side field selection creates a smaller
  dataset after retrieval.
- Server-side field selection avoids retrieving
  unnecessary fields when supported.
- Projection pushdown can significantly reduce
  response body size.
- The real optimization experiment achieved
  an observed 87.57% response body size reduction.
- Configuration should be managed independently
  from ingestion logic.
- Network failures should be handled explicitly.
- Successful HTTP communication does not
  guarantee valid or complete data.
- Logging improves pipeline observability.
- Failed executions should report failure
  rather than silently continue.

---

## Learning Outcome

Implemented practical Python API ingestion
using a real public data source.

Successfully communicated with the NYC 311
API using the requests package.

Inspected Response objects, HTTP status
codes, response headers, bytes, decoded
text, and parsed JSON content.

Applied Python lists, dictionaries, loops,
list comprehensions, built-in functions,
attributes, properties, and methods to
real-world data extraction.

Compared client-side and server-side
field selection using a controlled
100-record experiment.

Observed an 87.57% reduction in decoded
response body size while retrieving
matching record identifiers.

Integrated external configuration,
basic response validation, exception
handling, and logging into the
API ingestion program.

Established the foundation for paginated,
retry-enabled, and reliable automated
data ingestion pipelines.