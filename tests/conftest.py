"""Shared pytest fixtures: put tools/ on sys.path and expose the manifest."""
import json
import os
import sys

import pytest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TOOLS = os.path.join(ROOT, "tools")
if TOOLS not in sys.path:
    sys.path.insert(0, TOOLS)


@pytest.fixture(scope="session")
def root():
    return ROOT


@pytest.fixture(scope="session")
def manifest():
    with open(os.path.join(ROOT, "manifest.json"), encoding="utf-8") as f:
        return json.load(f)


@pytest.fixture()
def sample_netlist():
    return {
        "project": "Test Bench Circuit",
        "slug": "test-bench",
        "board": "Arduino UNO (or compatible)",
        "day": "Day 0",
        "difficulty": 2,
        "pins": [
            {"pin": "9", "component": "Red LED (anode via 220 Ω)", "connection": "Cathode to GND"},
            {"pin": "2", "component": "Push button", "connection": "Other side to GND (INPUT_PULLUP)"},
            {"pin": "A0", "component": "Potentiometer wiper", "connection": "Outer legs to 5 V and GND"},
        ],
    }
