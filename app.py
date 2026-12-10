"""App: run with  python app.py  then open http://localhost:5000"""
from flask import Flask, jsonify, request, send_from_directory  # pip install flask

from service import create_report
from supporting import list_prompts

app = Flask(__name__)


@app.get("/")
def index():
    return send_from_directory(".", "index.html")


@app.get("/style.css")
def style():
    return send_from_directory(".", "style.css")


@app.get("/api/prompts")
def prompts():
    return jsonify(list_prompts())


@app.post("/api/report")
def report():
    body = request.get_json(silent=True) or {}
    name = body.get("prompt", "")
    data = body.get("data", "").strip()
    if not name or not data:
        return jsonify(error="Choose a prompt and paste your data."), 400
    try:
        text, saved_to = create_report(name, data)
    except FileNotFoundError as e:
        return jsonify(error=str(e)), 404
    return jsonify(report=text, saved_to=saved_to)


if __name__ == "__main__":
    app.run(debug=True)
