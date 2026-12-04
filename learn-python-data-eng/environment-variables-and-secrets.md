# Environment Variables, Configuration and Secrets Management

## 1. Overview

Configuration management is an essential part of building
maintainable, secure, and flexible data pipelines.

A data pipeline may require several configuration values:

- API endpoints
- Database connection information
- API keys and access tokens
- Request timeouts
- Batch sizes
- Retry limits
- File paths
- Logging levels
- Deployment settings

Instead of embedding every configuration value directly
into the source code, applications can retrieve these
values from their execution environment.

This approach separates application logic from
application configuration.

---

## 2. Hardcoding vs External Configuration

Hardcoding means embedding fixed values directly into
the source code.

Example:

```python
api_url = "https://data.cityofnewyork.us/resource/erm2-nwe9.json"
api_limit = 1000
api_timeout = 30
```

Changing these values requires modifying the Python code.

An alternative approach is external configuration.

```dotenv
API_LIMIT=1000
API_TIMEOUT=30
```

The Python application reads these values from its
environment.

```python
import os

api_limit = int(os.getenv("API_LIMIT", "1000"))
api_timeout = int(os.getenv("API_TIMEOUT", "30"))
```

### Comparison

| Hardcoding | External Configuration |
|------------|------------------------|
| Values are embedded in source code | Values are managed externally |
| Changes may require code modification | Settings can change independently |
| Less flexible across environments | Supports different environments |
| Secrets may accidentally enter Git | Secrets can be separated from source code |

External configuration is particularly useful when
the same application runs in development, testing,
and production environments.

Not every constant needs to become an environment
variable. External configuration is most useful for
values that vary between environments or executions.

---

## 3. Environment Variables

An environment variable is a named value available
to a process through its execution environment.

Environment variables consist of name-value pairs.

```text
NAME=VALUE
```

Examples:

```bash
PROJECT_NAME="NYC 311 API Ingestion"
API_LIMIT=1000
API_TIMEOUT=30
```

Environment variable values are represented as strings.

Even a numeric-looking value such as `1000` is
received by Python as a string.

Environment variables are commonly used for:

- Application configuration
- Executable search paths
- Runtime settings
- Deployment configuration
- Database connection information
- API credentials

Environment variables are not inherently encrypted
or automatically secure.

---

## 4. Shell Variables vs Environment Variables

A shell variable exists within the current shell.

Example:

```bash
API_LIMIT=1000
```

The variable can be accessed within that shell.

```bash
echo "$API_LIMIT"
```

Output:

```text
1000
```

However, an ordinary shell variable is not automatically
available to child processes.

To make it available to subsequently launched child
processes, export it.

```bash
export API_LIMIT=1000
```

The variable is now part of the environment inherited
by newly created child processes.

```text
Bash Shell
    |
    |--- API_LIMIT=1000
    |
    |--- export API_LIMIT
    |
    v
Python Child Process
    |
    |--- API_LIMIT=1000
```

### Comparison

| Shell Variable | Exported Environment Variable |
|----------------|-------------------------------|
| Available in the current shell | Available in the shell and inherited by child processes |
| Not exported automatically | Marked for export |
| Useful for shell operations | Useful for application configuration |

---

## 5. The export Command

The `export` command is a Bash shell builtin.

It marks variables for export to child processes.

```bash
export PROJECT_NAME="NYC 311 API Ingestion"
export API_LIMIT=1000
export API_TIMEOUT=30
```

### Reading an Environment Variable

```bash
echo "$API_LIMIT"
```

Output:

```text
1000
```

### Command Breakdown

| Component | Meaning |
|-----------|---------|
| `export` | Marks a variable for inheritance by child processes |
| `API_LIMIT` | Variable name |
| `=` | Assignment operator |
| `1000` | Assigned value |
| `echo` | Writes text or expanded values to standard output |
| `$` | Introduces shell variable expansion |

The dollar sign is used when expanding the variable.

```bash
echo "$API_LIMIT"
```

Without expansion:

```bash
echo API_LIMIT
```

Output:

