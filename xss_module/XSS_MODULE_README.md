# XSS Payload Generator Module

**Air University - Educational Framework**

## ⚠️ Educational Disclaimer

This tool is developed **strictly** for:
- ✅ Educational purposes
- ✅ Authorized penetration testing
- ✅ Defensive security research
- ✅ Understanding web vulnerabilities

**Unauthorized use is ILLEGAL and UNETHICAL.**

---

## Overview

XSS Payload Generator is a modular, educational tool that generates Cross-Site Scripting (XSS) payload templates. It demonstrates:
- How XSS attacks work in different contexts
- How attackers bypass security filters
- Why certain security controls succeed or fail

This module is part of a larger payload generation framework being developed by the Air University

---

## Features

✅ **XSS Types**:
- Reflected XSS templates
- Stored XSS templates
- DOM-based XSS templates

✅ **Context Awareness**:
- HTML context payloads
- HTML attribute context payloads
- JavaScript context payloads

✅ **Bypass Techniques**:
- Case manipulation
- Encoding (URL, Base64, Hex, HTML)
- Tag switching
- Whitespace abuse
- Filter evasion
- Context breaking

✅ **Export Options**:
- JSON format (for integration)
- TXT catalog (human-readable)
- CLI display

---

## Installation

### Prerequisites
- Kali Linux (or any Linux distribution)
- Python 3.8 or higher
- pip3

### Setup

```bash
# Clone or download the module
cd ~/
git clone <your-repo-url>
cd xss-module

# Create virtual environment (recommended)
python3 -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Make the script executable
chmod +x xss_generator.py
```

---

## Usage

### Basic Usage

```bash
# Generate all payloads (summary view)
python3 xss_generator.py

# Show help
python3 xss_generator.py --help
```

### Context-Specific Payloads

```bash
# Generate HTML context payloads only
python3 xss_generator.py --context html

# Generate attribute context payloads
python3 xss_generator.py --context attribute

# Generate JavaScript context payloads
python3 xss_generator.py --context javascript

# Show all contexts (default)
python3 xss_generator.py --context all
```

### Bypass Techniques

```bash
# Show bypass technique examples
python3 xss_generator.py --show-bypass

# Show specific context with bypasses
python3 xss_generator.py --context html --show-bypass
```

### Encoding

```bash
# Apply URL encoding
python3 xss_generator.py --encode url

# Apply Base64 encoding
python3 xss_generator.py --encode base64

# Apply Hex encoding
python3 xss_generator.py --encode hex

# Apply HTML entity encoding
python3 xss_generator.py --encode html
```

### Export Payloads

```bash
# Export to JSON
python3 xss_generator.py --export-json output/xss_payloads.json

# Export to TXT catalog
python3 xss_generator.py --export-txt output/xss_payloads.txt

# Export with specific context
python3 xss_generator.py --context html --export-json output/html_payloads.json
```

### List Available Contexts

```bash
python3 xss_generator.py --list-contexts
```

---

## Project Structure

```
xss-module/
├── xss_generator.py       # Main module (CLI tool)
├── requirements.txt       # Python dependencies
├── README.md             # This file
├── docs/
│   └── STEP_BY_STEP_GUIDE.md  # Development guide
├── output/               # Export files (.json, .txt)
├── payloads/             # Sample payload collections
└── templates/            # Payload templates
```

---

## Output Examples

### CLI Output
```
================================================================================
   XSS PAYLOAD GENERATOR MODULE
   Air University - Educational Framework
   ⚠️  AUTHORIZED USE ONLY - NOT FOR MALICIOUS PURPOSES
================================================================================

[*] Generating XSS payload templates...
[+] Generated 150 payload templates

================================================================================
XSS PAYLOAD GENERATOR v1.0.0
Air University - XSS Module
================================================================================

────────────────────────────────────────────────────────────────────────────────
REFLECTED XSS
Reflected XSS - Payload in URL/request, immediately reflected in response

  [HTML Context] - 20 payloads
  [ATTRIBUTE Context] - 15 payloads
  [JAVASCRIPT Context] - 18 payloads
...
```

