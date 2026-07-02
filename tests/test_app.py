import os
import sys

from streamlit.testing.v1 import AppTest

APP_PATH = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "app.py")
sys.path.insert(0, os.path.dirname(APP_PATH))


def test_app_runs_without_error():
    at = AppTest.from_file(APP_PATH)
    at.run()
    assert not at.exception


def test_default_greeting_shown():
    at = AppTest.from_file(APP_PATH)
    at.run()
    markdown_text = " ".join(m.value for m in at.markdown)
    assert "Hello, friend! 👋" in markdown_text


def test_greet_with_name():
    at = AppTest.from_file(APP_PATH)
    at.run()
    inputs = [w for w in at.text_input]
    assert inputs, "Name text input should be present"
    inputs[0].set_value("Naruto")
    buttons = [b for b in at.button if b.label == "Greet me"]
    assert buttons, "Greet me button should be present"
    buttons[0].click().run()
    markdown_text = " ".join(m.value for m in at.markdown)
    assert "Hello, Naruto! 👋" in markdown_text


def test_theme_toggle_present():
    at = AppTest.from_file(APP_PATH)
    at.run()
    labels = [b.label for b in at.button]
    assert any("Light" in l or "Dark" in l for l in labels)