```text
API_LIMIT
```

The variable name itself is printed instead of its value.

Quoting the expanded value is a good habit because
it helps preserve whitespace and prevents unwanted
word splitting.

---

## 6. The unset Command

The `unset` command removes a variable from the
current shell.

```bash
unset API_LIMIT
```

Check the variable:

```bash
echo "$API_LIMIT"
```

If the variable is no longer defined, the command
normally produces an empty line.

Removing an environment variable from the current
shell does not modify a configuration file such as
`.env`.

It also does not modify the environments of processes
that were already launched.

---

## 7. Environment Variable Scope and Lifetime

Environment variables are associated with processes.

When a parent process launches a child process, the
child normally inherits a copy of the parent's
exported environment.

```text
Parent Bash Process
        |
        |--- Exported environment variables
        |
        v
Child Python Process
        |
        |--- Inherited environment variables
```

Changes made inside the child process do not
automatically modify the parent's environment.

Environment variables exported interactively in a
terminal are generally not permanent.

Closing the terminal and opening another terminal
does not guarantee that the same variables will
still exist.

Persistent shell configuration can be managed through
files such as `.bashrc`, depending on the shell setup.

For project-specific configuration, dedicated
configuration files are often more convenient.

---

## 8. Temporary Environment Variable Overrides

Bash allows environment variables to be supplied
to an individual command.

```bash
API_LIMIT=500 python3 ingestion.py
```

This makes `API_LIMIT=500` available to that Python
process without permanently changing the current
shell's variable.

Another example:

```bash
API_URL=invalid-url python3 ingestion.py
```

This technique was used during the NYC 311 pipeline
failure safety test.

It allowed the application to receive an invalid
API URL without modifying the actual `.env` file.

### Benefits

- Temporary configuration changes
- Failure testing
- Development experiments
- Configuration override testing
- Avoiding unnecessary file modifications

---

## 9. The Python os Module

The `os` module is part of the Python standard library.

It provides interfaces for interacting with the
operating system.

```python
import os
```

No additional pip installation is required.

The module provides functionality related to:

- Environment variables
- Filesystem operations
- Process information
- Operating system integration

For environment configuration, two important
interfaces are:

```python
os.getenv()
os.environ
```

---

## 10. Reading Environment Variables with os.getenv()

The `os.getenv()` function retrieves the value of
an environment variable.

```python
import os

project_name = os.getenv("PROJECT_NAME")

print(project_name)
```

### Terminology

`getenv` means "get environment variable".

| Component | Type |
|-----------|------|
| `os` | Standard library module |
| `getenv()` | Module function |
| `"PROJECT_NAME"` | Environment variable name |
| `project_name` | Python variable |
| `print()` | Built-in function |

The environment variable name and the Python
variable name do not need to be identical.

Example:

```python
limit = os.getenv("API_LIMIT")
```

The name `limit` is chosen by the developer.

The string `"API_LIMIT"` identifies the environment
variable being retrieved.

---

## 11. Default Values

If an environment variable does not exist,
`os.getenv()` returns `None` by default.

```python
api_limit = os.getenv("API_LIMIT")
```

A fallback value can also be supplied.

```python
api_limit = os.getenv("API_LIMIT", "1000")
```

If `API_LIMIT` exists, its value is returned.

If it does not exist, `"1000"` is returned.

### Important Behavior

A default value is used when the variable is absent.

It is not automatically used when the variable
contains an invalid or empty value.

For example:

```bash
export API_LIMIT=hello
```

```python
api_limit = os.getenv("API_LIMIT", "1000")

print(api_limit)
```

Output:

```text
hello
```

Configuration validation is therefore necessary.

---

## 12. Environment Variable Data Types

Environment variable values are strings.

```python
import os

api_limit = os.getenv("API_LIMIT", "1000")

print(api_limit)
print(type(api_limit))
```

Output:

```text
1000
<class 'str'>
```

To use the value as an integer:

```python
api_limit = int(os.getenv("API_LIMIT", "1000"))

print(type(api_limit))
```

Output:

