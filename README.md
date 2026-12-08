# Python for Cybersecurity

A structured, hands-on repository of Python scripts covering core programming fundamentals through cybersecurity automation, networking, cryptography, and malware analysis.

## Sequential Learning Path (01 to 06)

Follow the modules in order from `01` to `06`:

### 1. Python Basics (`01_python_basics/`)
Introductory Python scripts covering control flow, functions, and core algorithms (`hello.py`, `calculator.py`, `factorial.py`, `gradesys.py`, `leapyear.py`, `prime.py`, `sorting.py`, `practice.py`, `xyz.py`).

### 2. File Handling & Logs (`02_file_handling_and_logs/`)
Covers file operations, log parsing, and regular expressions for security log analysis:
- **Log Analysis:** `analyse_logs.py`, `ipcount.py`, `regex.py`, `regexuniqueips.py`
- **File Operations:** `creatingfiles.py`

### 3. Socket Programming & Networking (`03_socket_programming_and_networking/`)
Network programming, port scanning, banner grabbing, and DNS utilities using Python's `socket` and `threading` modules:
- **Port Scanning & Banner Grabbing:** `portscanner.py`, `portscanner1.py`, `bannergrabbing.py`, `bannergrabbing1.py`, `portscanning_bannergrabbing.py`, `bgthrdngexcptn.py` (multithreaded scanner with exception handling)
- **Sockets, Auth & Brute Force:** `server.py`, `serversetup.py`, `udpserver.py`, `auth.py`, `bruteforce.py`
- **DNS Lookup (`dns_lookup.py`):** Newly added CLI tool using `argparse` and `socket` with error handling to perform forward (`--forward` / `-f`) and reverse (`--reverse` / `-r`) DNS lookups.

### 4. Web Scraping & Security Automation (`04_web_scraping_and_security_automation/`)
Scripts for extracting web data, automating HTTP requests (`requests` / `urllib`), and checking web security posture:
- **HTTP Automation:** `get_request_using_request.py`, `post_request_using_request.py`, `post_request.py`, `practice.py`
- **HTTP Security Headers Checker:** Newly added CLI tool to inspect target URLs for key HTTP security headers.

### 5. Cryptography (`05_cryptography/`)
Scripts focused on cryptography fundamentals, including the newly added **SHA-256 hashing utility** for hashing strings and files.

### 6. Malware Analysis (`06_malware_analysis/`)
Scripts for malware analysis workflows and YARA-based detection, including the newly added **IOC extractor script** for extracting indicators of compromise.

## Setup Instructions

1. Clone the repository and navigate into the project folder:
   ```bash
   cd python_cyber_security
   ```

2. (Optional) Create and activate a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage Examples

Perform a forward or reverse DNS lookup:
```bash
python 03_socket_programming_and_networking/dns_lookup.py --forward example.com
python 03_socket_programming_and_networking/dns_lookup.py --reverse 8.8.8.8
```

Run the combined port scanner and banner grabber:
```bash
python 03_socket_programming_and_networking/portscanning_bannergrabbing.py
```

Count IP addresses in a log file:
```bash
python 02_file_handling_and_logs/ipcount.py
```
 and web security automation.

## Project Structure

```text
python_cyber_security/
├── CryptographyandMalwareAnalysis/   # Cryptography, YARA, and malware analysis scripts
├── filehandling/                     # File handling and Socket_Programming scripts
│   └── Socket_Programming/           # Port scanners, banner grabbers, log analysers, and servers
├── pythonbasics/                     # Core Python fundamentals and practice scripts
├── web_scrapping/                    # Web scraping practice scripts
├── web_security_automation/          # HTTP GET/POST automation and web request scripts
├── .gitignore
├── requirements.txt
└── README.md
```

## Modules

### 1. Cryptography & Malware Analysis (`CryptographyandMalwareAnalysis/`)
Scripts focused on cryptography fundamentals, YARA-based detection, and malware analysis workflows.

### 2. File Handling & Socket Programming (`filehandling/`)
Covers file operations, log parsing, regular expressions, and network socket programming (`filehandling/Socket_Programming/`):
- **Log Analysis:** `analyse_logs.py`, `ipcount.py`, `regex.py`, `regexuniqueips.py`
- **Port Scanning & Banner Grabbing:** `portscanner.py`, `portscanner1.py`, `bannergrabbing.py`, `bannergrabbing1.py`, `portscanning_bannergrabbing.py`
- **Sockets & Auth:** `server.py`, `serversetup.py`, `auth.py`, `bruteforce.py`, `creatingfiles.py`

### 3. Python Basics (`pythonbasics/`)
Introductory Python scripts covering control flow, functions, and algorithms (`hello.py`, `calculator.py`, `factorial.py`, `gradesys.py`, `leapyear.py`, `prime.py`, `sorting.py`, `practice.py`, `xyz.py`).

### 4. Web Scraping (`web_scrapping/`)
Scripts for extracting and parsing data from web pages.

### 5. Web Security Automation (`web_security_automation/`)
Scripts for automating HTTP requests and testing web endpoints using `requests` and `urllib`:
- `get_request_using_request.py`
- `post_request_using_request.py`
- `post_request.py`
- `web_request.py`
- `practice.py`

## Setup Instructions

1. Clone the repository and navigate into the project folder:
   ```bash
   cd python_cyber_security
   ```

2. (Optional) Create and activate a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage Examples

Run a port scanner and banner grabber (prompts for target IP and port range):
```bash
python filehandling/Socket_Programming/portscanning_bannergrabbing.py
```

Count IP addresses in a log file (`auth_1.log`):
```bash
python filehandling/Socket_Programming/ipcount.py
```

Send an HTTP GET or POST request using `requests`:
```bash
python web_security_automation/get_request_using_request.py
python web_security_automation/post_request_using_request.py
```
