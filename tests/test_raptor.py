import flask


def test_raptor_marker_returns_string():
    result = flask.raptor_marker()
    assert isinstance(result, str)


def test_raptor_marker_returns_correct_value():
    assert flask.raptor_marker() == "raptor-managed"


def test_raptor_marker_is_callable():
    assert callable(flask.raptor_marker)


def test_raptor_marker_consistent():
    assert flask.raptor_marker() == flask.raptor_marker()


def test_raptor_marker_accessible_from_module():
    import importlib
    m = importlib.import_module("flask")
    assert hasattr(m, "raptor_marker")
    assert m.raptor_marker() == "raptor-managed"
