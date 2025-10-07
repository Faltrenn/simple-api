from http import HTTPMethod
from common import route


@route("/users", HTTPMethod.GET)
def get_user() -> dict:
    return {"Opa": "Epa"}
