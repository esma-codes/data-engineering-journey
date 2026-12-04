# Virtual Environments and Dependency Management

## 1. Overview

Virtual environments and dependency management are essential
for building isolated, maintainable, and reproducible Python
applications.

In Data Engineering, pipelines often depend on external
libraries for API communication, data processing, database
connections, orchestration, and file handling.

Managing these dependencies correctly helps prevent version
conflicts and makes projects easier to reproduce across
different environments.

---

## 2. Python Virtual Environments

A virtual environment is an isolated Python environment that
allows a project to maintain its own installed packages.

Without virtual environments, different projects may depend
on conflicting versions of the same package.

For example:

- Project A requires version 1 of a package.
- Project B requires version 2 of the same package.

Virtual environments allow both projects to maintain their
own dependencies independently.

### Benefits

- Package isolation
- Dependency separation
- Reduced version conflicts
- Easier project maintenance
- Improved reproducibility
- Protection of the system Python environment

### System Python vs Virtual Environment

```text
System Python
    |
    |--- Project A
    |       |--- .venv/
    |       |--- Package A
    |
    |--- Project B
            |--- .venv/
            |--- Package B
```

Each project can maintain its own environment.

---

## 3. The venv Module

`venv` is a module in the Python standard library used to
create virtual environments.

Create a virtual environment:

```bash
python3 -m venv .venv
```

### Command Breakdown

| Component | Meaning |
|-----------|---------|
| `python3` | Python interpreter |
| `-m` | Run a Python module as a script |
| `venv` | Standard library module |
| `.venv` | Virtual environment directory name |

The directory name `.venv` is a convention.

In Linux, filenames and directory names beginning with a
dot are hidden by default.

A hidden directory is not necessarily a secure directory.

### Typical Directory Structure

```text
.venv/
├── bin/
├── include/
├── lib/
└── pyvenv.cfg
```

| Component | Purpose |
|-----------|---------|
| `bin/` | Executables and activation scripts |
| `include/` | Header files used by some packages |
| `lib/` | Python libraries and installed packages |
| `pyvenv.cfg` | Virtual environment configuration |

---

## 4. Activating a Virtual Environment

On Linux and WSL:

```bash
source .venv/bin/activate
```

The `source` command executes a script in the current shell.

Activation modifies environment variables, including `PATH`,
so that commands such as `python` and `pip` use the virtual
environment instead of the system Python installation.

An active environment is commonly displayed in the terminal:

```text
(.venv) user@machine:~/project$
```

### Checking the Active Environment

```bash
which python3
```

Example:

```text
/home/user/project/.venv/bin/python3
```

Check the Python version:

```bash
python3 --version
```

Check the virtual environment path:

```bash
echo "$VIRTUAL_ENV"
```

### Deactivating the Environment

```bash
deactivate
```

Deactivation restores the shell's previous environment.

It does not delete installed packages or the virtual
environment directory.

### Running Python Without Activation

Activation is convenient but not mandatory.

A virtual environment's interpreter can also be executed
directly:

```bash
.venv/bin/python3 ingestion.py
```

---

## 5. Understanding PATH

`PATH` is an environment variable containing directories
that the operating system searches for executable commands.

When a command is entered, the shell searches these
directories to locate the corresponding executable.

Display the current PATH:

```bash
echo "$PATH"
```

When a virtual environment is activated, its `bin/`
directory is placed near the beginning of PATH.

```text
Before activation:

/usr/bin:/bin:...

After activation:

/project/.venv/bin:/usr/bin:/bin:...
```

This allows the shell to locate the virtual environment's
Python interpreter first.

---

## 6. Python Package Management

A package manager installs, updates, removes, and manages
software dependencies.

Python commonly uses `pip` for package management.

`pip` stands for "pip installs packages".

### pip vs apt

| Tool | Purpose |
|------|---------|
| `pip` | Python package management |
| `apt` | Debian and Ubuntu system package management |

For example:

```bash
sudo apt update
```

This updates the system's package index.

```bash
python3 -m pip install requests
```

This installs a Python package into the environment
associated with the selected Python interpreter.

### Virtual Environment Setup on Ubuntu

During the NYC 311 API Ingestion project, virtual environment
creation initially failed because the required ensurepip
support was unavailable.

