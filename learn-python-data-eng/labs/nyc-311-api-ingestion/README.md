# NYC 311 API Ingestion Lab

## Project Status

In Progress

## Objective

Build a reliable and configurable Python pipeline that retrieves
real-world NYC 311 service request data through a REST API.

This lab extends the previous file-based NYC 311 ETL pipeline
by introducing automated data ingestion.

## Topics Covered

### Virtual Environments

- Python virtual environments using venv
- Environment activation and deactivation
- PATH and interpreter isolation
- ensurepip and site-packages

### Package and Dependency Management

- Modules, packages, and libraries
- pip and PyPI
- Direct and transitive dependencies
- Dependency resolution
- Version pinning
- pip list, show, freeze, and check
- Dependency management using requirements.txt

### Configuration Management

- Shell and environment variables
- export, echo, and unset
- Python os module
- Reading environment variables with os.getenv()
- Default configuration values
- Type conversion
- Configuration validation
- Exception handling and fail-fast principles
- Introduction to .env files and python-dotenv

## Development Environment

- WSL 2
- Ubuntu
- Bash
- Visual Studio Code
- Python 3.14
- Git and GitHub

## Dependencies

- requests
- python-dotenv

All installed dependency versions are recorded in requirements.txt.

## Setup

Create and activate a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install dependencies:

```bash
python3 -m pip install -r requirements.txt
```

Verify dependencies:

```bash
python3 -m pip check
```

## Current Progress

- Virtual environment created and verified.
- Requests and python-dotenv installed.
- Dependency versions recorded.
- Dependency compatibility verified before adding python-dotenv.
- Environment variables successfully read from Python.
- Default values and type conversion tested.
- Configuration validation introduced.
- Local .env file created.

## Learning Checkpoint

Date: 2026-11-29

Current topic: load_dotenv()

The conceptual explanation of load_dotenv() has been covered.
The Python implementation and verification are pending.

## Next Steps

- [ ] Load configuration from the .env file
- [ ] Test load_dotenv()
- [ ] Verify environment variable precedence
- [ ] Complete configuration validation tests
- [ ] Learn secrets management
- [ ] Create .env.example
- [ ] Learn HTTP and REST APIs
- [ ] Implement API requests
- [ ] Implement pagination, timeouts, and retries
- [ ] Build the automated NYC 311 ingestion pipeline

## Security

The .venv directory and local .env file must not be committed
to version control.

Sensitive configuration values must remain outside source code.
