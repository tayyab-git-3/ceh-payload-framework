"""
CEH Payload Generation Framework - Main Entry Point
Minimalist Professional Version

Author: Air University
Version: 1.0.0
"""

import sys
import os

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from core.disclaimer import show_full_startup, Colors as DisclaimerColors
from core.cli import (
    parse_arguments,
    show_config_summary,
    show_payload_header,
    show_payload_footer,
    show_info,
    show_warning,
    show_success,
    show_error,
    Colors as CLIColors
)
from core.loader import load_module


def display_payloads(payloads, args):
    """Display generated payloads"""
    
    if not args.quiet:
        show_payload_header(len(payloads))
    
    for idx, payload in enumerate(payloads, 1):
        
        if isinstance(payload, dict):
            payload_str = payload.get('payload', str(payload))
            context = payload.get('context', '')
            description = payload.get('description', '')
            
            if args.quiet:
                print(payload_str)
            else:
                print(f" [{idx:02d}] {payload_str}")
                
                if args.verbose:
                    if context:
                        print(f"      Context: {context}")
                    if description:
                        print(f"      Info: {description}")
                    filter_fail = payload.get("filter_fail", "")
                    if filter_fail:
                        print(f"      Why filters fail: {filter_fail}")
                    defense = payload.get("defense", "")
                    if defense:
                        print(f"      Defense: {defense}")
                    print()
        else:
            if args.quiet:
                print(payload)
            else:
                print(f" [{idx:02d}] {payload}")
    
    if not args.quiet:
        show_payload_footer(len(payloads))


def apply_encoding(payloads, encoding_type, args):
    """Apply encoding to payloads"""
    
    try:
        from encoders.encoder import encode_payload
        
        if not args.quiet:
            show_info(f"Applying {encoding_type.upper()} encoding...")
        
        encoded = []
        for payload in payloads:
            if isinstance(payload, dict):
                encoded_payload = payload.copy()
                encoded_payload['payload'] = encode_payload(payload['payload'], encoding_type)
                encoded.append(encoded_payload)
            else:
                encoded.append(encode_payload(payload, encoding_type))
        
        return encoded
        
    except ImportError:
        if not args.quiet:
            show_warning("Encoder not implemented - using raw payloads")
        return payloads


def export_payloads(payloads, args):
    """Export payloads to file"""
    
    try:
        from exporters.exporter import export_to_file
        
        os.makedirs(args.output, exist_ok=True)
        
        filename = f"{args.module}_payloads.{args.export}"
        filepath = os.path.join(args.output, filename)
        
        if not args.quiet:
            show_info(f"Exporting to {filepath}...")
        
        export_to_file(payloads, filepath, args)
        
        if not args.quiet:
            show_success(f"Exported to {filepath}")
        
        return filepath
        
    except ImportError:
        if not args.quiet:
            show_warning("Exporter not implemented")
        return None


def main():
    """Main execution"""
    
    try:
        # Parse arguments
        args = parse_arguments()
        
        # Show startup (no interactive prompt)
        if not args.quiet:
            show_full_startup()
        
        # Show config
        if not args.quiet:
            show_config_summary(args)
        
        # Load module
        payloads = load_module(args.module, args)
        
        # Apply encoding
        if args.encode:
            payloads = apply_encoding(payloads, args.encode, args)
        
        # Display
        display_payloads(payloads, args)
        
        # Export
        if args.export:
            export_payloads(payloads, args)
        
        sys.exit(0)

        if args.help_full:
            with open('docs/HELP.md', 'r') as f:
                print(f.read())
        sys.exit(0)
        
    except KeyboardInterrupt:
        print(f"\n{CLIColors.YELLOW}[WARN]{CLIColors.RESET} Operation cancelled by user\n")
        sys.exit(0)
        
    except Exception as e:
        show_error(f"Unexpected error: {str(e)}")


if __name__ == "__main__":
    main()