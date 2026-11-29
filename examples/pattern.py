#!/usr/bin/env python3
"""Reduce a Censys host record to IP, ports, and services.

Offline pattern from the ZQM Computing cookbook series. Uses bundled sample
data only: no credentials, network calls, or upstream tool binaries.
"""
from __future__ import annotations

import json
import math
import re
from typing import Any

SAMPLE: Any = {"ip":"198.51.100.10","ports":[{"port":443,"service":"https"}]}


def pattern(data: Any) -> dict:
    """Return a flat, JSON-serializable record from the sample input."""
    ports = sorted(p["port"] for p in data.get("ports", []))
    services = sorted({p["service"] for p in data.get("ports", []) if p.get("service")})
    return {"ip": data["ip"], "open_ports": ports, "services": services}


if __name__ == "__main__":
    print(json.dumps(pattern(SAMPLE), indent=2, sort_keys=True))
