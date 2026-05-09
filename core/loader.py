"""
Module Loader - Minimalist Professional Version
Author: Air University
"""

import sys
import importlib


class Colors:
    """Minimal colors"""
    RESET = '\033[0m'
    CYAN = '\033[96m'
    GREEN = '\033[92m'
    
    @staticmethod
    def disable():
        Colors.RESET = Colors.CYAN = Colors.GREEN = ''


def load_module(module_name, args):
    """
    Load and execute payload module
    
    Args:
        module_name: Module name (xss, sqli, cmdi)
        args: Command-line arguments
        
    Returns:
        List of payloads
    """
    
    if not args.quiet:
        print(f"{Colors.CYAN}[INFO]{Colors.RESET} Loading {module_name.upper()} module...")
    
    try:
        module = importlib.import_module(f"modules.{module_name}")
        
        if not hasattr(module, 'run'):
            raise AttributeError(f"Module '{module_name}' missing run() function")
        
        payloads = module.run(args)
        
        if not payloads or not isinstance(payloads, list):
            raise ValueError(f"Module returned invalid data")
        
        # Apply limit
        if hasattr(args, 'limit') and args.limit:
            payloads = payloads[:args.limit]
        
        return payloads
        
    except ImportError as e:
        print(f"{Colors.CYAN}[ERROR]{Colors.RESET} Failed to load module '{module_name}': {e}")
        sys.exit(1)
    
    except Exception as e:
        print(f"{Colors.CYAN}[ERROR]{Colors.RESET} Module error: {e}")
        sys.exit(1)