```text
<class 'int'>
```

### Common Conversions

```python
api_limit = int(os.getenv("API_LIMIT", "1000"))

api_timeout = float(os.getenv("API_TIMEOUT", "30"))

project_name = os.getenv("PROJECT_NAME", "NYC 311")
```

Boolean configuration requires particular care.

```python
debug_enabled = (
    os.getenv("DEBUG", "false").lower() == "true"
)
```

Using `bool()` directly on a nonempty string does
not interpret the textual meaning of that string.

```python
bool("false")
```

Output:

```text
True
```

This happens because nonempty strings are truthy
in Python.

---

## 13. os.environ

`os.environ` provides a mapping-like interface to
the current Python process's environment.

```python
import os

print(os.environ["API_LIMIT"])
```

If the variable does not exist, accessing it using
square brackets raises `KeyError`.

A safer optional lookup is:

```python
os.environ.get("API_LIMIT")
```

### Comparison

| Expression | Missing Variable Behavior |
|------------|---------------------------|
| `os.environ["API_LIMIT"]` | Raises KeyError |
| `os.environ.get("API_LIMIT")` | Returns None |
| `os.getenv("API_LIMIT")` | Returns None |
| `os.getenv("API_LIMIT", "1000")` | Returns the default value |

Python can also modify its own process environment.

```python
os.environ["API_LIMIT"] = "500"
```

This does not automatically modify the parent
Bash process.

---

## 14. Configuration Validation

External configuration should be validated before
starting expensive or irreversible operations.

Examples of invalid configuration include:

- Missing API URL
- Negative record limit
- Invalid numeric value
- Zero retry attempts
- Negative delay
- Missing required credentials

Example:

```python
import os

try:
    api_limit = int(os.getenv("API_LIMIT", "1000"))

    if api_limit <= 0:
        raise ValueError("API_LIMIT must be positive.")

except ValueError as error:
    print(f"Configuration error: {error}")
    raise
```

### Fail Fast Principle

Fail Fast means detecting invalid conditions early
and stopping execution before further processing.

```text
Load Configuration
        |
        v
Validate Configuration
        |
        |--- Invalid ---> Stop Execution
        |
        v
Start Pipeline
```

Configuration validation helps prevent:

- Invalid API requests
- Unnecessary network operations
- Incorrect processing behavior
- Unexpected infinite loops
- Invalid output generation

---

## 15. The .env File

A `.env` file is a conventional text file used to
store environment-related configuration values.

Example:

```dotenv
PROJECT_NAME="NYC 311 API Ingestion"
API_LIMIT=1000
API_TIMEOUT=30
```

The name `.env` is based on the word environment.

The leading dot makes the file hidden by default
in typical Linux directory listings.

Display hidden files:

```bash
ls -a
```

Important distinctions:

- A `.env` file is a plain text file.
- It is not encrypted by default.
- It is not automatically loaded by Python.
- It is not automatically ignored by Git.
- Its values must be loaded by an appropriate tool
  or configuration mechanism.

The filename is a widely used convention, not
a special Python keyword.

---

## 16. The python-dotenv Package

The `python-dotenv` package provides functionality
for reading configuration from `.env` files.

Installation:

```bash
pip install python-dotenv
```

Python import:

```python
from dotenv import load_dotenv
```

### Naming Breakdown

| Component | Meaning |
|-----------|---------|
| `python-dotenv` | Distribution package name |
| `dotenv` | Python import package name |
| `load_dotenv()` | Configuration-loading function |

The term dotenv combines "dot" and "environment".

Unlike the `os` module, python-dotenv is a
third-party package.

It must be installed into the project's Python
environment before being imported.

---

## 17. The load_dotenv() Function

The `load_dotenv()` function reads configuration
from a dotenv file and makes its values available
through the current process environment.

```python
import os

from dotenv import load_dotenv

load_dotenv()

project_name = os.getenv("PROJECT_NAME")

api_limit = int(os.getenv("API_LIMIT", "1000"))

print(project_name)
print(api_limit)
```

### Configuration Flow

