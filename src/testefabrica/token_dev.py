"""Cria um token para testar no ambiente local. O README mostra como usar."""

import sys

from .config import Config
from .seguranca import criar_token

if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("informe o usuário, como: ana")
    print(criar_token(sys.argv[1], Config().jwt_segredo))
