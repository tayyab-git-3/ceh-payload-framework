"""
Disclaimer and Banner Module - Minimalist Professional Version
Author: Air University
"""

import sys


class Colors:
    """ANSI color codes - minimal usage"""
    RESET = '\033[0m'
    BOLD = '\033[1m'
    CYAN = '\033[96m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    RED = '\033[91m'
    
    @staticmethod
    def disable():
        Colors.RESET = ''
        Colors.BOLD = ''
        Colors.CYAN = ''
        Colors.GREEN = ''
        Colors.YELLOW = ''
        Colors.RED = ''


def show_banner():
    """Display minimalist banner"""
    banner = f"""{Colors.CYAN}
============================================================
CEH PAYLOAD GENERATION FRAMEWORK (EDUCATIONAL)
============================================================{Colors.RESET}
 Version    : 1.0.0
 Author     : Air University
 Purpose    : Authorized Testing & Academic Research
 Compliance : OWASP Ethical Standards
{Colors.CYAN}============================================================{Colors.RESET}
"""
    print(banner)


def show_disclaimer():
    """Display disclaimer without interactive prompt"""
    disclaimer = f"""
{Colors.YELLOW}[DISCLAIMER] This tool is for authorized testing only.{Colors.RESET}

Authorized uses:
  - Penetration testing with written permission
  - Academic research and security training
  - Vulnerability assessment in controlled environments

Unauthorized use is prohibited and may violate:
  - Computer Fraud and Abuse Act (CFAA)
  - Local and international cybercrime laws

By continuing, you acknowledge compliance with all applicable laws.
{Colors.CYAN}============================================================{Colors.RESET}
"""
    print(disclaimer)


def show_full_startup():
    """Display complete startup sequence"""
    show_banner()
    show_disclaimer()


# For testing
if __name__ == "__main__":
    show_full_startup()