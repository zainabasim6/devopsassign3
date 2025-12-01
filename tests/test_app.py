import pytest

def test_always_passes():
    """Always passes - for demo"""
    assert True

def test_math():
    """Test basic math"""
    assert 2 + 2 == 4

def test_flask_exists():
    """Test Flask app exists"""
    try:
        import app
        assert True
    except ImportError:
        assert False, "app.py not found or import failed"
