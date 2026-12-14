import json


def handle(event):
    body = json.loads(event["body"])
    name = body.get("name", "world")
    return {"status": 200, "body": f"hello {name}"}


def unused_helper(x):
    return x * 2
