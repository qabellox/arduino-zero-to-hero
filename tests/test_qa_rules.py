"""Unit tests for the static analysis helpers behind tools/qa.py.

These cover the parts that decide whether a sketch is compliant, so a regression
in the analyser shows up here instead of as a false QA failure on main.
"""
import qa


def test_strip_code_blanks_comments_and_strings_but_keeps_offsets():
    src = 'a = 1; // unbalanced } {\nb = "}}{{" ; /* ))) */ c = 2;'
    out = qa.strip_code(src)
    assert len(out) == len(src)
    assert out.count("{") == out.count("}")
    assert "a = 1;" in out and "c = 2;" in out


def test_strip_code_keeps_string_literal_contents():
    out = qa.strip_code('Serial.println("hello");')
    assert '"hello"' in out


def test_consts_resolves_defines_aliases_and_analog_names():
    code = """
    #define RED_PIN 8
    #define ALIAS RED_PIN
    int lightPin = A0;
    int trig = 10;
    """
    consts = qa._consts(code)
    assert consts["RED_PIN"] == 8
    assert consts["ALIAS"] == 8
    assert consts["lightPin"] == 100          # A0 -> 100
    assert consts["trig"] == 10
    assert consts["A5"] == 105                # built-in aliases exist even if unused


def test_pin_usage_traces_apis_and_library_constructors():
    code = """
    #define RS 7
    LiquidCrystal lcd(RS, 8, 9, 10, 11, 12);
    Stepper motor(2048, 3, 4, 5, 6);
    void setup() { pinMode(LED_BUILTIN, OUTPUT); analogWrite(11, 128); }
    """
    used, dynamic, _ = qa.pin_usage(code)
    assert not dynamic
    for pin in (3, 4, 5, 6, 7, 8, 9, 10, 11, 12):
        assert pin in used, f"pin {pin} not traced"


def test_pin_usage_detects_dynamic_pin_helpers():
    code = "int smoothRead(int pin) { return analogRead(pin); }"
    used, dynamic, _ = qa.pin_usage(code)
    assert dynamic is True


def test_pin_usage_ignores_non_pin_arguments():
    code = "Serial.begin(9600); lcd.begin(16, 2); delay(250);"
    used, _, _ = qa.pin_usage(code)
    assert 9600 not in used
    assert 250 not in used


def test_board_families():
    assert qa.board_family("Arduino UNO (or compatible)") == "avr"
    assert qa.board_family("Arduino UNO R4 WiFi") == "r4"
    assert qa.board_family("AI-Thinker ESP32-CAM") == "esp32"


def test_pin_string_parsing():
    assert qa.pin_string_to_value("9") == 9
    assert qa.pin_string_to_value("A4") == 104
    assert qa.pin_string_to_value("T2") is None          # capacitive touch pad
    assert qa.pin_string_to_value("On-board") is None


def test_pwm_pin_sets_match_the_documented_boards():
    # UNO R3 and UNO R4 WiFi both expose PWM on D3, D5, D6, D9, D10, D11 only.
    assert qa.PWM_PINS["avr"] == {3, 5, 6, 9, 10, 11}
    assert qa.PWM_PINS["r4"] == {3, 5, 6, 9, 10, 11}


def test_display_pin_round_trip():
    assert qa.display_pin(104) == "A4"
    assert qa.display_pin(9) == "9"


def test_credentials_rule_flags_a_known_secret(tmp_path, monkeypatch):
    rep = qa.Report()
    qa.check_credentials(rep, [("sketches/x/secrets.h", '#define PASS "n6705662"')])
    assert any("secrets.pattern" == r["rule"] for r in rep.errors())


def test_link_rule_flags_missing_targets(root):
    rep = qa.Report()
    qa.check_links(rep, [("README.md", "[nope](does-not-exist.md)")])
    assert any(r["rule"] == "links.broken" for r in rep.errors())


def test_repository_passes_its_own_qa():
    """The whole point: the committed repository must be clean."""
    rep = qa.check()
    assert rep.errors() == [], "\n".join(r["message"] for r in rep.errors())


def test_line_claims_match_the_sketches():
    """SHOWCASE.md quotes sketch sizes; the rule must agree with the files."""
    rep = qa.Report()
    qa.check_line_claims(rep)
    assert rep.errors() == [], "\n".join(r["message"] for r in rep.errors())


# ---------------------------------------------------------------- prose rules
def _report():
    return qa.Report()


def test_marketing_vocabulary_fails_the_prose_rule():
    rep = _report()
    qa.check_prose(rep, [("README.md", "A bulletproof and seamless curriculum.")])
    assert any(r["rule"] == "docs.tone" for r in rep.errors())


def test_plain_prose_passes_the_prose_rule():
    rep = _report()
    qa.check_prose(rep, [("README.md", "Seventy-one sketches, each with a pin map and a netlist.")])
    assert rep.errors() == []


def test_too_many_em_dashes_fails_the_prose_rule():
    rep = _report()
    sentence = "The sketch reads a pin — then writes one — and the loop repeats. "
    qa.check_prose(rep, [("README.md", sentence * 30)])
    assert any("em dashes" in r["message"] for r in rep.errors())


def test_em_dashes_in_tables_do_not_count():
    rep = _report()
    row = "| a | b — c |\n"
    qa.check_prose(rep, [("README.md", row * 200)])
    assert rep.errors() == []


def test_hardcoded_test_count_fails_the_prose_rule():
    rep = _report()
    qa.check_prose(rep, [("PRESENTATION.md", "CI runs 72 unit tests on every push.")])
    assert any(r["rule"] == "docs.numbers" for r in rep.errors())


def test_rule_family_count_must_match_the_rules():
    rep = _report()
    qa.check_prose(rep, [("README.md", f"{len(qa.RULES) + 3} rule families over every project.")])
    assert any("rule families" in r["message"] for r in rep.errors())
    rep = _report()
    qa.check_prose(rep, [("README.md", f"{len(qa.RULES)} rule families over every project.")])
    assert rep.errors() == []
