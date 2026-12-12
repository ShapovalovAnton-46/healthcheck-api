from datetime import datetime, timezone

from flask import Flask, jsonify


def create_app() -> Flask:
    app = Flask(__name__)

    @app.get("/healthz/live")
    def liveness_check():
        """Report whether the application process is responding."""
        return jsonify(
            {
                "status": "alive",
                "timestamp": datetime.now(timezone.utc).isoformat(),
            }
        ), 200

    @app.get("/healthz/ready")
    def readiness_check():
        """Report whether the service is ready for traffic.

        Database integration is intentionally out of scope for Lab 1.
        """
        return jsonify(
            {
                "status": "ready",
                "database": "not_connected_yet",
                "timestamp": datetime.now(timezone.utc).isoformat(),
            }
        ), 200

    return app


app = create_app()


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