### JSON Export
```json
{
  "xss_type": {
    "reflected": {
      "description": "Reflected XSS - Payload in URL/request...",
      "contexts": {
        "html": [
          "<script>alert('XSS')</script>",
          ...
        ]
      }
    }
  },
  "bypass_techniques": { ... },
  "metadata": {
    "generated_at": "2026-02-13T12:00:00",
    "version": "1.0.0",
    "total_payloads": 150
  }
}
```

---

## Integration with Main Framework

This module is designed to integrate with the team's main payload generation framework.

### Integration Interface

```python
from xss_generator import XSSPayloadGenerator

# Initialize
generator = XSSPayloadGenerator()

# Generate payloads
payloads = generator.generate_all_payloads()

# Access specific context
html_payloads = payloads['xss_type']['reflected']['contexts']['html']

# Export
generator.export_to_json(payloads, 'output.json')
```

### CLI Integration

```bash
# The main framework can call this module:
python3 xss_generator.py --module xss --context html --export-json output.json
```

---

## Testing

### Manual Testing

```bash
# Test basic functionality
python3 xss_generator.py

# Test exports
python3 xss_generator.py --export-json test.json
python3 xss_generator.py --export-txt test.txt

# Verify output files
cat test.json
cat test.txt
```

### Testing in Safe Environments

⚠️ **Only test in authorized environments:**
- DVWA (Damn Vulnerable Web Application)
- bWAPP
- WebGoat
- OWASP Juice Shop
- Your own local test server

**NEVER test on production systems without written authorization!**

---

## Educational Resources

### XSS Learning
1. [OWASP XSS Guide](https://owasp.org/www-community/attacks/xss/)
2. [PortSwigger XSS Academy](https://portswigger.net/web-security/cross-site-scripting)
3. [OWASP XSS Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Cross_Site_Scripting_Prevention_Cheat_Sheet.html)

### Safe Practice Environments
- [DVWA](http://www.dvwa.co.uk/)
- [bWAPP](http://www.itsecgames.com/)
- [WebGoat](https://owasp.org/www-project-webgoat/)
- [Google XSS Game](https://xss-game.appspot.com/)

---

## Compliance & Ethics

This tool follows **OWASP Code of Ethics**:
- Always obtain written authorization
- Respect privacy and confidentiality
- Act in good faith
- Report vulnerabilities responsibly

**References:**
- [OWASP Code of Ethics](https://owasp.org/www-project-code-of-ethics/)
- [OWASP Testing Guide - Ethics](https://owasp.org/www-project-web-security-testing-guide/)

---

## Team Integration Notes

### For Team Members

When integrating with other modules:
1. Use consistent CLI flag naming
2. Return data in standard JSON format
3. Include metadata (version, timestamp, module name)
4. Follow the same export file structure

### Module Metadata

```python
{
  'name': 'XSS Payload Generator',
  'version': '1.0.0',
  'author': 'Tayyab Shazad',
  'module_type': 'xss',
  'contexts': ['html', 'attribute', 'javascript'],
  'encodings': ['url', 'base64', 'hex', 'html']
}
```

---

## Troubleshooting

### Issue: ModuleNotFoundError: No module named 'colorama'
**Solution:**
```bash
pip install colorama
# or
pip install -r requirements.txt
```

### Issue: Permission denied
**Solution:**
```bash
chmod +x xss_generator.py
```

### Issue: Output directory doesn't exist
**Solution:**
```bash
mkdir -p output
```

---

## Contributing

This is an semester project. For team contributions:
1. Follow the coding style
2. Add comments to your code
3. Update documentation
4. Test before committing

---

## Version History

**v1.0.0** (February 2026)
- Initial release
- HTML, Attribute, JavaScript contexts
- 7 bypass technique categories
- JSON/TXT export
- CLI interface

---

## Author

**Air University**  
XSS Module Developer: [Tayyab Shahzad]
Duration: May 2026  
Supervisor: Muhammad Azam

---

## License

Educational use only. Not for production or commercial use.

---

## Support

For questions or issues:
1. Check the documentation in `docs/STEP_BY_STEP_GUIDE.md`
2. Review OWASP resources
3. Consult with team lead

---

**Remember: With great power comes great responsibility. Use this knowledge ethically!** 
