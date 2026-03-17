import importlib
import pytest

app = importlib.import_module('app')


def _require(attr):
    if not hasattr(app, attr):
        pytest.skip(f"skip: app.{attr} not implemented")


def test_word_count():
    _require('word_count')
    assert app.word_count("") == 0
    assert app.word_count("one") == 1
    assert app.word_count("two words") == 2
    assert app.word_count("  spaced  words ") == 2


def test_set_difficulty_changes_value():
    _require('set_difficulty')
    if not hasattr(app, 'get_difficulty'):
        pytest.skip("skip: app.get_difficulty not implemented")
    original = app.get_difficulty()
    try:
        app.set_difficulty('hard')
        assert app.get_difficulty() == 'hard'
    finally:
        app.set_difficulty(original)


def test_retries_decrement():
    _require('decrement_retries')
    if not hasattr(app, 'get_retries'):
        pytest.skip("skip: app.get_retries not implemented")
    prev = app.get_retries()
    app.decrement_retries()
    assert app.get_retries() == prev - 1


def test_restart_resets_state():
    _require('restart_game')
    # Try to mutate state, call restart, and assert reset where possible
    if hasattr(app, 'get_retries') and hasattr(app, 'decrement_retries'):
        app.decrement_retries()
    if hasattr(app, 'set_score') and hasattr(app, 'get_score'):
        try:
            app.set_score(9999)
        except Exception:
            pass
    app.restart_game()
    if hasattr(app, 'get_retries') and hasattr(app, 'INITIAL_RETRIES'):
        assert app.get_retries() == getattr(app, 'INITIAL_RETRIES')
    if hasattr(app, 'get_score') and hasattr(app, 'INITIAL_SCORE'):
        assert app.get_score() == getattr(app, 'INITIAL_SCORE')