```text
.env File
    |
    v
load_dotenv()
    |
    v
Python Process Environment
    |
    v
os.getenv()
    |
    v
Python Variables
    |
    v
Application
```

The two functions have different responsibilities.

| Function | Responsibility |
|----------|----------------|
| `load_dotenv()` | Loads dotenv configuration into the process environment |
| `os.getenv()` | Retrieves a value from the process environment |

Calling `os.getenv()` alone does not automatically
read the contents of a `.env` file.

---

## 18. Loading a Specific Configuration File

Although `.env` is the conventional filename,
another file can be used explicitly.

```python
from dotenv import load_dotenv

load_dotenv(dotenv_path="settings.txt")
```

The specified file must contain compatible
dotenv configuration syntax.

A project-relative configuration path can also
be constructed using pathlib.

```python
from pathlib import Path
from dotenv import load_dotenv

base_dir = Path(__file__).resolve().parent

load_dotenv(base_dir / ".env")
```

This approach makes the intended configuration
file location explicit.

---

## 19. Configuration Precedence and override

Configuration precedence determines which value
is used when multiple configuration sources
provide the same variable.

Consider the following Bash environment:

```bash
export API_LIMIT=5000
```

The `.env` file contains:

```dotenv
API_LIMIT=1000
```

### Default Behavior

```python
load_dotenv()

api_limit = os.getenv("API_LIMIT")

print(api_limit)
```

Output:

```text
5000
```

By default, load_dotenv does not overwrite
an existing environment variable.

This behavior is equivalent to:

```python
load_dotenv(override=False)
```

### Explicit Override

```python
load_dotenv(override=True)

api_limit = os.getenv("API_LIMIT")

print(api_limit)
```

Output:

```text
1000
```

The value from the dotenv file replaces the
existing value inside the Python process.

### Comparison

| Configuration | Selected Value |
|---------------|----------------|
| Shell environment contains 5000 | 5000 |
| .env contains 1000 | 1000 |
| override=False | 5000 |
| override=True | 1000 |

Changing the value inside Python does not change
the environment of the parent Bash process.

After Python exits, the Bash environment may
still contain its original value.

This precedence behavior is useful for temporary
testing and deployment-specific configuration.

---

## 20. Secrets Management

A secret is sensitive information that should
not be exposed to unauthorized users.

Examples include:

- Passwords
- Database credentials
- Private API keys
- Access tokens
- Private encryption keys
- Cloud access credentials

Secrets management refers to the practices and
systems used to store, access, protect, rotate,
and manage sensitive information.

Not every configuration variable is a secret.

For example:

| Configuration Value | Classification |
|---------------------|----------------|
| API_LIMIT | Non-sensitive setting |
| API_TIMEOUT | Non-sensitive setting |
| Public API_URL | Non-sensitive setting |
| PROJECT_NAME | Non-sensitive setting |
| Private API_KEY | Secret |
| DATABASE_PASSWORD | Secret |
| Private ACCESS_TOKEN | Secret |

A URL may also become sensitive if it contains
credentials or secret query parameters.

---

## 21. Why Secrets Should Not Be Hardcoded

Unsafe example:

```python
api_key = "example_secret_key"
```

Hardcoded credentials may be exposed through:

- Git repositories
- Source code sharing
- Screenshots
- Application logs
- Error messages
- Deployment artifacts

A better local development approach is to
retrieve sensitive values from external
configuration.

```python
import os

from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("API_KEY")
```

However, a dotenv file is not a complete
production secrets management solution.

Its security depends on appropriate access
controls and careful handling.

---

## 22. API Tokens and Environment Variables

An API token is a digital value that may
identify an application or represent access
permissions.

Many APIs accept tokens through HTTP headers.

Illustrative example:

```dotenv
API_TOKEN=your_token_here
```

```python
import os

from dotenv import load_dotenv

load_dotenv()

api_token = os.getenv("API_TOKEN")

if not api_token:
    raise ValueError("API_TOKEN is required.")

headers = {
    "Authorization": f"Bearer {api_token}"
}
```

