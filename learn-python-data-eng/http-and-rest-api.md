# HTTP, REST APIs and Web Communication

## 1. Overview

Application Programming Interfaces are important data
sources in modern Data Engineering.

Data pipelines frequently communicate with external
systems to retrieve, transfer, and process information.

Examples of API-based data sources include:

- Government open data platforms
- Financial data providers
- Weather services
- E-commerce platforms
- Cloud services
- Social media platforms
- Internal business applications

Understanding HTTP communication and API architecture
helps Data Engineers build reliable, efficient, and
maintainable ingestion pipelines.

This document covers the foundations of HTTP and REST
APIs using the NYC 311 Open Data project.

---

## 2. Client-Server Architecture

Client-server architecture is a communication model
in which a client sends requests and a server
processes those requests and returns responses.

### Client

A client is an application that initiates a request.

Examples:

- Web browser
- Python program
- Mobile application
- Command-line application
- Data ingestion pipeline

### Server

A server receives requests, processes them, and
returns responses.

A server may communicate with databases, file storage,
or other services to obtain the requested information.

### Communication Model

```text
Client
   |
   | Request
   v
Server
   |
   v
Data Source
   |
   v
Server
   |
   | Response
   v
Client
```

In the NYC 311 project:

| Component | Implementation |
|-----------|----------------|
| Client | Python ingestion program |
| Server | NYC Open Data API service |
| Data source | NYC 311 service request dataset |
| Communication protocol | HTTPS |
| Response format | JSON |

The client does not need direct access to the
underlying database.

The API provides an interface through which the
client can request available information.

---

## 3. HTTP

HTTP stands for Hypertext Transfer Protocol.

HTTP is an application-layer communication protocol
used to exchange requests and responses between
clients and servers.

A protocol defines rules that communicating systems
follow when exchanging information.

### Basic HTTP Communication

```text
Client
   |
   | HTTP Request
   v
Server
   |
   | HTTP Response
   v
Client
```

HTTP communication includes:

- Request methods
- Resource addresses
- Request headers
- Optional request bodies
- Response status codes
- Response headers
- Response bodies

HTTP is commonly used to transfer HTML, JSON,
images, files, and other types of content.

---

## 4. HTTPS

HTTPS stands for Hypertext Transfer Protocol Secure.

HTTPS uses TLS to protect HTTP communication.

TLS stands for Transport Layer Security.

TLS provides important security properties:

- Encryption in transit
- Server authentication
- Protection against unauthorized modification
  of transmitted information

### HTTP vs HTTPS

| HTTP | HTTPS |
|------|-------|
| Unencrypted HTTP communication | HTTP protected by TLS |
| Default port 80 | Default port 443 |
| Uses http:// | Uses https:// |

Example:

```text
http://example.com
```

```text
https://example.com
```

HTTPS is particularly important when transmitting:

- Passwords
- API keys
- Access tokens
- Personal information
- Business data

HTTPS protects information during transmission.

It does not prevent applications from accidentally
exposing sensitive information through source code,
logs, or insecure storage.

---

## 5. Application Programming Interface

API stands for Application Programming Interface.

An API defines how software components can interact
with one another through a documented interface.

An API may define:

- Available operations
- Accepted parameters
- Input formats
- Output formats
- Authentication requirements
- Error behavior

Not every API communicates over a network.

For example:

```python
import os

os.getenv("API_LIMIT")
```

The os module exposes a programming interface
that Python applications can use.

A Web API provides an interface that can be
accessed through web communication technologies.

### API Communication

```text
Python Client
      |
      | Request
      v
Web API
      |
      v
Server-side Application
      |
      v
Data Source
```

The API allows applications to access supported
operations without requiring knowledge of the
server's internal implementation.

---

## 6. REST

REST stands for Representational State Transfer.

REST is an architectural style for designing
distributed networked systems.

REST is not a programming language, communication
protocol, or data format.

REST-based APIs commonly use HTTP to provide
access to resources.

### Important REST Concepts

| Concept | Meaning |
|---------|---------|
| Resource | Information or entity that can be accessed |
| Representation | A representation of a resource |
| Endpoint | API access point |
| Statelessness | Each request contains the information needed to process it |
| Uniform Interface | Consistent interaction between components |
| Cacheability | Responses may define whether they can be cached |

REST also describes client-server separation,
layered systems, and optional code-on-demand.

### Resources

A resource represents information or an entity.

Examples:

```text
/users
/books
/orders
/products
```

A specific resource may be identified using an ID.

```text
/books/5
```

### Representations

A resource can be represented in different formats.

Examples include:

- JSON
- XML
- HTML
- CSV

JSON is commonly used in modern Web APIs.

However, REST does not require JSON.

### Statelessness

A stateless request contains the information
necessary for the server to understand and
process that request.

The server does not need to rely on stored client
session context from previous requests.

Statelessness does not mean that a server cannot
store data in a database.

---

## 7. API vs REST API vs HTTP

These concepts are related but different.

| Concept | Responsibility |
|---------|----------------|
| API | Defines how software components interact |
| Web API | Provides an interface accessible through web technologies |
| REST | Defines architectural principles |
| HTTP | Defines communication rules for requests and responses |
| HTTPS | Protects HTTP communication using TLS |
| JSON | Represents structured information |

