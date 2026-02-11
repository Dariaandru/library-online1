from pydantic import BaseModel

class UserRegister(BaseModel):
    username: str
    password: str



class TokenRequest(BaseModel):
    login: str
    password: str
    client_id: str
    client_secret: str
    grant_type: str