The issue was resolved by installing the appropriate
Python virtual environment package.

For the Python 3.14 installation used in this project:

```bash
sudo apt update
sudo apt install python3.14-venv
```

The virtual environment was then created successfully:

```bash
python3 -m venv .venv
```

The required system package may differ depending on the
installed Python version and Linux distribution.

---

## 7. PyPI

PyPI stands for Python Package Index.

It is a public repository containing Python software
distributions.

Official website:

https://pypi.org/

The typical package installation process is:

```text
Python Project
      |
      v
     pip
      |
      v
     PyPI
      |
      v
Download and Install Packages
      |
      v
Virtual Environment
```

Unless configured to use another package index, pip
normally retrieves packages from PyPI.

---

## 8. Common pip Commands

### Check pip Version

```bash
pip --version
```

Alternatively:

```bash
python3 -m pip --version
```

Using `python3 -m pip` explicitly associates pip with
the selected Python interpreter.

### Install a Package

```bash
pip install requests
```

### Install Multiple Packages

```bash
pip install requests python-dotenv
```

### List Installed Packages

```bash
pip list
```

### Display Package Information

```bash
pip show requests
```

The output can include:

- Package name
- Version
- Installation location
- Required dependencies
- Packages that depend on it

### Upgrade a Package

```bash
pip install --upgrade requests
```

### Uninstall a Package

```bash
pip uninstall requests
```

### Check Dependency Compatibility

```bash
pip check
```

Successful output:

```text
No broken requirements found.
```

This indicates that installed packages have no detected
missing or incompatible declared dependencies.

It does not guarantee that the application itself is
free of bugs.

---

## 9. Packages, Modules, and Imports

A Python module is an importable unit of Python code.

A Python package organizes related modules and may also
contain other packages.

A distribution package is an installable software
distribution managed by tools such as pip.

The distribution name used during installation does not
always match the import name.

Example:

```bash
pip install python-dotenv
```

Python usage:

```python
from dotenv import load_dotenv
```

In this example:

| Component | Meaning |
|-----------|---------|
| `python-dotenv` | Distribution package name |
| `dotenv` | Python import package name |
| `load_dotenv` | Function |

Another example:

```bash
pip install requests
```

```python
import requests
```

Here, the distribution name and import name are identical.

---

## 10. Standard Library vs Third-Party Packages

The Python standard library contains modules included
with Python.

Examples:

```python
import os
import json
import time
import logging

from pathlib import Path
```

These modules normally do not require installation
through pip.

Third-party packages are developed separately and must
usually be installed before use.

Examples:

```python
import requests

from dotenv import load_dotenv
```

### Comparison

| Standard Library | Third-Party Packages |
|------------------|----------------------|
| Included with Python | Installed separately |
| `os` | `requests` |
| `json` | `pandas` |
| `logging` | `python-dotenv` |
| `pathlib` | `pyarrow` |
| `time` | `pytest` |

---

## 11. Direct and Transitive Dependencies

A direct dependency is a package that a project
explicitly requires.

A transitive dependency is a package required by
another dependency.

For the NYC 311 API Ingestion project, the direct
third-party dependencies are:

- requests
- python-dotenv

The requests package also requires other packages.

```text
NYC 311 API Ingestion
        |
        |--- requests
        |       |
        |       |--- certifi
        |       |--- charset-normalizer
        |       |--- idna
        |       |--- urllib3
        |
        |--- python-dotenv
```

### Dependency Purposes

| Package | Purpose |
|---------|---------|
| requests | HTTP communication |
| python-dotenv | Loading configuration from .env files |
| certifi | Trusted CA certificate bundle |
| charset-normalizer | Character encoding detection |
| idna | Internationalized domain name support |
| urllib3 | HTTP connection and networking utilities |

The pip dependency resolver attempts to select compatible
versions based on package requirements.

Dependency conflicts may occur when packages require
incompatible versions of the same dependency.

---

## 12. Package Versioning

Package versions identify different releases of
a software package.

Example:

```text
requests==2.34.2
```

Many projects use a versioning structure resembling:

```text
MAJOR.MINOR.PATCH
```

However, not every project follows Semantic Versioning.

### Version Specifiers