Different APIs may use different authentication
schemes and header names.

For example, the Socrata API supports an
application token through the X-App-Token header.

```python
headers = {
    "Accept": "application/json"
}

app_token = os.getenv("NYC_APP_TOKEN")

if app_token:
    headers["X-App-Token"] = app_token
```

The NYC 311 public data exercises were completed
without an application token.

The token-related examples demonstrate optional
configuration patterns and were not required
for the completed pipeline.

---

## 23. Secrets and Logging

Logging provides information about application
execution and failures.

However, sensitive values should not be written
into logs.

Unsafe example:

```python
logging.info(api_token)
```

Safer example:

```python
if api_token:
    logging.info("API token configured.")
```

The second example reports configuration status
without exposing the actual token.

Sensitive information should also be excluded
from:

- Debug output
- Exception messages
- Request dumps
- Authentication headers in logs
- Shared terminal screenshots

Even exception tracebacks can expose sensitive
information in some applications.

HTTPS protects information in transit, but it
does not prevent the application itself from
accidentally logging credentials.

---

## 24. The .env.example File

A `.env.example` file is a shareable configuration
template.

It documents the configuration variables required
by a project without exposing private credentials.

Example:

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

For applications requiring credentials, placeholder
values can be used.

```dotenv
API_KEY=your_api_key_here
DATABASE_PASSWORD=your_password_here
```

### Comparison

| .env | .env.example |
|------|--------------|
| Local configuration | Configuration template |
| May contain secrets | Must not contain real secrets |
| Normally excluded from Git | Normally committed to Git |
| Used by the application | Used to document project setup |

A new developer can copy the template:

```bash
cp .env.example .env
```

The `cp` command copies a file.

This command should be used when creating a new
configuration file.

Avoid overwriting an existing `.env` file that
already contains important settings or credentials.

---

## 25. Protecting Configuration with .gitignore

The `.gitignore` file describes files and paths
that Git should normally ignore.

The NYC 311 API Ingestion project uses the
following rules:

```gitignore
.venv/
.env
__pycache__/
/data/raw/
*.tmp
```

### Rule Breakdown

| Rule | Purpose |
|------|---------|
| `.venv/` | Exclude the virtual environment |
| `.env` | Exclude local configuration |
| `__pycache__/` | Exclude generated Python cache files |
| `/data/raw/` | Exclude downloaded raw data |
| `*.tmp` | Exclude temporary files |

The `.env.example` file remains available for
version control.

### Verify Ignore Rules

```bash
git check-ignore -v .env .venv/ data/raw/nyc_311_api.jsonl
```

This command was executed successfully during
the final pipeline reliability checks.

### Check Already Tracked Files

```bash
git ls-files -ci --exclude-standard
```

No output was observed during the project test.

This indicates that no currently tracked files
matched the standard ignore rules at that time.

Important:

Git ignore rules do not remove files that are
already tracked or erase previously committed
information from Git history.

If a real credential is accidentally committed,
it should be revoked or rotated promptly.

---

## 26. Configuration Management Across Environments

Applications may run in several environments.

```text
Development
    |
    v
Testing
    |
    v
Production
```

The application code may remain the same while
its configuration changes.

Example configuration values:

| Setting | Development | Production |
|---------|-------------|------------|
| API_LIMIT | 100 | 1000 |
| API_TIMEOUT | 10 | 30 |
| API_MAX_ATTEMPTS | 2 | 3 |
| Logging Level | DEBUG | INFO |

These values are illustrative rather than
universal production recommendations.

External configuration allows developers to
change application behavior without rewriting
the application logic.

---

## 27. Production Secrets Management

Local dotenv files are convenient for development,
but production systems often require more advanced
security mechanisms.

Examples include:

- AWS Secrets Manager
- Google Cloud Secret Manager
- Azure Key Vault
- HashiCorp Vault
- Orchestrator-managed connections and secrets

These systems may provide:

- Centralized secret storage
- Access control
- Secret rotation
- Audit logging
- Encryption
- Temporary credentials

