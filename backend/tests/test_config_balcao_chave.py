"""A API não sobe fora de development/test sem as chaves do Balcão (CPF) e dos contatos (R4).

Não usa banco nem fixtures do conftest: roda com `pytest --noconftest`.
"""
import os

# O módulo de configuração instancia `settings` ao ser importado: as obrigatórias precisam existir antes.
os.environ.setdefault("SECRET_KEY", "teste")
os.environ.setdefault("ADMIN_PASSWORD", "teste")
os.environ.setdefault("ENVIRONMENT", "test")

import pytest  # noqa: E402
from pydantic import ValidationError  # noqa: E402

from app.core.config import AppSettings  # noqa: E402


@pytest.fixture
def ambiente_base(monkeypatch):
    monkeypatch.setenv("SECRET_KEY", "teste")
    monkeypatch.setenv("ADMIN_PASSWORD", "teste")
    monkeypatch.delenv("BALCAO_CPF_HMAC_KEY", raising=False)
    monkeypatch.delenv("CONTATOS_CHAVE_CIFRA", raising=False)
    return monkeypatch


@pytest.mark.parametrize("ambiente", ["development", "test"])
def test_sem_chaves_sobe_em_desenvolvimento_e_teste(ambiente_base, ambiente):
    ambiente_base.setenv("ENVIRONMENT", ambiente)
    assert AppSettings(_env_file=None).BALCAO_CPF_HMAC_KEY == ""


@pytest.mark.parametrize("ambiente", ["hml", "production"])
def test_sem_chave_do_cpf_recusa_subir_fora_de_desenvolvimento(ambiente_base, ambiente):
    ambiente_base.setenv("ENVIRONMENT", ambiente)
    ambiente_base.setenv("CONTATOS_CHAVE_CIFRA", "chave-de-cifra-de-teste")
    with pytest.raises(ValidationError, match="BALCAO_CPF_HMAC_KEY"):
        AppSettings(_env_file=None)


@pytest.mark.parametrize("ambiente", ["hml", "production"])
def test_sem_chave_de_cifra_dos_contatos_recusa_subir_fora_de_desenvolvimento(ambiente_base, ambiente):
    ambiente_base.setenv("ENVIRONMENT", ambiente)
    ambiente_base.setenv("BALCAO_CPF_HMAC_KEY", "chave-de-teste")
    with pytest.raises(ValidationError, match="CONTATOS_CHAVE_CIFRA"):
        AppSettings(_env_file=None)


@pytest.mark.parametrize("ambiente", ["hml", "production"])
def test_com_as_duas_chaves_sobe_fora_de_desenvolvimento(ambiente_base, ambiente):
    ambiente_base.setenv("ENVIRONMENT", ambiente)
    ambiente_base.setenv("BALCAO_CPF_HMAC_KEY", "chave-de-teste")
    ambiente_base.setenv("CONTATOS_CHAVE_CIFRA", "chave-de-cifra-de-teste")
    assert AppSettings(_env_file=None).BALCAO_CPF_HMAC_KEY == "chave-de-teste"
