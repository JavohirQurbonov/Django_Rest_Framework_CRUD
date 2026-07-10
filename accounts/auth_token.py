import jwt
from django.template.context_processors import request
from rest_framework.authentication import BaseAuthentication
from rest_framework.exceptions import AuthenticationFailed


class U15JWTAuthentication(BaseAuthentication):
    def authenticate(self, request):
        auth_header = request.headers.get('Authorization')
        if not auth_header:
            return None
        try:
            token_type,token = auth_header.split(' ')
            if token_type.lower( ) != 'bearer':
                raise AuthenticationFailed("Invalid token header")
        except ValueError:
            raise AuthenticationFailed("Token format noto'g'ri")

        # try:
        #     payload = jwt.decode(token,settings.SECRET_KEY)