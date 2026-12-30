"""Tests for the document-generator helpers in tools/build_repo.py."""
import build_repo


def test_parts_line_strips_the_duplicated_board_name():
    entry = {"board": "Arduino UNO R4 WiFi",
             "parts": "Arduino UNO R4 WiFi, common-cathode RGB LED, 3 × 220 Ω resistors"}
    assert build_repo.parts_line(entry) == "Common-cathode RGB LED, 3 × 220 Ω resistors"


def test_parts_line_handles_board_only_parts():
    entry = {"board": "Arduino UNO R4 WiFi", "parts": "Only — the 8×12 matrix is on-board"}
    assert build_repo.parts_line(entry) == "No extra parts — the 8×12 matrix is on-board"


def test_parts_line_handles_bare_only():
    entry = {"board": "Arduino UNO R4 WiFi", "parts": "Only"}
    assert build_repo.parts_line(entry).startswith("No extra parts")


def test_parts_line_keeps_ordinary_parts():
    entry = {"board": "Arduino UNO (or compatible)", "parts": "Push button, LED, 220 Ω resistor"}
    assert build_repo.parts_line(entry) == "Push button, LED, 220 Ω resistor"


def test_parts_line_has_a_default():
    assert build_repo.parts_line({"board": "Arduino UNO (or compatible)"}) == \
        "USB cable, breadboard, jumper wires"


def test_slugify_is_stable():
    assert build_repo.slugify("Day 9.9.9 — Photo Bell!") == "day-9-9-9-photo-bell"
