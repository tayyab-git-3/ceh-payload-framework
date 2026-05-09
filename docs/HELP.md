# HELP - CEH Payload Generation Framework

## TABLE OF CONTENTS

1. [Getting Started](#getting-started)
2. [Command Reference](#command-reference)
3. [Module Guide](#module-guide)
4. [Encoding Options](#encoding-options)
5. [Export Formats](#export-formats)
6. [Examples](#examples)
7. [Troubleshooting](#troubleshooting)
8. [Advanced Usage](#advanced-usage)

---

## GETTING STARTED

### Installation

No installation required. Requires Python 3.8+.

```bash
cd payload_framework
python main.py --help
```

### First Run

```bash
# Generate basic XSS payloads
python main.py --module xss

# Generate SQLi payloads for MySQL
python main.py --module sqli --db mysql

# Generate command injection for Linux
python main.py --module cmdi --os linux
```

---

## COMMAND REFERENCE

### Syntax

```
python main.py --module MODULE [OPTIONS]
```

### Required Arguments

| Flag | Options | Description |
|------|---------|-------------|
| `--module` | xss, sqli, cmdi | Select payload module |

### Optional Arguments

#### Encoding Options
| Flag | Options | Description |
|------|---------|-------------|
| `--encode` | url, base64, hex | Apply encoding to payloads |

#### Module-Specific Options
| Flag | Options | Description |
|------|---------|-------------|
| `--db` | mysql, postgresql, mssql | Database type (SQLi only) |
| `--os` | linux, windows | Target OS (CMDi only) |

#### Export Options
| Flag | Options | Description |
|------|---------|-------------|
| `--export` | json, txt | Export format |
| `--output` | PATH | Output directory (default: output/) |

#### Display Options
| Flag | Description |
|------|-------------|
| `--verbose` | Show detailed explanations |
| `--quiet` | Minimal output (payloads only) |
| `--no-color` | Disable colored output |
| `--limit N` | Limit number of payloads |

#### Information
| Flag | Description |
|------|-------------|
| `--help` | Show help message |
| `--version` | Show version information |

---

## MODULE GUIDE

### XSS (Cross-Site Scripting)

**Purpose:** Generate XSS payload templates for web applications

**Usage:**
```bash
python main.py --module xss
python main.py --module xss --verbose
python main.py --module xss --limit 10
```

**Payload Types:**
- HTML context injection
- Attribute context injection
- JavaScript context injection
- Event handler exploitation

**When to Use:**
- Testing input validation
- Bypassing XSS filters
- Educational research on client-side attacks

**Reference:** https://portswigger.net/web-security/cross-site-scripting

---

### SQLi (SQL Injection)

**Purpose:** Generate SQL injection patterns for database testing

**Usage:**
```bash
python main.py --module sqli --db mysql
python main.py --module sqli --db postgresql --verbose
python main.py --module sqli --db mssql
```

**Supported Databases:**
- MySQL
- PostgreSQL
- Microsoft SQL Server

**Injection Types:**
- Error-based injection
- Union-based injection
- Boolean-based blind
- Time-based blind

**When to Use:**
- Testing database input validation
- Identifying SQL injection vulnerabilities
- Learning database-specific syntax

**Reference:** https://owasp.org/www-community/attacks/SQL_Injection

---

### CMDi (Command Injection)

**Purpose:** Generate OS command injection templates

**Usage:**
```bash
python main.py --module cmdi --os linux
python main.py --module cmdi --os windows
python main.py --module cmdi --os linux --verbose
```

**Supported Platforms:**
- Linux
- Windows

**Separator Types:**
- Semicolon (;)
- Pipe (|)
- AND (&&)
- OR (||)
- Backtick (`)
- Command substitution ($())

**When to Use:**
- Testing command execution vulnerabilities
- Bypassing input sanitization
- Learning OS-specific command injection

**Reference:** https://owasp.org/www-community/attacks/Command_Injection

---

## ENCODING OPTIONS

### URL Encoding

**Usage:**
```bash
python main.py --module xss --encode url
```

**What it does:**
- Converts special characters to %XX format
- Example: `<script>` → `%3Cscript%3E`

**When to use:**
- Bypassing basic filters
- Testing URL parameter injection
- HTTP request manipulation

---

### Base64 Encoding

**Usage:**
```bash
python main.py --module sqli --encode base64
```

**What it does:**
- Converts payloads to Base64
- Example: `' OR 1=1` → `JyBPUiAxPTE=`

**When to use:**
- Obfuscating payloads
- Bypassing pattern matching
- Testing decode-and-execute vulnerabilities

---

### Hex Encoding

**Usage:**
```bash
python main.py --module cmdi --encode hex
```

**What it does:**
- Converts to hexadecimal representation
- Example: `ls` → `\x6c\x73`

**When to use:**
- Low-level payload obfuscation
- Bypassing string matching
- Binary exploitation contexts

---

## EXPORT FORMATS

### JSON Export

**Usage:**
```bash
python main.py --module xss --export json
```

**Output:** `output/xss_payloads.json`

**Format:**
```json
{
  "module": "xss",
  "timestamp": "2026-02-15T14:47:20",
  "encoding": null,
  "count": 5,
  "payloads": [
    {
      "payload": "<script>alert(1)</script>",
      "context": "HTML Context",
      "description": "Basic script injection"
    }
  ]
}
```

**When to use:**
- Integration with other tools
- Programmatic payload consumption
- Structured data processing

---

### TXT Export

**Usage:**
```bash
python main.py --module sqli --export txt
```

**Output:** `output/sqli_payloads.txt`

**Format:**
```
[1] ' OR 1=1 --
[2] ' UNION SELECT NULL --
[3] ' AND SLEEP(5) --
```

**When to use:**
- Manual testing
- Simple payload lists
- Copy-paste workflows

---

## EXAMPLES

### Example 1: Basic XSS Testing

```bash
python main.py --module xss
```

**Output:**
```
[01] <script>alert(1)</script>
[02] "><svg/onload=alert(1)>
[03] <img src=x onerror=alert(1)>
```

**Use case:** Quick XSS payload generation for manual testing

---

### Example 2: SQLi with Encoding

```bash
python main.py --module sqli --db mysql --encode url
```

**Output:**
```
[01] %27%20OR%201%3D1%20--
[02] %27%20UNION%20SELECT%20NULL%2C%20NULL%20--
```

**Use case:** Encoded SQLi payloads for WAF bypass testing

---

### Example 3: Verbose Command Injection

```bash
python main.py --module cmdi --os linux --verbose
```

**Output:**
```
[01] ; ls -la
     Context: Semicolon Separator
     Info: List directory contents
     
[02] | cat /etc/passwd
     Context: Pipe Separator
     Info: Read password file
```

**Use case:** Learning command injection techniques with explanations

---

### Example 4: Batch Export

```bash
python main.py --module xss --export json --output results
python main.py --module sqli --db mysql --export json --output results
python main.py --module cmdi --os linux --export json --output results
```

**Use case:** Generate complete payload sets for documentation

---

### Example 5: Script Integration

```bash
# Save only payloads to file
python main.py --module xss --quiet > xss_list.txt

# Use in pipeline
python main.py --module sqli --quiet | grep "UNION"
```

**Use case:** Automation and scripting

---

### Example 6: Limited Output

```bash
python main.py --module xss --limit 5 --verbose
```

**Use case:** Testing specific number of payloads

---

## TROUBLESHOOTING

### Problem: Module not found

**Error:**
```
[ERROR] Failed to load module 'xss'
```

**Solution:**
```bash
# Check you're in correct directory
cd payload_framework
ls modules/  # Should show xss.py, sqli.py, cmdi.py

# Verify Python can find modules
python -c "import modules.xss"
```

---

### Problem: Import errors

**Error:**
```
ModuleNotFoundError: No module named 'modules'
```

**Solution:**
```bash
# Run from framework root directory
cd payload_framework
python main.py --module xss

# NOT from subdirectories
```

---

### Problem: Colors not working

**Issue:** ANSI colors not displaying correctly

**Solution:**
```bash
# Disable colors
python main.py --module xss --no-color

# Or on Windows, use Windows Terminal (not CMD)
```

---

### Problem: Export directory doesn't exist

**Error:**
```
[ERROR] Cannot write to output/
```

**Solution:**
```bash
# Create output directory
mkdir output

# Or specify existing directory
python main.py --module xss --export json --output /tmp
```

---

### Problem: Permission denied

**Error:**
```
PermissionError: [Errno 13] Permission denied
```

**Solution:**
```bash
# Check directory permissions
ls -la output/

# Or use different output location
python main.py --module xss --export json --output ~/payloads
```

---

## ADVANCED USAGE

### Automation Script

Create `generate_all.sh`:
```bash
#!/bin/bash

OUTPUT_DIR="payloads_$(date +%Y%m%d)"
mkdir -p "$OUTPUT_DIR"

echo "[INFO] Generating XSS payloads..."
python main.py --module xss --export json --output "$OUTPUT_DIR"

echo "[INFO] Generating SQLi payloads..."
for db in mysql postgresql mssql; do
    python main.py --module sqli --db "$db" --export json --output "$OUTPUT_DIR"
done

echo "[INFO] Generating CMDi payloads..."
for os in linux windows; do
    python main.py --module cmdi --os "$os" --export json --output "$OUTPUT_DIR"
done

echo "[SUCCESS] All payloads generated in $OUTPUT_DIR/"
```

Usage:
```bash
chmod +x generate_all.sh
./generate_all.sh
```

---

### Python Integration

```python
import subprocess
import json

def generate_payloads(module, **kwargs):
    """Generate payloads programmatically"""
    
    cmd = ['python', 'main.py', '--module', module, '--export', 'json', '--quiet']
    
    for key, value in kwargs.items():
        cmd.extend([f'--{key}', str(value)])
    
    subprocess.run(cmd)
    
    # Read generated JSON
    with open(f'output/{module}_payloads.json') as f:
        return json.load(f)

# Usage
xss_payloads = generate_payloads('xss', limit=10)
sqli_payloads = generate_payloads('sqli', db='mysql', encode='url')
```

---

### Custom Payload Pipeline

```bash
# Generate → Filter → Use
python main.py --module xss --quiet | \
    grep "script" | \
    while read payload; do
        echo "Testing: $payload"
        # Your testing logic here
    done
```

---

### Burp Suite Integration

1. Generate payloads:
```bash
python main.py --module xss --export txt --quiet
```

2. Load in Burp Intruder:
   - Attack → Intruder
   - Payload → Load from file: `output/xss_payloads.txt`

---

### Parallel Generation

```bash
# Generate multiple modules simultaneously
python main.py --module xss --export json &
python main.py --module sqli --db mysql --export json &
python main.py --module cmdi --os linux --export json &
wait
echo "All complete"
```

---

## TIPS AND BEST PRACTICES

### 1. Start with Verbose Mode

When learning, always use `--verbose`:
```bash
python main.py --module sqli --db mysql --verbose
```

### 2. Use Quiet Mode for Scripts

In automation, use `--quiet`:
```bash
python main.py --module xss --quiet > payloads.txt
```

### 3. Limit Payloads During Development

Test with small sets first:
```bash
python main.py --module xss --limit 5
```

### 4. Export Everything

Keep records of generated payloads:
```bash
python main.py --module sqli --export json --output archives/
```

### 5. Disable Colors for Logs

When logging output, disable colors:
```bash
python main.py --module xss --no-color > log.txt
```

---

## KEYBOARD SHORTCUTS

- `Ctrl+C` - Cancel operation
- `Ctrl+D` - EOF (when piping)
- `Tab` - Shell auto-completion (if configured)

---

## GETTING HELP

### View Help Message
```bash
python main.py --help
```

### Check Version
```bash
python main.py --version
```

### Report Issues

Contact: Muhammad Azam

---

## RELATED FILES

- `README.md` - Project overview and installation
- `DESIGN_PHILOSOPHY.md` - Design decisions and rationale
- `modules/` - Payload generation modules
- `output/` - Generated payload files

---

## QUICK REFERENCE CARD

```
# Basic
python main.py --module xss
python main.py --module sqli --db mysql
python main.py --module cmdi --os linux

# Encoding
python main.py --module xss --encode url
python main.py --module sqli --encode base64

# Export
python main.py --module xss --export json
python main.py --module sqli --export txt

# Display
python main.py --module xss --verbose
python main.py --module xss --quiet
python main.py --module xss --limit 10

# Advanced
python main.py --module sqli --db mysql --encode url --export json --verbose
```

---

**For more information, see README.md or visit:**
- OWASP: https://owasp.org/
- PortSwigger: https://portswigger.net/web-security

---

Last Updated: February 2026  
Version: 1.0.0