A REST API is an API designed according to
REST architectural principles.

Not every API is a REST API.

Not every HTTP API necessarily satisfies all
REST constraints.

Other Web API approaches include GraphQL and SOAP.

### Relationship

```text
API
 |
 |--- Local Programming Interfaces
 |
 |--- Web APIs
         |
         |--- REST-based APIs
         |--- GraphQL APIs
         |--- SOAP Web Services
         |--- Other API Designs
```

---

## 8. URL

URL stands for Uniform Resource Locator.

A URL identifies the location of a resource
and describes how it can be accessed.

Example from the NYC 311 project:

```text
https://data.cityofnewyork.us/resource/erm2-nwe9.json?$limit=5
```

### URL Structure

```text
https://data.cityofnewyork.us/resource/erm2-nwe9.json?$limit=5
   |              |                     |                |
 Scheme          Host                  Path           Query
```

### Component Breakdown

| Component | Value | Purpose |
|-----------|-------|---------|
| Scheme | https | Indicates the access scheme |
| Host | data.cityofnewyork.us | Identifies the host |
| Path | /resource/erm2-nwe9.json | Identifies the resource path |
| Query string | $limit=5 | Provides additional request parameters |

The question mark separates the path from
the query string.

A URL may also contain an explicit port
or a fragment identifier.

Example:

```text
https://example.com:443/products?id=5
```

The host is only one component of the URL.

The complete URL is not limited to the
domain name.

---

## 9. Endpoint

An endpoint is an API access point through which
a supported operation or resource can be accessed.

Example endpoints:

```text
/books
/users
/orders
```

An API operation is commonly identified using
an HTTP method and a resource path.

```text
GET /books
POST /books
GET /books/5
DELETE /books/5
```

The same path may support different operations
depending on the HTTP method.

### NYC 311 API Endpoint

```text
https://data.cityofnewyork.us/resource/erm2-nwe9.json
```

| Component | Meaning |
|-----------|---------|
| https | Secure communication scheme |
| data.cityofnewyork.us | Host |
| /resource/ | Part of the API resource path |
| erm2-nwe9 | NYC 311 dataset identifier |
| .json | JSON response format in this API |

The dataset identifier is specific to the
NYC Open Data platform.

---

## 10. HTTP Methods

HTTP methods indicate the intended action
of a request.

### Common HTTP Methods

| Method | General Purpose |
|--------|-----------------|
| GET | Retrieve a resource representation |
| POST | Submit data for processing |
| PUT | Create or replace a target resource |
| PATCH | Apply partial modifications |
| DELETE | Request resource removal |

The exact behavior of an operation depends
on the API implementation.

### GET

GET is used to retrieve information.

```http
GET /books
```

In the NYC 311 project, GET requests are used
to retrieve service request records.

### POST

POST submits information to a resource.

It is commonly used to create new records
or initiate server-side operations.

```http
POST /books
```

### PUT

PUT commonly creates or replaces the state
of a target resource.

```http
PUT /books/5
```

### PATCH

PATCH applies partial modifications to a resource.

```http
PATCH /books/5
```

### DELETE

DELETE requests removal of a target resource.

```http
DELETE /books/5
```

The NYC 311 ingestion pipeline uses GET requests
because its purpose is to retrieve public data,
not modify the source system.

---

## 11. CRUD Operations

CRUD stands for:

- Create
- Read
- Update
- Delete

CRUD describes common operations performed
on stored information.

### CRUD and HTTP Methods

| CRUD Operation | Common HTTP Method |
|----------------|--------------------|
| Create | POST |
| Read | GET |
| Update | PUT or PATCH |
| Delete | DELETE |

This mapping is a common API design convention.

It is not a mandatory one-to-one relationship
for every API.

---

## 12. PUT vs PATCH

Consider the following resource representation:

```json
{
    "id": 5,
    "name": "Data Engineering",
    "price": 500,
    "stock": 20
}
```

Suppose the price must be changed to 600.

### PUT Example

```http
PUT /books/5
Content-Type: application/json
```

```json
{
    "id": 5,
    "name": "Data Engineering",
    "price": 600,
    "stock": 20
}
```

### PATCH Example

```http
PATCH /books/5
Content-Type: application/json
```

```json
{
    "price": 600
}
```

The PUT example provides a complete representation.

The PATCH example provides a partial modification.

The exact PATCH document format depends on the
API's supported patch format and implementation.

---

## 13. Safe and Idempotent HTTP Methods

A safe HTTP method is intended for read-only
operations.

GET is a safe method.

An idempotent operation has the same intended
effect when performed repeatedly with the
same request.

| Method | Safe | Idempotent by HTTP semantics |
|--------|------|------------------------------|
| GET | Yes | Yes |
| POST | No | No |
| PUT | No | Yes |
| PATCH | No | Not guaranteed |
| DELETE | No | Yes |

Idempotency does not guarantee that repeated
requests return identical response bodies.

For example, repeated GET requests may return
different information when the source data changes.

This distinction is important when implementing
automatic retry mechanisms.

