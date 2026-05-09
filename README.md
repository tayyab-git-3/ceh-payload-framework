# CEH Payload Generation Framework (Educational)

A modular, Python-based CLI framework designed to generate security research templates for common web vulnerabilities. This tool demonstrates exploitation patterns and defensive bypass logic while adhering to OWASP ethical standards.

---

## Requirements

* **Python 3.8+**
*  **ANSI-compatible terminal** (for colorized output)
* **Operating Systems**: Linux, Windows, or macOS 

---

## Local Installation

1. **Clone the repository**:
   
 ```bash
  git clone https://github.com/tayyab-git-3/ceh-payload-framework.git
  cd ceh-payload-framework
   ```
2. **Verify Directory Structure**:

   Ensure your folders are organized as follows to support the module loader:

```
.
├── main.py
├── core/           # CLI, Loader, and Disclaimer logic
├── modules/        # Vulnerability modules (xss, sqli, cmdi)
├── encoders/       # Encoding logic
└── exporters/      # Export functionality
```
## Usage
   
Basic Command Structure: 
```bash
python main.py --module <type> [options]
```

| Module           | Flag                | Description                                                 |
|------------------|---------------------|-------------------------------------------------------------|
| XSS              | `--module xss`      | Generates templates for HTML, Attribute, and JS contexts    |
| SQLi             | `--module sqli`     | Generates SQL injection patterns (MySQL, PostgreSQL, MSSQL) |
| CMDi             | `--module cmdi`     | Generates OS-specific command injection patterns            |

## Quick Examples
**Cross-Site Scripting (XSS)**
```bash
# Generate basic XSS templates
python main.py --module xss

# Generate and apply URL encoding to bypass basic filters
python main.py --module xss --encode url
```
**SQL Injection (SQLi)** 
```bash
# Default MySQL payloads for authentication bypass
python main.py --module sqli --db mysql

# PostgreSQL specific time-based payloads
python main.py --module sqli --db postgresql
```
**Command Injection (CMDi)**
```bash
# Linux-based patterns (separators + example templates; default OS)
python main.py --module cmdi --os linux

# Windows-based patterns
python main.py --module cmdi --os windows

# Verbose: show "why filters fail" and defense notes
python main.py --module cmdi --os linux --verbose

# With URL encoding (e.g. %3B for ;)
python main.py --module cmdi --os linux --encode url

# Export to JSON or TXT catalog
python main.py --module cmdi --os windows --export json --output output
python main.py --module cmdi --os linux --export txt

# Limit payload count
python main.py --module cmdi --os linux --limit 5
```

### CMDi-specific flags

| Flag        | Values           | Description                                                                 |
|-------------|------------------|-----------------------------------------------------------------------------|
| `--module`  | `cmdi`           | Run the Command Injection (pattern-based) module.                         |
| `--os`      | `linux`, `windows` | Target OS. Controls separators and example patterns (default: `linux`). |
| `--encode`  | `url`, `base64`, `hex` | Encode payload strings (e.g. URL-encode `;` as `%3B`).                 |
| `--verbose` | —                | Show context, description, **why filters fail**, and **defense** per payload. |
| `--export`  | `json`, `txt`    | Export payload catalog (includes filter_fail and defense in TXT).           |
| `--output`  | directory        | Where to write exported files (default: `output/`).                         |
| `--limit`   | number           | Limit number of payloads (e.g. `--limit 5`).                                 |
| `--quiet`   | —                | Print only raw payload strings (no headers or extra info).                  |
| `--no-color`| —                | Disable colored output.                                                     |

CMDi payloads are **templates only** (no execution). All entries are labeled as `[TEMPLATE - DO NOT EXECUTE]` where applicable.

# Common Options
| Option       | Description                                               |
|--------------|-----------------------------------------------------------|
| `--encode`   | Apply encoding: `url`, `base64`, `hex`, `unicode`, `html` |
| `--db`       | Target database for SQLi: `mysql`, `postgresql`, `mssql.` |
| `--os`       | Target OS for CMDi: `linux`, `windows`.                   |
| `--export`   | Output format: `json` or `txt`.                           |
| `--output`   | Custom directory for exported files (default: output/     |
| `--limit`    | Restrict the number of payloads generated.                |
| `--verbose`  | Show detailed bypass logic and mitigation notes           |
| `--quiet`    | Display raw payloads only (no headers/banners).           |
| `--no-colour`| Disable ANSI color output.                                |

# Output
Results are displayed in the terminal with context-aware descriptions. When using the `--export` flag, files are saved in the designated directory:
```
output/
├── xss_payloads.json
├── sqli_payloads.txt
└── cmdi_payloads.json
```
# Defensive Education
This framework is designed to teach Defensive Security. Each payload includes :
- **Bypass Logic** : Why certain filters or WAFs might fail to catch the pattern.
- **Defense:** Recommended mitigations such as parameterized queries, input validation, and contextual output encoding.

# Ethical Disclaimer
This tool is developed strictly for educational, defensive, and authorized penetration testing. Unauthorized use against targets without written permission is prohibited and may violate local and international cybercrime laws.
- **Aligned with:** OWASP Code of Ethics.

