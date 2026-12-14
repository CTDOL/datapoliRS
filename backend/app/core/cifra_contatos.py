"""Cifra em repouso dos contatos de lideranças (telefone e e-mail), com Fernet (AES-128-CBC + HMAC-SHA256).

A chave vem só de `CONTATOS_CHAVE_CIFRA` (ambiente, nunca no código). Sem chave, nada é cifrado e a
leitura devolve None: o valor em claro continua sendo a fonte até a fase Contract (ADR de R4).
"""
import logging
from typing import Optional

from cryptography.fernet import Fernet, InvalidToken

from app.core.config import settings

logger = logging.getLogger("CifraContatos")


def _fernet() -> Optional[Fernet]:
    chave = settings.CONTATOS_CHAVE_CIFRA
    if not chave:
        return None
    return Fernet(chave.encode())


def cifrarContato(valor: Optional[str]) -> Optional[str]:
    """Devolve o token Fernet do valor, ou None se não há valor ou não há chave."""
    if not valor:
        return None
    f = _fernet()
    return f.encrypt(valor.encode()).decode() if f else None


def decifrarContato(token: Optional[str]) -> Optional[str]:
    """Devolve o valor em claro, ou None se não há token, não há chave ou o token não confere.
    Token que não confere é registrado como aviso, sem o conteúdo."""
    if not token:
        return None
    f = _fernet()
    if f is None:
        return None
    try:
        return f.decrypt(token.encode()).decode()
    except (InvalidToken, ValueError):
        logger.warning("Contato cifrado não pôde ser decifrado (chave diferente ou dado corrompido).")
        return None
