from flask import Flask, request, Response
import requests

app = Flask(__name__)

FAKE_SITE = "http://127.0.0.1:8001"

@app.route("/", defaults={"path": ""}, methods=["GET", "POST"])
@app.route("/<path:path>", methods=["GET", "POST"])
def proxy(path):
    url = f"{FAKE_SITE}/{path}"

    response = requests.request(
        method=request.method,
        url=url,
        params=request.args,
        data=request.get_data(),
        headers={
            key: value
            for key, value in request.headers
            if key.lower() not in ["host", "content-length"]
        },
        allow_redirects=False
    )

    excluded = ["content-encoding", "content-length", "transfer-encoding", "connection"]

    headers = [
        (key, value)
        for key, value in response.headers.items()
        if key.lower() not in excluded
    ]

    return Response(response.content, response.status_code, headers)

if __name__ == "__main__":
    app.run(host="127.0.0.2", port=8080)