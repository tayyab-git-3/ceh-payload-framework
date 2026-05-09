"""
CLI Parser Module - Minimalist Professional Version
Author: Air University
"""

import argparse
import sys
from datetime import datetime


class Colors:
    """Minimal color usage"""
    RESET = '\033[0m'
    BOLD = '\033[1m'
    CYAN = '\033[96m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    RED = '\033[91m'
    
    @staticmethod
    def disable():
        Colors.RESET = Colors.BOLD = Colors.CYAN = ''
        Colors.GREEN = Colors.YELLOW = Colors.RED = ''


def print_separator():
    """Print simple separator"""
    print(f"{Colors.CYAN}------------------------------------------------------------{Colors.RESET}")


def show_config_summary(args):
    """Display configuration in minimal format"""
    print()
    print_separator()
    print(f"{Colors.BOLD}CONFIGURATION{Colors.RESET}")
    print_separator()
    
    print(f" Module     : {args.module.upper()}")
    
    if args.encode:
        print(f" Encoding   : {args.encode.upper()}")
    else:
        print(f" Encoding   : None")
    
    if hasattr(args, 'db') and args.db:
        print(f" Database   : {args.db.upper()}")
    
    if hasattr(args, 'os') and args.os:
        print(f" OS Target  : {args.os.upper()}")
    
    if args.export:
        print(f" Export     : {args.export.upper()} -> {args.output}/")
    else:
        print(f" Export     : Console")
    
    if args.verbose:
        print(f" Mode       : Verbose")
    
    print_separator()
    print()


def parse_arguments():
    """Parse command-line arguments"""
    
    parser = argparse.ArgumentParser(
        description="""
============================================================
CEH Payload Generation Framework
============================================================

Generate payload templates for security research and
authorized penetration testing.

Modules: XSS, SQLi, CMDi
        """,
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
EXAMPLES:
  python main.py --module xss
  python main.py --module sqli --db mysql
  python main.py --module cmdi --os linux --encode url
  python main.py --module xss --export json --verbose

REFERENCES:
  OWASP: https://owasp.org/www-project-web-security-testing-guide/
  
Report issues to: Muhammad Azam
        """
    )
    
    # Required
    parser.add_argument(
        "--module",
        choices=["xss", "sqli", "cmdi"],
        required=True,
        help="Payload module (xss, sqli, cmdi)"
    )
    
    # Encoding
    parser.add_argument(
        "--encode",
        choices=["url", "base64", "hex"],
        help="Encoding type"
    )
    
    # Module-specific
    parser.add_argument(
        "--db",
        choices=["mysql", "postgresql", "mssql"],
        help="Database type (SQLi only)"
    )
    
    parser.add_argument(
        "--os",
        choices=["linux", "windows"],
        help="Target OS (CMDi only)"
    )
    
    # Export
    parser.add_argument(
        "--export",
        choices=["json", "txt"],
        help="Export format"
    )
    
    parser.add_argument(
        "--output",
        default="output",
        help="Output directory (default: output/)"
    )
    
    # Display
    parser.add_argument(
        "--verbose",
        action="store_true",
        help="Verbose output"
    )
    
    parser.add_argument(
        "--quiet",
        action="store_true",
        help="Minimal output"
    )
    
    parser.add_argument(
        "--no-color",
        action="store_true",
        help="Disable colors"
    )
    
    parser.add_argument(
        "--limit",
        type=int,
        help="Limit payload count"
    )
    
    # Info
    parser.add_argument(
        "--version",
        action="version",
        version="Payload Framework v1.0.0"
    )
    
    if len(sys.argv) == 1:
        parser.print_help()
        sys.exit(1)
    
    args = parser.parse_args()
    
    # Disable colors if requested
    if args.no_color:
        Colors.disable()
    
    # Set defaults
    if args.module == "sqli" and not args.db:
        args.db = "mysql"
    
    if args.module == "cmdi" and not args.os:
        args.os = "linux"
    
    return args


def show_payload_header(count):
    """Display payload section header"""
    print()
    print_separator()
    print(f"{Colors.BOLD}GENERATED PAYLOADS ({count}){Colors.RESET}")
    print_separator()


def show_payload_footer(count):
    """Display footer"""
    print()
    print_separator()
    print(f"{Colors.GREEN}[SUCCESS] {count} payload(s) generated.{Colors.RESET}")
    print_separator()
    print()


def show_info(message):
    """Info message"""
    print(f"{Colors.CYAN}[INFO]{Colors.RESET} {message}")


def show_warning(message):
    """Warning message"""
    print(f"{Colors.YELLOW}[WARN]{Colors.RESET} {message}")


def show_error(message):
    """Error message"""
    print(f"{Colors.RED}[ERROR]{Colors.RESET} {message}")
    sys.exit(1)


def show_success(message):
    """Success message"""
    print(f"{Colors.GREEN}[SUCCESS]{Colors.RESET} {message}")