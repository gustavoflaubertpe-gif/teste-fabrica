from datetime import UTC, datetime, timedelta
from typing import Annotated

import jwt
from fastapi import Depends, HTTPException, Request
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer

# Token assinado com segredo compartilhado, suficiente para começar. Com um provedor de login
# (Entra, Auth0, Keycloak), troque por RS256 com a chave pública dele e confira emissor e público.
ALGORITMO = "HS256"

_portador = HTTPBearer(auto_error=False)


def criar_token(usuario: str, segredo: str, validade: timedelta = timedelta(hours=1)) -> str:
    return jwt.encode({"sub": usuario, "exp": datetime.now(UTC) + validade}, segredo, ALGORITMO)


def usuario_atual(
    request: Request, credencial: Annotated[HTTPAuthorizationCredentials | None, Depends(_portador)]
) -> str:
    try:
        token = credencial.credentials if credencial else ""
        dados = jwt.decode(
            token,
            request.app.state.config.jwt_segredo,
            algorithms=[ALGORITMO],
            options={"require": ["sub", "exp"]},
        )
    except jwt.InvalidTokenError:
        raise HTTPException(401, "Entre para continuar.", {"WWW-Authenticate": "Bearer"}) from None
    return str(dados["sub"])


Usuario = Annotated[str, Depends(usuario_atual)]