Production applications should follow the
principle of least privilege.

Least privilege means granting only the
permissions necessary to perform a required task.

Cloud secret managers and production deployment
patterns will be explored in later stages
of the Data Engineering learning journey.

---

## 28. NYC 311 API Ingestion Project

The NYC 311 API Ingestion pipeline uses external
configuration to manage its behavior.

Project location:

```text
learn-python-data-eng/
└── labs/
    └── nyc-311-api-ingestion/
```

### Final Configuration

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

| Variable | Purpose |
|----------|---------|
| PROJECT_NAME | Human-readable project name |
| API_URL | Source API endpoint |
| API_LIMIT | Maximum records requested per page |
| API_TIMEOUT | Connection and read timeout configuration |
| API_MAX_RECORDS | Maximum target records |
| API_MAX_ATTEMPTS | Total request attempts per page |
| API_BACKOFF_SECONDS | Initial retry delay |
| API_PAGE_DELAY | Delay between successful page requests |

These values can be changed without editing
the main ingestion logic.

---

## 29. Pipeline Configuration Implementation

The main ingestion program loads its
configuration as follows:

```python
import os

from dotenv import load_dotenv

load_dotenv()

project_name = os.getenv("PROJECT_NAME")

api_url = os.getenv("API_URL")

api_limit = int(
    os.getenv("API_LIMIT", "1000")
)

api_timeout = int(
    os.getenv("API_TIMEOUT", "30")
)

api_max_records = int(
    os.getenv("API_MAX_RECORDS", "2500")
)

api_max_attempts = int(
    os.getenv("API_MAX_ATTEMPTS", "3")
)

api_backoff_seconds = int(
    os.getenv("API_BACKOFF_SECONDS", "2")
)

api_page_delay = int(
    os.getenv("API_PAGE_DELAY", "1")
)
```

### Configuration Validation

```python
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
```

The current implementation validates required
values and numeric ranges.

Full URL validation and centralized typed
configuration objects are potential future
improvements.

---

## 30. Configuration Testing

### Test 1: Normal Configuration

The pipeline was executed with a configured
API limit of 100 records.

Observed results:

```text
Status Code: 200
Records Received: 100
```

This confirmed that the configuration was
successfully integrated into the API request.

### Test 2: Temporary Invalid URL

```bash
API_URL=invalid-url python3 ingestion.py
```

Observed exception:

```text
requests.exceptions.MissingSchema
```

The program failed without modifying
the actual `.env` file.

The error was logged and the process
returned a nonzero exit code.

```bash
echo $?
```

Observed result:

```text
1
```

This demonstrated:

- Temporary environment overrides
- Configuration precedence
- Exception handling
- Failure reporting
- Separation of configuration and source code

### Test 3: Final Pipeline Configuration

The completed ingestion pipeline used:

```text
Page size: 1000
Target records: 2500
```

Observed pagination:

| Page | Limit | Offset | Received |
|------|-------|--------|----------|
| 1 | 1000 | 0 | 1000 |
| 2 | 1000 | 1000 | 1000 |
| 3 | 500 | 2000 | 500 |

Final results:

```text
Total records: 2500
Unique records: 2500
Duplicate IDs: 0
Saved records: 2500
File size: 400842 bytes
```

The final output was stored in:

```text
data/raw/nyc_311_api.jsonl
```

The generated data file was excluded from
Git using the project's ignore rules.

### Test 4: Failure Safety

A valid output file already existed before
the temporary invalid URL test.

SHA-256 checksums calculated before and
after the failed execution were identical.

This verified that an API failure did not
modify the existing output file.

The test did not simulate a failure during
the file-writing stage.

---

## 31. Configuration-Driven Pipeline Architecture

```text
.env / Process Environment
             |
             v
      load_dotenv()
             |
             v
        os.getenv()
             |
             v
      Type Conversion
             |
             v
  Configuration Validation
             |
             v
      HTTP API Requests
             |
             v
   Pagination and Retry
             |
             v
      Data Validation
             |
             v
       JSONL Storage
```

