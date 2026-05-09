
"""
Export System Module
Handles exporting payload templates into different formats.

Supported Formats:
- JSON
- TXT
- Burp (simulation)
- ZAP (simulation)


"""

import json
import os
from datetime import datetime


# ===============================
# Main Export Controller
# ===============================

def export_to_file(payloads, filepath, args):
    """
    Controls export type selection
    """

    export_type = args.export.lower()

    if export_type == "json":
        export_json(payloads, filepath)

    elif export_type == "txt":
        export_txt(payloads, filepath)

    elif export_type == "burp":
        export_burp(payloads, filepath)

    elif export_type == "zap":
        export_zap(payloads, filepath)

    else:
        raise ValueError("Unsupported export format")


# ===============================
# JSON Export
# ===============================

def export_json(payloads, filepath):
    """
    Export payloads as structured JSON
    """

    data = {
        "generated_at": datetime.now().isoformat(),
        "total_payloads": len(payloads),
        "payloads": payloads,
        "disclaimer": "This file contains educational payload templates for authorized testing only."
    }

    with open(filepath, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4)


# ===============================
# TXT Export (Readable Catalog)
# ===============================

def export_txt(payloads, filepath):
    """
    Export payloads as readable text catalog
    """

    with open(filepath, "w", encoding="utf-8") as f:

        f.write("PAYLOAD TEMPLATE CATALOG\n")
        f.write("=" * 70 + "\n")
        f.write(f"Generated At : {datetime.now()}\n")
        f.write(f"Total Payloads: {len(payloads)}\n")
        f.write("=" * 70 + "\n\n")

        for idx, payload in enumerate(payloads, 1):

            if isinstance(payload, dict):
                payload_str = payload.get("payload", "")
                context = payload.get("context", "")
                description = payload.get("description", "")
                module = payload.get("module", "")
                filter_fail = payload.get("filter_fail", "")
                defense = payload.get("defense", "")
            else:
                payload_str = str(payload)
                context = ""
                description = ""
                module = ""
                filter_fail = ""
                defense = ""

            f.write(f"[{idx:02d}] {payload_str}\n")

            if module:
                f.write(f"     Module : {module}\n")
            if context:
                f.write(f"     Context: {context}\n")
            if description:
                f.write(f"     Info   : {description}\n")
            if filter_fail:
                f.write(f"     Why filters fail: {filter_fail}\n")
            if defense:
                f.write(f"     Defense: {defense}\n")

            f.write("-" * 70 + "\n")

        f.write("\nDISCLAIMER: Educational and authorized testing use only.\n")


# ===============================
# Burp Suite Export (Simulation)
# ===============================

def export_burp(payloads, filepath):
    """
    Export payload list compatible with
    Burp Suite Intruder payload import.
    """

    with open(filepath, "w", encoding="utf-8") as f:
        for payload in payloads:
            if isinstance(payload, dict):
                f.write(payload.get("payload", "") + "\n")
            else:
                f.write(str(payload) + "\n")


# ===============================
# OWASP ZAP Export (Simulation)
# ===============================

def export_zap(payloads, filepath):
    """
    Export payload list compatible with
    OWASP ZAP offline payload import.
    """

    with open(filepath, "w", encoding="utf-8") as f:
        for payload in payloads:
            if isinstance(payload, dict):
                f.write(payload.get("payload", "") + "\n")
            else:
                f.write(str(payload) + "\n")
