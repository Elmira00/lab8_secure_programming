import os
from app import create_app

app = create_app()

if __name__ == "__main__":
    app.run(host="0.0.0.0" if os.getenv("IN_DOCKER") == "1" else "127.0.0.1", port=5000, debug=True)