Retrying a POST request without an appropriate
idempotency mechanism may create duplicate
operations.

---

## 14. HTTP Request Structure

An HTTP request communicates an intended
operation to the server.

A simplified HTTP/1.1 request:

```http
GET /resource/erm2-nwe9.json?$limit=5 HTTP/1.1
Host: data.cityofnewyork.us
Accept: application/json
User-Agent: NYC311-Pipeline
```

### Main Components

| Component | Purpose |
|-----------|---------|
| Request line | Method, request target, and HTTP version |
| Headers | Additional request information |
| Body | Optional transmitted content |

The request line in the example contains:

```text
GET /resource/erm2-nwe9.json?$limit=5 HTTP/1.1
```

| Part | Meaning |
|------|---------|
| GET | HTTP method |
| /resource/erm2-nwe9.json | Resource path |
| ?$limit=5 | Query component |
| HTTP/1.1 | HTTP version |

These examples use the HTTP/1.1 textual format
for educational purposes.

Other HTTP versions represent messages differently
while preserving core HTTP semantics.

---

## 15. HTTP Response Structure

The server processes the request and returns
an HTTP response.

Simplified HTTP/1.1 example:

```http
HTTP/1.1 200 OK
Content-Type: application/json
```

```json
[
    {
        "unique_key": "71314476",
        "borough": "MANHATTAN",
        "status": "Open"
    }
]
```

### Main Components

| Component | Purpose |
|-----------|---------|
| Status line | Reports the request outcome |
| Response headers | Provide response metadata |
| Response body | Contains the returned content |

The status line:

```text
HTTP/1.1 200 OK
```

contains the HTTP version, status code,
and reason phrase in this example.

The response body contains the information
requested by the client.

---

## 16. Query Parameters

Query parameters provide additional information
through the query component of a URL.

They are commonly used for:

- Filtering
- Sorting
- Searching
- Pagination
- Field selection
- Limiting results

### Basic Syntax

```text
URL?key=value
```

Multiple parameters:

```text
URL?key1=value1&key2=value2
```

### Special Characters

| Character | Purpose |
|-----------|---------|
| ? | Introduces the query component |
| = | Separates a parameter name and value |
| & | Separates multiple parameters |

The parameter names supported by an API
are defined by that API.

They are not universal across all Web APIs.

---

## 17. Socrata Query Language

NYC Open Data uses the Socrata API platform.

SoQL stands for Socrata Query Language.

SoQL provides SQL-like capabilities for
requesting and filtering data.

### Common Socrata Query Parameters

| Parameter | Purpose |
|-----------|---------|
| $limit | Maximum number of returned records |
| $offset | Number of records to skip |
| $select | Select required fields |
| $where | Filter records |
| $order | Sort records |

The leading dollar sign is part of these
Socrata parameter names.

It is not a Python variable or a Bash
environment variable in this context.

When using these URLs in a Bash command,
appropriate quoting is necessary to prevent
unwanted shell variable expansion.

---

## 18. The $limit Parameter

The $limit parameter controls the maximum
number of records requested.

Example:

```text
https://data.cityofnewyork.us/resource/erm2-nwe9.json?$limit=5
```

SQL equivalent:

```sql
SELECT *
FROM nyc_311
LIMIT 5;
```

The response may contain fewer records if
fewer matching records are available.

The NYC 311 project initially used five
records for API exploration.

Later experiments used 100 records and
pagination with up to 1,000 records per request.

---

## 19. The $offset Parameter

The $offset parameter determines how many
records should be skipped before returning
results.

Example:

```text
$limit=1000&$offset=2000
```

The request skips the first 2,000 records
in the selected ordering and requests up
to 1,000 additional records.

### Pagination Example

| Page | Limit | Offset |
|------|-------|--------|
| 1 | 1000 | 0 |
| 2 | 1000 | 1000 |
| 3 | 1000 | 2000 |
| 4 | 1000 | 3000 |

Pagination allows large datasets to be
retrieved through multiple smaller requests.

A deterministic ordering should be used
when implementing offset-based pagination.

Changes in a live dataset may still cause
records to be skipped or returned more than once.

---

## 20. The $select Parameter

The $select parameter allows the client
to request specific data fields.

Example:

```text
$select=unique_key,borough,status
```

SQL equivalent:

```sql
SELECT unique_key,
       borough,
       status
FROM nyc_311;
```

This allows unnecessary fields to be excluded
before data is returned to the client.

The optimization is related to column
projection and projection pushdown.

### Final Project Field Selection

The NYC 311 ingestion pipeline requests:

```text
unique_key
borough
status
created_date
incident_zip
closed_date
```

Some fields may be absent from individual
records when their values are unavailable.

Requesting six fields does not necessarily
mean every returned JSON object contains
six keys.

---

## 21. The $where Parameter

The $where parameter filters records based
on specified conditions.

Example:

```text
$where=borough='BROOKLYN'
```

SQL equivalent:

```sql
SELECT *
FROM nyc_311
WHERE borough = 'BROOKLYN';
```

Filtering records at the source can reduce
the amount of unnecessary data returned
to the client.

This approach is related to predicate pushdown.

