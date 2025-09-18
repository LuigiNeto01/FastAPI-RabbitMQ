from fastapi import FastAPI, Depends, HTTPException
from fastapi.security import OAuth2PasswordBearer
from jose import jwt, JWTError
from pydantic import BaseModel

from app.rabbit import RpcClient
from app.auth import router as auth_router, SECRET_KEY, ALGORITHM

app = FastAPI()
app.include_router(auth_router, prefix="/auth")

# Esquema de segurança (Bearer Token)
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/login")

# Dependência para verificar token
def get_current_user(token: str = Depends(oauth2_scheme)):
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        username: str = payload.get("sub")
        if username is None:
            raise HTTPException(status_code=401, detail="Token inválido")
        return username
    except JWTError:
        raise HTTPException(status_code=401, detail="Token inválido ou expirado")

# Esquema de entrada
class RequestData(BaseModel):
    texto: str

# Endpoint protegido: só acessa com login
@app.post("/processar")
def processar(dados: RequestData, user: str = Depends(get_current_user)):
    client = RpcClient()
    result = client.call({"texto": dados.texto})
    return {"usuario": user, "resultado": result}