| Specifier | Meaning |
|-----------|---------|
| `==` | Exact version |
| `>=` | Minimum version |
| `<=` | Maximum version |
| `>` | Greater than |
| `<` | Less than |
| `!=` | Excluded version |
| `~=` | Compatible release |

Examples:

```text
requests==2.34.2
requests>=2.30
requests>=2.30,<3.0
```

### Dependency Pinning

Dependency pinning means specifying exact package
versions.

Example:

```text
requests==2.34.2
```

Pinning helps reduce unexpected behavior caused by
automatic package upgrades.

Pinned dependencies should still be reviewed and
updated when necessary, particularly for security fixes.

---

## 13. requirements.txt

A requirements file describes packages that pip
should install.

The conventional filename is:

```text
requirements.txt
```

The filename is a convention rather than a mandatory
Python keyword or configuration name.

### Generate a Requirements File

```bash
pip freeze > requirements.txt
```

`pip freeze` reports installed distributions in
requirements-compatible format.

The `>` operator redirects standard output to a file,
overwriting its previous contents.

### Append vs Overwrite

```bash
command > file.txt
```

Overwrites the file.

```bash
command >> file.txt
```

Appends output to the file.

### Install Dependencies from a Requirements File

```bash
pip install -r requirements.txt
```

The `-r` option instructs pip to read package
requirements from a file.

### View the Requirements File

```bash
cat requirements.txt
```

The `cat` command displays file contents in the terminal.

---

## 14. Project Dependency Snapshot

The following package versions were recorded from the
NYC 311 API Ingestion project's virtual environment:

```text
certifi==2026.11.20
charset-normalizer==3.5.3
idna==3.20
python-dotenv==1.2.4
requests==2.34.2
urllib3==2.8.0
```

These versions represent the environment used during
the project exercises.

They are not intended as universal version
recommendations for other projects.

The Python version used in this environment was:

```text
Python 3.14.4
```

Dependency compatibility was checked using:

```bash
pip check
```

Observed result:

```text
No broken requirements found.
```

---

## 15. pip freeze vs pip list

Although both commands display installed packages,
their purposes are different.

### pip list

```bash
pip list
```

Displays installed packages in a human-readable table.

### pip freeze

```bash
pip freeze
```

Displays installed distributions in a format suitable
for requirements files.

Example:

```text
requests==2.34.2
python-dotenv==1.2.4
```

| Command | Main Purpose |
|---------|--------------|
| `pip list` | Inspect installed packages |
| `pip show` | Inspect an individual package |
| `pip freeze` | Capture installed package versions |
| `pip check` | Check declared dependency compatibility |

---

## 16. Reproducible Environments

Reproducibility means being able to recreate a working
environment and execute a project under comparable
conditions.

A typical setup workflow is:

```bash
python3 -m venv .venv

source .venv/bin/activate

pip install -r requirements.txt

pip check
```

The requirements file helps recreate the project's
Python dependencies.

However, pip freeze is not a complete dependency lock
or a guarantee of full reproducibility.

Other important factors include:

- Python version
- Operating system
- CPU architecture
- System libraries
- Package availability
- Environment variables
- External data sources
- Application configuration

A requirements file captures an important part of
the environment, but not the entire system.

---

## 17. Virtual Environments and Git

Virtual environments should generally not be committed
to Git repositories.

They may contain:

- Large numbers of installed files
- Platform-specific binaries
- Machine-specific paths
- Generated files
- Reconstructable dependencies

Instead, commit the project's source code and
dependency specification.

Example `.gitignore`:

```gitignore
.venv/
.env
__pycache__/
*.pyc
```

### Files to Track

```text
requirements.txt
README.md
ingestion.py
.env.example
.gitignore
```

### Files to Ignore

```text
.venv/
.env
__pycache__/
```

The `.env` file may contain local configuration or
sensitive information.

The `.env.example` file provides a shareable
configuration template without exposing secrets.

### Verify Ignore Rules

```bash
git check-ignore -v .venv/ .env
```

Check whether any tracked files match ignore rules:

```bash
git ls-files -ci --exclude-standard
```

Git ignore rules do not automatically stop tracking
files that were committed previously.

---

## 18. Virtual Environments vs Containers

Virtual environments isolate Python packages.

