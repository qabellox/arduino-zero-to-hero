"""Geometry and determinism tests for the generated schematic sheets.

The drawings are produced by hand-computed geometry, so these tests are the only
thing standing between a layout tweak and a label hanging off the canvas.
"""
import re
import xml.etree.ElementTree as ET

import pytest

import schematic


def elements(svg):
    return list(ET.fromstring(svg).iter())


def test_netlist_renders_valid_svg(sample_netlist):
    svg = schematic.build_svg(sample_netlist)
    root = ET.fromstring(svg)
    assert root.tag.endswith("svg")
    assert root.get("viewBox").startswith("0 0 1040")
    assert root.get("{http://www.w3.org/2000/svg}viewBox") or root.get("viewBox")


def test_svg_is_accessible(sample_netlist):
    svg = schematic.build_svg(sample_netlist)
    assert "<title" in svg and "<desc" in svg
    assert 'aria-labelledby="t d"' in svg
    assert 'role="img"' in svg


def test_document_is_deterministic(sample_netlist):
    assert schematic.build_svg(sample_netlist) == schematic.build_svg(sample_netlist)


def test_every_documented_pin_appears_on_the_sheet(sample_netlist):
    svg = schematic.build_svg(sample_netlist)
    for pin in sample_netlist["pins"]:
        assert f">{pin['pin']}<" in svg, f"pin {pin['pin']} is not drawn"


def test_all_coordinates_stay_inside_the_viewbox(sample_netlist):
    svg = schematic.build_svg(sample_netlist)
    height = float(re.search(r'height="([\d.]+)"', svg).group(1))
    for el in elements(svg):
        for attr in ("x", "x1", "x2", "cx"):
            raw = el.get(attr)
            if raw is not None:
                assert -1 <= float(raw) <= 1041, f"{el.tag} {attr}={raw} outside the canvas width"
        for attr in ("y", "y1", "y2", "cy"):
            raw = el.get(attr)
            if raw is not None:
                assert -1 <= float(raw) <= height + 1, f"{el.tag} {attr}={raw} outside the canvas height"


def test_row_spacing_leaves_room_for_two_text_lines():
    # name above the wire, connection below it: the two must not collide
    assert schematic.ROW_H >= 52


def test_empty_netlist_means_no_external_wiring():
    svg = schematic.build_svg({"project": "Serial only", "slug": "serial-only",
                               "board": "Arduino UNO (or compatible)", "pins": []})
    assert "No external wiring" in svg
    ET.fromstring(svg)


def test_symbol_library_covers_every_classified_kind():
    for kind in ("led", "button", "buzzer", "pot", "ldr", "servo", "lcd", "display",
                 "ultrasonic", "sensor", "ic", "driver", "motor", "matrix", "touch",
                 "joystick", "power", "serial", "i2c", "camera", "module"):
        assert kind in schematic.SYMBOLS, f"missing symbol for {kind}"


@pytest.mark.parametrize("text,expected", [
    ("Push button", "button"),
    ("Red LED (anode via 220 Ω)", "led"),
    ("8×12 LED matrix", "matrix"),
    ("RGB green anode (via 220 Ω)", "rgb"),
    ("Passive buzzer (+)", "buzzer"),
    ("LDR divider midpoint", "ldr"),
    ("Servo signal", "servo"),
    ("HC-SR04 Trig", "ultrasonic"),
    ("LCD RS", "lcd"),
    ("OLED SDA (I2C)", "display"),
    ("ULN2003 IN1", "driver"),
    ("Potentiometer wiper", "pot"),
    ("Capacitive touch pad", "touch"),
])
def test_classification(text, expected):
    assert schematic.classify(text) == expected


def test_classification_does_not_match_substrings():
    # "enabled" contains "led"; a button must not be drawn as an LED
    assert schematic.classify("Push button", "internal pull-up enabled") == "button"


def test_series_resistor_detection_only_matches_series_wiring():
    assert schematic.resistor_value("Red LED (anode via 220 Ω)", "Cathode to GND") == "220Ω"
    assert schematic.resistor_value("DHT11 DATA", "4.7 kΩ pull-up to 5 V") is None


def test_family_grouping_keeps_indexed_parts_separate():
    assert schematic.family_of("LCD D4") == schematic.family_of("LCD E") == "LCD"
    assert schematic.family_of("Push button 1") != schematic.family_of("Push button 2")


def test_ground_detection():
    assert schematic.is_grounded("Cathode to GND", "Red LED")
    assert schematic.is_grounded("Other side to GND (INPUT_PULLUP)", "Push button")
    assert not schematic.is_grounded("Button 1 controls it", "Red LED")


def test_long_labels_are_clipped_not_overflowed():
    long_pin = "74HC595 outputs Q0 through Q7 (eight nets)"
    svg = schematic.build_svg({"project": "x", "slug": "x", "board": "Arduino UNO (or compatible)",
                               "pins": [{"pin": long_pin, "component": "8 LEDs via 220 Ω",
                                         "connection": "Each output to an LED anode; cathodes to GND"}]})
    ET.fromstring(svg)
    assert long_pin not in svg          # clipped rather than spilling out of the pin plate
    assert "…" in svg
