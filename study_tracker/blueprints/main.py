from flask import Blueprint, jsonify

bp = Blueprint("main", __name__)


@bp.get("/")
def index():
    return jsonify(service="study-tracker")


@bp.get("/health")
def health():
    return jsonify(status="ok")
