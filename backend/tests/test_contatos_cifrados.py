"""Telefone e e-mail de lideranças cifrados em repouso (R4, fase Expand).

Não usa banco: roda com `pytest --noconftest`.
"""
import os

os.environ.setdefault("SECRET_KEY", "teste")
os.environ.setdefault("ADMIN_PASSWORD", "teste")
os.environ.setdefault("ENVIRONMENT", "test")

import pytest  # noqa: E402
from cryptography.fernet import Fernet  # noqa: E402

from app.core import cifra_contatos  # noqa: E402
from app.core.config import settings  # noqa: E402
from app.repositories.cabinet_repository import _parseMunicipiosJson  # noqa: E402


@pytest.fixture
def chave(monkeypatch):
    monkeypatch.setattr(settings, "CONTATOS_CHAVE_CIFRA", Fernet.generate_key().decode())
    return settings.CONTATOS_CHAVE_CIFRA


def test_ida_e_volta_com_a_chave(chave):
    token = cifra_contatos.cifrarContato("51999998888")
    assert token and "51999998888" not in token
    assert cifra_contatos.decifrarContato(token) == "51999998888"


def test_sem_chave_nao_cifra_e_nao_decifra(monkeypatch):
    monkeypatch.setattr(settings, "CONTATOS_CHAVE_CIFRA", "")
    assert cifra_contatos.cifrarContato("lider@exemplo.org") is None
    assert cifra_contatos.decifrarContato("qualquer-coisa") is None


def test_chave_errada_nao_decifra(chave, monkeypatch):
    token = cifra_contatos.cifrarContato("lider@exemplo.org")
    monkeypatch.setattr(settings, "CONTATOS_CHAVE_CIFRA", Fernet.generate_key().decode())
    assert cifra_contatos.decifrarContato(token) is None


def test_valor_vazio_nao_gera_token(chave):
    assert cifra_contatos.cifrarContato(None) is None
    assert cifra_contatos.cifrarContato("") is None


def test_leitura_prefere_cifrado_e_remove_colunas_internas(chave):
    token = cifra_contatos.cifrarContato("novo@exemplo.org")
    linha = _parseMunicipiosJson({
        "nr_telefone": "antigo", "ds_email": "antigo@exemplo.org",
        "nr_telefone_cifrado": None, "ds_email_cifrado": token,
        "municipios": "[]",
    })
    assert linha["ds_email"] == "novo@exemplo.org"
    assert linha["nr_telefone"] == "antigo"  # sem cifrado, cai para o claro
    assert "ds_email_cifrado" not in linha and "nr_telefone_cifrado" not in linha


def test_token_invalido_cai_para_o_claro(chave):
    linha = _parseMunicipiosJson({
        "nr_telefone": "51999998888", "ds_email": None,
        "nr_telefone_cifrado": "lixo", "ds_email_cifrado": None, "municipios": "[]",
    })
    assert linha["nr_telefone"] == "51999998888"
