import jwt
from datetime import datetime,timedelta
from django.conf import settings

def create_jwt_token(user):
    payload={
        'user_id':user.id,
        'username':user.username,
        'exp':datetime.utcnow()+timedelta(hours=20),
        'iat':datetime.utcnow(),
    }
    token = jwt.encode(payload,settings.SECRET_KEY,algorithm='HS256')
    return token