---

## 22. The $order Parameter

The $order parameter determines the
ordering of returned records.

### Ascending Order

ASC stands for Ascending.

```text
$order=created_date ASC
```

### Descending Order

DESC stands for Descending.

```text
$order=created_date DESC
```

SQL equivalent:

```sql
SELECT *
FROM nyc_311
ORDER BY created_date DESC;
```

The final ingestion pipeline uses:

```python
"$order": "unique_key DESC"
```

This provides a consistent ordering based
on record identifiers.

Because unique_key is represented as text
in this API, this ordering should not
automatically be interpreted as chronological
or numeric ordering.

Sorting alone does not guarantee a stable
snapshot of a changing dataset.

---

## 23. Combining Query Parameters

Multiple query parameters can be combined
within a single request.

Example:

```text
$limit=5
$select=unique_key,borough,status
$where=borough='BROOKLYN'
$order=created_date DESC
```

In Python, these parameters can be
represented using a dictionary.

```python
params = {
    "$limit": 5,
    "$select": "unique_key,borough,status",
    "$where": "borough='BROOKLYN'",
    "$order": "created_date DESC"
}
```

The requests library can convert this
dictionary into URL query parameters.

```python
response = requests.get(
    url,
    params=params,
    timeout=30
)
```

This avoids manually constructing complex
query strings.

---

## 24. URL Encoding

URL encoding represents certain characters
using percent-encoded values.

It is also called percent encoding.

### Examples

