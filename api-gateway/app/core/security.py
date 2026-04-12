from jose import jwt, JWTError

SECRET_KEY = "qdrravCmk7VNOz5wpSJyb6BSiOQMfN4wQkAUCkZU1og"
ALGORITHM = "HS256"


def verify_token(token: str):
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        return payload
    except JWTError:
        return None