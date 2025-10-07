from handler import register_route
from routes.user import get_user


register_route(get_user)
