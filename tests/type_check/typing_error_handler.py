from __future__ import annotations

from http import HTTPStatus

from werkzeug.exceptions import BadRequest
from werkzeug.exceptions import NotFound

from flask import Flask

app = Flask(__name__)


@app.error_handler(400)
@app.error_handler(HTTPStatus.BAD_REQUEST)
@app.error_handler(BadRequest)
def handle_400(e: BadRequest) -> str:
    return ""


@app.error_handler(ValueError)
def handle_custom(e: ValueError) -> str:
    return ""


@app.error_handler(ValueError)
def handle_accept_base(e: Exception) -> str:
    return ""


@app.error_handler(BadRequest)
@app.error_handler(404)
def handle_multiple(e: BadRequest | NotFound) -> str:
    return ""