Containers provide a broader application environment
that can include runtime dependencies, system libraries,
configuration, and application files.

| Virtual Environment | Container |
|---------------------|-----------|
| Python-level isolation | Process and filesystem isolation |
| Manages Python dependencies | Packages a broader runtime environment |
| Shares the host operating system | Typically shares the host kernel |
| Lightweight project setup | Portable application deployment |

Virtual environments and containers address different
levels of environment management.

Containerization will be explored in later stages
of the Data Engineering learning journey.

---

## 19. Data Engineering Application

### NYC 311 API Ingestion Pipeline

The virtual environment created for this project
supports an automated API ingestion pipeline.

Project location:

```text
learn-python-data-eng/
└── labs/
    └── nyc-311-api-ingestion/
```

Relevant project files:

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
└── README.md
```

The requests package provides HTTP communication.

The python-dotenv package loads external configuration.

Python standard library modules provide logging,
JSON processing, file handling, and operating
system integration.

This environment supports:

- REST API communication
- Configuration-driven ingestion
- JSON parsing
- HTTP exception handling
- Pagination
- Retry mechanisms
- JSONL storage
- Data integrity verification

---

## 20. Daily Development Workflow

Enter the project directory:

```bash
cd ~/data-engineering-journey/learn-python-data-eng/labs/nyc-311-api-ingestion
```

Activate the existing virtual environment:

```bash
source .venv/bin/activate
```

Verify the interpreter:

```bash
which python3
```

Open the project in Visual Studio Code:

```bash
code .
```

Run the ingestion program:

```bash
python3 ingestion.py
```

Deactivate the environment when finished:

```bash
deactivate
```

An existing virtual environment does not need to be
recreated every time a new terminal is opened.

---

## 21. Common Mistakes

### Installing Packages into System Python

Always verify the selected Python interpreter
before installing project dependencies.

```bash
which python3
```

### Forgetting to Activate the Environment

Activate the project's virtual environment or use
its interpreter directly.

### Recreating the Environment Unnecessarily

An existing environment can be activated again
without reinstalling its packages.

### Confusing Distribution Names with Import Names

```bash
pip install python-dotenv
```

```python
from dotenv import load_dotenv
```

### Committing the Virtual Environment

Exclude `.venv/` from version control.

Commit the dependency specification instead.

### Assuming pip freeze Guarantees Reproducibility

Record the Python version and other important
runtime requirements as well.

### Treating Hidden Files as Secure Files

A filename beginning with a dot is hidden by
default on Linux, not encrypted or access-protected.

---

## 22. Technical Terminology

| Term | Definition |
|------|------------|
| Virtual Environment | Isolated Python package environment |
| Interpreter | Software that executes Python code |
| Module | Importable unit of Python code |
| Package | Organization of related Python modules |
| Distribution | Installable software package |
| Dependency | Software required by another application |
| Direct Dependency | Explicit project requirement |
| Transitive Dependency | Dependency of another dependency |
| Dependency Resolver | Tool that selects compatible dependencies |
| Dependency Pinning | Specifying exact package versions |
| PATH | Environment variable containing executable search paths |
| PyPI | Python Package Index |
| Reproducibility | Ability to recreate comparable working conditions |
| Activation | Selecting an environment through shell configuration |
| Deactivation | Restoring the previous shell environment |

---

## 23. Key Takeaways

- Virtual environments isolate project dependencies.
- The venv module creates Python virtual environments.
- Activation modifies the shell's environment.
- pip manages Python software distributions.
- PyPI is the default public Python package index.
- Distribution names and import names may differ.
- Standard library modules normally require no pip installation.
- Direct and transitive dependencies must be managed.
- Dependency pinning reduces unexpected version changes.
- requirements.txt describes installable dependencies.
- pip freeze captures installed distribution versions.
- pip check verifies declared dependency compatibility.
- Virtual environments should not be committed to Git.
- Environment isolation improves pipeline maintainability.
- Reproducibility requires more than package version pinning.

---

## Learning Outcome

Created and configured an isolated Python environment
for a real-world Data Engineering project.

Installed and inspected third-party dependencies,
captured package versions, verified dependency
compatibility, and prepared a repeatable environment
setup workflow.

Applied dependency management principles to the
NYC 311 API Ingestion Pipeline.