Configuration controls how the pipeline
communicates with its data source and
manages execution behavior.

The same application logic can be reused
with different configuration values.

---

## 32. Common Mistakes

### Forgetting to Load the .env File

Incorrect assumption:

```python
api_limit = os.getenv("API_LIMIT")
```

The above code does not automatically
read the `.env` file.

Load it explicitly when required:

```python
load_dotenv()
```

### Forgetting Type Conversion

Environment variables are strings.

```python
api_limit = int(os.getenv("API_LIMIT", "1000"))
```

### Assuming Default Values Fix Invalid Configuration

A default value is used when the variable
does not exist, not whenever its value
is invalid.

### Confusing Shell Variables with Exported Variables

Use export when a variable must be
inherited by child processes.

### Unexpected Configuration Precedence

Existing environment variables may take
precedence over values from `.env`.

Inspect the relevant value:

```bash
echo "$API_LIMIT"
```

Remove an unwanted shell override:

```bash
unset API_LIMIT
```

Do not print sensitive variables merely
to inspect their values.

### Committing the .env File

Exclude local configuration and sensitive
credentials from version control.

### Logging Sensitive Information

Report whether a credential is configured
without printing the credential itself.

### Confusing Hidden Files with Secure Files

A leading dot hides a filename from
ordinary Linux directory listings.

It does not encrypt the file.

---

## 33. Technical Terminology

| Term | Definition |
|------|------------|
| Configuration | Settings controlling application behavior |
| Configuration Management | Managing application settings systematically |
| Hardcoding | Embedding fixed values directly into source code |
| Environment Variable | Named value available through a process environment |
| Shell Variable | Variable maintained by a shell |
| Export | Make a shell variable available to child processes |
| Unset | Remove a variable from the current shell |
| Variable Expansion | Replace a variable reference with its value |
| Parent Process | Process that launches another process |
| Child Process | Process launched by another process |
| Default Value | Fallback used when a setting is absent |
| Override | Replace an existing configuration value |
| Precedence | Priority between configuration sources |
| Type Conversion | Convert a value into another data type |
| Validation | Check whether a value satisfies requirements |
| Fail Fast | Detect invalid conditions early and stop execution |
| Secret | Sensitive information requiring protection |
| API Key | Credential or identifier used with an API |
| Token | Digital value identifying an application or representing access |
| Credential | Information used to establish identity or access |
| Secret Rotation | Replace existing credentials with new ones |
| Least Privilege | Grant only necessary permissions |
| Configuration Template | Shareable example of required settings |

---

## 34. Key Takeaways

- Configuration should be separated from application logic
  when values vary between environments or executions.
- Environment variables are represented as strings.
- Bash export makes variables available to child processes.
- Bash unset removes variables from the current shell.
- Temporary environment overrides are useful for testing.
- os.getenv retrieves environment variable values.
- Default values do not automatically replace invalid values.
- Numeric configuration requires explicit type conversion.
- Configuration validation supports the Fail Fast principle.
- A .env file is a conventional plain text configuration file.
- python-dotenv loads dotenv configuration into the process
  environment.
- Existing environment variables take precedence by default.
- override=True changes the default precedence behavior.
- Sensitive credentials should not be hardcoded or logged.
- .env files should normally be excluded from Git.
- .env.example files document required configuration.
- Git ignore rules do not erase previously tracked secrets.
- Production secrets management requires appropriate
  access controls and security mechanisms.
- External configuration improves pipeline flexibility,
  maintainability, and deployment portability.

---

## Learning Outcome

Implemented environment-based configuration management
for a real-world Data Engineering pipeline.

Practiced Bash environment variables, process inheritance,
temporary configuration overrides, Python environment
access, dotenv loading, configuration precedence,
type conversion, and configuration validation.

Applied configuration separation to HTTP requests,
pagination, timeout handling, retry policies,
and ingestion limits.

Verified that local configuration and raw data were
excluded from Git and that an invalid API configuration
did not modify an existing output file.

Successfully used external configuration to ingest
and store 2,500 real NYC 311 records.