"""Small Flask API for the DevOps capstone.

The app is deliberately tiny: the point of the project is the pipeline
around it, not the code inside it.
"""

import os

from flask import Flask, jsonify
from prometheus_client import CONTENT_TYPE_LATEST, Counter, generate_latest

REQUESTS = Counter("app_requests_total", "Total HTTP requests", ["endpoint"])


def create_app() -> Flask:
    app = Flask(__name__)

    @app.get("/")
    def index():
        REQUESTS.labels(endpoint="/").inc()
        return jsonify(
            message="Hello from the DevOps capstone",
            version=os.getenv("APP_VERSION", "dev"),
        )

    @app.get("/health")
    def health():
        # Kubernetes readiness and liveness probes call this.
        return jsonify(status="ok")

    @app.get("/metrics")
    def metrics():
        # Prometheus scrapes this in Week 3.
        return generate_latest(), 200, {"Content-Type": CONTENT_TYPE_LATEST}

    return app


app = create_app()
