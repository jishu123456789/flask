import flask

def test_raptor_marker():
    assert flask.raptor_marker() == "raptor-managed"