| Character | Percent-Encoded Value |
|-----------|-----------------------|
| Dollar sign ($) | %24 |
| Space | %20 |
| Apostrophe (') | %27 |
| Equals sign (=) | %3D |
| Ampersand (&) | %26 |

Characters are encoded when required by
their position and meaning within the URL.

In form-style query encoding, spaces may
also be represented using a plus sign.

### Observed Project Example

Original parameter:

```text
$limit=5
```

URL produced by requests:

```text
https://data.cityofnewyork.us/resource/erm2-nwe9.json?%24limit=5
```

The encoded dollar sign does not change
the intended parameter name.

The requests library performed this
encoding automatically.

---

## 25. HTTP Headers

HTTP headers provide metadata and additional
information about requests and responses.

Headers commonly consist of name-value pairs.

Example:

```http
Accept: application/json
User-Agent: NYC311-Pipeline
```

### Common Headers

| Header | Purpose |
|--------|---------|
| Host | Identifies the target host |
| Accept | Indicates acceptable response media types |
| Content-Type | Describes the media type of message content |
| Authorization | Carries authentication credentials |
| User-Agent | Identifies the requesting client |
| Content-Encoding | Describes applied content encoding |
| Content-Length | Indicates content length when applicable |
| Retry-After | Indicates a waiting period before a subsequent request |
| ETag | Provides a validator for a resource representation |
| Last-Modified | Indicates a reported modification time |

Some headers are generated automatically
by HTTP clients and servers.

Other headers can be supplied explicitly
by the application.

### Header Names

HTTP header field names are case-insensitive.

The following names refer to the same
header field:

```text
Content-Type
content-type
CONTENT-TYPE
```

---

## 26. Accept vs Content-Type

These headers have different responsibilities.

### Accept

```http
Accept: application/json
```

The client indicates that JSON is an
acceptable response format.

The server may use this information
when selecting a response representation.

### Content-Type

```http
Content-Type: application/json
```

This describes the media type of the
content carried by the HTTP message.

Content-Type can appear in a request
or a response.

### Comparison

| Header | Meaning |
|--------|---------|
| Accept | Which response formats can be accepted? |
| Content-Type | What format is the current message content? |

Example:

```http
POST /books
Content-Type: application/json
Accept: application/json
```

The client submits JSON content and
indicates that it accepts a JSON response.

---

## 27. Query Parameters vs Headers

Query parameters and headers serve
different purposes.

### Query Parameters

```text
$limit=5
$where=borough='BROOKLYN'
```

These parameters commonly describe
which data the client wants to retrieve.

They appear in the URL.

### Headers

```http
Accept: application/json
User-Agent: NYC311-Pipeline
```

These headers provide information about
the HTTP communication.

They are separate from the URL.

### Comparison

| Query Parameters | Headers |
|------------------|---------|
| Part of the URL | Part of the HTTP message metadata |
| Filtering and pagination | Content negotiation |
| Field selection | Client identification |
| Request customization | Authentication information |

Sensitive credentials should generally
not be placed in URLs when a supported
header-based alternative is available.

URLs may appear in browser history,
access logs, and monitoring systems.

Headers must also be handled carefully
to avoid credential exposure.

---

## 28. HTTP Body

The body contains information transmitted
within an HTTP message.

### Request Body

A request body may contain information
submitted to the server.

Example:

```http
POST /books
Content-Type: application/json
```

```json
{
    "name": "Data Engineering",
    "stock": 20
}
```

### Response Body

A response body contains information
returned by the server.

Example:

```json
[
    {
        "unique_key": "71314476",
        "status": "Open"
    }
]
```

### Request Body Usage

| HTTP Method | Typical Request Body Usage |
|-------------|----------------------------|
| GET | Generally not used |
| POST | Commonly used |
| PUT | Commonly used |
| PATCH | Commonly used |
| DELETE | Generally not used |

The NYC 311 ingestion pipeline uses
GET requests without a request body.

The server returns JSON records in
the response body.

---

## 29. HTTP Status Codes

An HTTP status code is a three-digit
number describing the result of an
HTTP request.

### Status Code Categories

| Category | Meaning |
|----------|---------|
| 1xx | Informational |
| 2xx | Successful |
| 3xx | Redirection |
| 4xx | Client error |
| 5xx | Server error |

The first digit identifies the
general response category.

### Common Status Codes

| Code | Name | Meaning |
|------|------|---------|
| 200 | OK | Request succeeded |
| 201 | Created | A resource was created |
| 204 | No Content | Successful response without content |
| 301 | Moved Permanently | Resource has permanently moved |
| 304 | Not Modified | Cached representation may be reused |
| 400 | Bad Request | Invalid request |
| 401 | Unauthorized | Valid authentication credentials are required |
| 403 | Forbidden | Server refuses the request |
| 404 | Not Found | Resource was not found |
| 429 | Too Many Requests | Request rate limit exceeded |
| 500 | Internal Server Error | Server encountered an error |
| 502 | Bad Gateway | Invalid upstream response |
| 503 | Service Unavailable | Service is temporarily unavailable |
| 504 | Gateway Timeout | Upstream response was not received in time |

---

## 30. Status Codes in Data Engineering

An ingestion pipeline should respond
appropriately to different HTTP results.

| Status Code | Typical Pipeline Behavior |
|-------------|---------------------------|
| 200 | Parse and validate the response |
| 204 | Handle the absence of response content |
| 400 | Inspect request parameters |
| 401 | Check authentication configuration |
| 403 | Check access permissions |
| 404 | Verify the endpoint |
| 429 | Respect retry instructions and request limits |
| 500 | Consider bounded retries |
| 502 | Consider bounded retries |
| 503 | Consider bounded retries |
| 504 | Consider bounded retries |

Not every failure should be retried.

A request containing an invalid URL
or invalid parameters should generally
be corrected rather than repeatedly
submitted.

Temporary network or server failures
may be appropriate for controlled retries,
particularly for safe GET operations.

### Important Principle

A successful HTTP status code does not
guarantee:

- Correct data
- Complete data
- Fresh data
- Expected schema
- Absence of duplicate records

The pipeline must validate its
application-level requirements separately.

---

## 31. Authentication and Authorization

Authentication and authorization describe
different security concepts.

### Authentication

Authentication verifies an identity.

It answers the question:

```text
Who are you?
```

Examples:

- Username and password
- Identity credentials
- Certificate-based authentication

### Authorization

Authorization determines which operations
an identity or credential is permitted
to perform.

It answers the question:

```text
What are you allowed to do?
```

Examples:

- Read permission
- Write permission
- Delete permission
- Administrative permission

Successful authentication does not
automatically grant access to every
resource.

### HTTP Relationship

| Status Code | Common Interpretation |
|-------------|-----------------------|
| 401 | Missing or invalid authentication credentials |
| 403 | Request is not permitted |

---

## 32. API Keys

An API key is a value used by an API
to identify an application, project,
or access holder.

API keys may support:

- Application identification
- Usage tracking
- Access control
- Request quotas
- Billing
- Service-specific permissions

An API key does not necessarily
authenticate an individual user.

Example configuration:

```dotenv
API_KEY=your_api_key_here
```

The value above is a placeholder,
not a real credential.

Different APIs require different
methods of transmitting API keys.

The API documentation should always
be consulted before sending credentials.

---

## 33. Tokens

A token is a digital value that may
identify an application, represent an
identity, or provide access permissions.

Tokens are often represented as strings.

Illustrative example:

```text
a8f2d91k7x42b6m9
```

Tokens may contain:

- Letters
- Numbers
- Special characters
- Encoded information

Some tokens are opaque identifiers.

Other token formats may contain
structured information.

Token properties depend on the
system that issues and validates them.

### Token Usage

```text
API Provider
     |
     | Issues Token
     v
Client Application
     |
     | Request + Token
     v
API Server
     |
     | Validates Token
     v
Authorized Operation
```

### Password vs API Key vs Access Token

| Credential | Common Purpose |
|------------|----------------|
| Password | Identity verification |
| API Key | Application or access-holder identification |
| Access Token | Representation of granted access |

Access tokens are often time-limited.

API keys may remain valid for longer
periods.

However, these properties vary across
different systems.

---

## 34. Bearer Tokens

A bearer token grants access based
on possession of the token.

Bearer means a holder or carrier.

Common HTTP header format:

```http
Authorization: Bearer your_access_token
```

### Components

| Component | Purpose |
|-----------|---------|
| Authorization | HTTP header name |
| Bearer | Authentication scheme |
| your_access_token | Token value |

A party that obtains a valid bearer
token may be able to use its associated
permissions.

Bearer tokens should therefore be
protected from unauthorized disclosure.

They should not be:

- Hardcoded into public source code
- Committed to Git repositories
- Printed in logs
- Included in shared screenshots
- Sent through insecure connections

---

## 35. Other API Access Mechanisms

APIs may use several access mechanisms.

| Mechanism | Description |
|-----------|-------------|
| Public access | Data may be accessed without credentials |
| API Key | Uses an application or access credential |
| Basic Authentication | Uses username and password credentials |
| Bearer Token | Uses a token that represents access |
| OAuth 2.0 | Framework for delegated authorization |

Basic Authentication uses an encoded
representation of credentials, not
encryption by itself.

HTTPS is necessary to protect those
credentials during transmission.

OAuth 2.0 is an authorization framework.

Authentication-related identity information
may be provided through additional
protocols such as OpenID Connect.

Advanced authentication and authorization
flows will be explored when required
by future Data Engineering projects.

---

## 36. Socrata Application Tokens

The Socrata platform supports application
tokens, also called App Tokens.

An application token can identify the
application making requests.

Example header:

```http
X-App-Token: your_application_token
```

An application token is different
from an OAuth bearer access token.

For the public NYC 311 dataset,
the completed ingestion exercises
did not require an application token.

Token-based requests may be useful
when higher request volumes require
application identification.

The applicable usage limits depend
on the API provider's policies.

### Optional Python Configuration

```python
import os

from dotenv import load_dotenv

load_dotenv()

headers = {
    "Accept": "application/json"
}

app_token = os.getenv("NYC_APP_TOKEN")

if app_token:
    headers["X-App-Token"] = app_token
```

This example demonstrates optional
token integration.

It was not necessary for the
completed NYC 311 ingestion pipeline.

---

## 37. Rate Limiting

Rate limiting controls how frequently
a client may interact with a service.

An API provider may impose limits
to manage resource consumption and
maintain service availability.

Rate limits may depend on:

- Application identity
- User account
- Access token
- IP address
- Subscription plan
- Time window

An exceeded rate limit may produce:

```http
HTTP/1.1 429 Too Many Requests
Retry-After: 10
```

The Retry-After header indicates
when a subsequent request may be
appropriate.

Its value may use:

- A number of seconds
- An HTTP date

### Rate Limiting vs Retry

| Concept | Purpose |
|---------|---------|
| Rate Limiting | Controls request frequency |
| Retry | Repeats a failed operation |
| Backoff | Adds waiting time between attempts |

Adding a fixed delay between requests
may reduce request frequency, but it
does not guarantee compliance with
all API rate-limit policies.

---

## 38. Timeout

A timeout limits how long an operation
waits for particular network activity.

Without explicit timeout configuration,
the requests library does not apply
a timeout by default.

### Connect Timeout

Limits the wait associated with
establishing a connection.

### Read Timeout

Limits the wait for incoming data
during a response.

Python example:

```python
response = requests.get(
    url,
    timeout=(5, 30)
)
```

The tuple represents:

```text
Connect timeout: 5 seconds
Read timeout: 30 seconds
```

The project uses:

```python
timeout=30
```

This configures both connection and
read timeout values.

It does not guarantee that the entire
request completes within 30 seconds.

Timeout handling is essential for
preventing pipelines from waiting
indefinitely for unresponsive services.

---

## 39. JSON as an API Response Format

JSON stands for JavaScript Object Notation.

JSON is a text-based format used to
represent structured data.

Although its syntax originated from
JavaScript, JSON is language-independent.

### JSON Object

```json
{
    "unique_key": "71314476",
    "borough": "MANHATTAN",
    "status": "Open"
}
```

### JSON Array

```json
[
    {
        "unique_key": "71314476",
        "borough": "MANHATTAN"
    },
    {
        "unique_key": "71304476",
        "borough": "Unspecified"
    }
]
```

### JSON and Python Type Mapping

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

A missing object property is different
from a property explicitly containing
the JSON null value.

This distinction is important during
schema validation and data cleaning.

---

## 40. Connecting HTTP Concepts to Python Requests

The requests package provides a
Python interface for HTTP communication.

```python
import requests

url = (
    "https://data.cityofnewyork.us/"
    "resource/erm2-nwe9.json"
)

params = {
    "$limit": 5
}

headers = {
    "Accept": "application/json",
    "User-Agent": "NYC311-Pipeline"
}

response = requests.get(
    url,
    params=params,
    headers=headers,
    timeout=30
)

response.raise_for_status()

data = response.json()
```

### Component Mapping

| Python Expression | HTTP Concept |
|-------------------|--------------|
| url | Resource address |
| requests.get() | HTTP GET operation |
| params | Query parameters |
| headers | Request headers |
| timeout | Network timeout configuration |
| response | HTTP response object |
| response.status_code | HTTP status code |
| response.headers | Response metadata |
| response.content | Response body as bytes |
| response.text | Decoded response text |
| response.json() | Parsed JSON content |

The variable names are selected by
the developer.

The keyword argument names used by
requests are defined by the library.

---

## 41. HTTP Error Handling

Receiving an HTTP response with a
4xx or 5xx status code does not
automatically cause requests.get()
to raise an HTTPError.

Example:

```python
response = requests.get(url, timeout=30)
```

An explicit status check can be
performed using:

```python
response.raise_for_status()
```

This method raises HTTPError for
4xx and 5xx HTTP responses.

Example:

```python
try:
    response = requests.get(url, timeout=30)

    response.raise_for_status()

    data = response.json()

except requests.exceptions.RequestException:
    print("API request failed.")
    raise
```

The final ingestion pipeline uses
more specific exception handling
and a bounded retry policy.

A successful status check does not
replace JSON parsing and data
validation.

---

## 42. Real NYC 311 API Exploration

### Data Source

NYC Open Data:

https://data.cityofnewyork.us/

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

### Initial Browser Request

The first API exploration was
performed through a web browser.

```text
https://data.cityofnewyork.us/resource/erm2-nwe9.json?$limit=5
```

The browser acted as the client
and submitted a GET request.

The server returned JSON records.

### Unexpected Query Parameter Error

During the initial browser experiment,
the following error was observed:

```json
{
    "error": true,
    "message": "Unrecognized arguments [utm_source]"
}
```

An additional query parameter was
present in the request URL.

The API did not recognize this
parameter.

After copying the clean URL directly
into the browser address bar, the
request succeeded.

The HTTP status code of the failed
browser request was not recorded.

This experiment demonstrated the
importance of using query parameters
supported by the target API.

---

## 43. Observed Python API Response

The first Python API request returned:

```text
<Response [200]>
<class 'requests.models.Response'>
200
https://data.cityofnewyork.us/resource/erm2-nwe9.json?%24limit=5
```

These results confirmed that:

- Python successfully communicated with the API.
- requests returned a Response object.
- The HTTP status code was 200.
- Query parameters were URL-encoded.
- The response was available for further processing.

### Observed Response Headers

The following headers were observed
during the project:

```http
Server: nginx
Content-Type: application/json;charset=utf-8
Content-Encoding: gzip
Transfer-Encoding: chunked
```

### Header Interpretation

| Header | Meaning |
|--------|---------|
| Server | Server software information |
| Content-Type | JSON content using UTF-8 |
| Content-Encoding | Gzip content compression |
| Transfer-Encoding | Chunked HTTP message transfer |

The requests library automatically
decodes supported gzip content when
accessing the response body normally.

The project also observed an API-specific
header:

```http
X-SODA2-Data-Out-Of-Date: true
```

This demonstrates why data freshness
should be considered independently
of HTTP request success.

The precise semantics of provider-specific
freshness indicators should be verified
against the provider documentation.

---

## 44. Server-Side Optimization Experiment

The project compared two approaches:

1. Requesting all fields from the API.
2. Requesting only six required fields.

Both requests returned 100 records.

The record identifiers matched in
the same order.

### Observed Results

| Metric | Result |
|--------|--------|
| Full response body | 116298 bytes |
| Selected-field response body | 14457 bytes |
| Saved bytes | 101841 bytes |
| Size reduction | 87.57% |
| Matching record IDs | True |

The reduction was calculated using:

```python
saved_bytes = full_size - selected_size

reduction_percentage = (
    saved_bytes / full_size
) * 100
```

The measurement used:

```python
len(response.content)
```

Therefore, it represents the size of
the decoded response body.

It does not directly measure compressed
network traffic, HTTP headers, or total
network overhead.

Matching record IDs also does not
guarantee that all field values remained
unchanged between the two requests.

This experiment demonstrated the
practical value of server-side
field selection.

---

## 45. Logging and API Security

Logging records application events
during execution.

Examples:

```python
import logging

logging.info("API request started.")

logging.warning("Retryable HTTP error.")

logging.error("API request failed.")
```

Logs can help investigate:

- Failed API requests
- Response status codes
- Timeout errors
- Retry attempts
- Pagination progress
- Data quality problems
- Pipeline execution results

However, credentials should not be
included in logs.

Unsafe example:

```python
logging.info(api_key)
```

Safer example:

```python
logging.info("API credential configured.")
```

Request URLs, headers, response bodies,
and exception tracebacks may contain
sensitive information.

Production logging should apply
appropriate filtering and redaction.

---

## 46. Data Engineering Communication Architecture

The following diagram summarizes the
HTTP-based ingestion architecture
implemented in the project.

```text
Local Configuration
       |
       | .env / Environment Variables
       v
Python Application
       |
       | HTTP Method
       | URL
       | Query Parameters
       | Headers
       | Timeout Configuration
       v
HTTPS Request
       |
       v
NYC 311 API
       |
       | Status Code
       | Response Headers
       | JSON Body
       v
Response Object
       |
       v
HTTP Error Checking
       |
       v
JSON Parsing
       |
       v
Data Validation
       |
       v
Pagination and Record Collection
       |
       v
JSONL Storage
```

This architecture combines HTTP
communication with configuration
management, exception handling,
logging, and data processing.

---

## 47. Common Mistakes

### Confusing HTTP with API

HTTP defines communication rules.

An API defines available software
interactions.

REST describes architectural principles.

### Confusing Host with URL

The host is only one component of
the complete URL.

### Assuming All APIs Support the Same Parameters

Parameters such as $limit and $select
are specific to the API implementation.

Always consult the API documentation.

### Confusing Accept with Content-Type

Accept indicates acceptable response
media types.

Content-Type describes message content.

### Treating Every Successful Response as Valid Data

HTTP 200 does not guarantee that the
returned data satisfies application
requirements.

Validate the response separately.

### Retrying Every Error

Configuration errors and invalid
requests should generally be corrected
rather than repeatedly submitted.

### Forgetting Timeout Configuration

An unresponsive network service may
cause a pipeline to wait indefinitely
without appropriate timeout settings.

### Confusing Authentication with Authorization

Authentication verifies identity.

Authorization determines permitted
operations.

### Exposing Tokens and API Keys

Do not commit or log real credentials.

Use appropriate external configuration
and secrets management.

### Assuming Missing JSON Fields Always Contain null

An API may omit missing fields entirely.

An absent property and a null-valued
property are different conditions.

---

## 48. Technical Terminology

| Term | Definition |
|------|------------|
| Client | Application that initiates a request |
| Server | System that processes requests |
| Protocol | Rules governing communication |
| HTTP | Hypertext Transfer Protocol |
| HTTPS | HTTP protected by TLS |
| TLS | Transport Layer Security |
| API | Application Programming Interface |
| REST | Representational State Transfer |
| Resource | Information or entity exposed through an interface |
| Representation | Format describing a resource |
| Stateless | Independent request processing without stored client session context |
| URL | Uniform Resource Locator |
| Scheme | Component describing the access scheme |
| Host | Component identifying the target host |
| Path | Component identifying a resource location |
| Endpoint | API access point |
| Method | Intended HTTP request action |
| CRUD | Create, Read, Update, Delete |
| Request | Message sent by a client |
| Response | Message returned by a server |
| Header | HTTP metadata field |
| Body | Content carried by an HTTP message |
| Payload | Data carried within communication |
| Query Parameter | Additional request value in a URL query |
| URL Encoding | Encoding characters for use in URLs |
| Status Code | Numeric HTTP response result |
| Authentication | Identity verification |
| Authorization | Permission management |
| API Key | Application or access credential |
| Token | Digital value representing identity or access |
| Bearer | Holder of a token |
| Rate Limit | Restriction on request frequency |
| Timeout | Configured network waiting limit |
| Retry | Repetition of a failed operation |
| Backoff | Waiting between retry attempts |
| Pagination | Retrieval of data in multiple pages |
| Offset | Number of records skipped |
| Projection | Selection of required data fields |
| Predicate | Condition used to filter records |
| Pushdown | Moving supported operations to the data source |
| JSON | JavaScript Object Notation |
| Parsing | Converting structured input into usable data structures |
| Metadata | Information describing other data |
| Idempotency | Same intended effect from repeated operations |

---

## 49. Reference Documentation

### HTTP Standards

RFC 9110 — HTTP Semantics:

https://www.rfc-editor.org/rfc/rfc9110

MDN HTTP Documentation:

https://developer.mozilla.org/en-US/docs/Web/HTTP

### Python Requests

Official Requests Documentation:

https://requests.readthedocs.io/

### Socrata API

Socrata Developer Portal:

https://dev.socrata.com/

SoQL SELECT:

https://dev.socrata.com/docs/queries/select

SoQL Pagination:

https://dev.socrata.com/docs/paging.html

Application Tokens:

https://dev.socrata.com/docs/app-tokens.html

### Project Data Source

NYC Open Data:

https://data.cityofnewyork.us/

NYC 311 Dataset:

https://data.cityofnewyork.us/d/erm2-nwe9

---

## 50. Key Takeaways

- APIs provide interfaces for software communication.
- HTTP defines request-response communication semantics.
- HTTPS protects HTTP communication using TLS.
- REST is an architectural style rather than a protocol.
- A URL contains multiple components, including its host,
  path, scheme, and optional query.
- HTTP methods describe intended operations.
- CRUD operations commonly map to HTTP methods.
- Query parameters customize supported API requests.
- HTTP headers provide communication metadata.
- Request and response bodies carry message content.
- Status codes describe HTTP-level outcomes.
- Successful HTTP communication does not guarantee
  valid, complete, or fresh data.
- Authentication and authorization have different roles.
- API keys and tokens must be protected appropriately.
- Timeouts and controlled retries improve reliability.
- Rate limiting helps manage request frequency.
- Server-side filtering and field selection can reduce
  unnecessary data transfer and processing.
- URL encoding is handled automatically by requests
  when parameters are supplied correctly.
- API documentation defines supported operations,
  parameters, authentication, and response behavior.

---

## Learning Outcome

Developed a practical understanding of HTTP,
HTTPS, REST APIs, client-server communication,
HTTP methods, URL structure, query parameters,
headers, response bodies, status codes,
authentication, authorization, and API tokens.

Applied these concepts to a real public API
provided by NYC Open Data.

Successfully submitted API requests through
both a web browser and a Python application.

Investigated real HTTP response metadata
and demonstrated server-side field selection,
achieving an observed 87.57% reduction in
decoded response body size.

Established the communication foundation
required to build reliable, configuration-driven
API ingestion pipelines.