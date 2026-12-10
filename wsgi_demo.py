from urllib.parse import parse_qsl
import json


def application(environ, start_response):
    get_params = parse_qsl(
        environ.get("QUERY_STRING", ""),
        keep_blank_values=True
    )

    post_params = []

    if environ["REQUEST_METHOD"] == "POST":
        length = int(environ.get("CONTENT_LENGTH") or 0)
        body = environ["wsgi.input"].read(length).decode("utf-8")
        post_params = parse_qsl(body, keep_blank_values=True)

    response = json.dumps(
        {
            "GET": get_params,
            "POST": post_params
        },
        ensure_ascii=False,
    ).encode("utf-8")

    start_response("200 OK", [
        ("Content-Type", "application/json; charset=utf-8"),
        ("Content-Length", str(len(response)))
    ])

    return [response]