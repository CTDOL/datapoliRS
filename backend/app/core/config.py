import os
from pathlib import Path
from pydantic import model_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class AppSettings(BaseSettings):
    """Configurações da aplicação centralizadas e tipadas via Pydantic Settings."""
    
    # Informações da API
    API_TITLE: str = "datapoliRS - Inteligência Eleitoral & Gabinete Digital"
    # Versão do contrato da API. Não é a versão da release (ver ADR 043).
    API_VERSION: str = "2.0.0"
    API_DESCRIPTION: str = "Microsserviço analítico de dados eleitorais e gestão de gabinete com PostGIS e Redis."
    
    # Servidor HTTP
    PORT: int = 8000
    ENVIRONMENT: str = "development"
    
    # PostgreSQL & PostGIS
    POSTGRES_USER: str = "datapoli_user"
    POSTGRES_PASSWORD: str = "datapoli_pass"
    POSTGRES_DB: str = "datapoli_db"
    POSTGRES_HOST: str = "postgres"
    POSTGRES_PORT: int = 5432
    DATABASE_URL: str = "postgresql://datapoli_user:datapoli_pass@postgres:5432/datapoli_db"
    
    # Redis Cache
    REDIS_HOST: str = "redis"
    REDIS_PORT: int = 6379
    REDIS_URL: str = "redis://redis:6379/0"
    CACHE_DEFAULT_TTL: int = 86400  # 24 Horas
    
    # TSE
    TSE_BASE_URL: str = "https://divulgacandcontas.tse.jus.br/divulga/rest/v1/candidatura"
    TSE_TIMEOUT_SECONDS: float = 10.0

    # Ciclo eleitoral ativo — único ponto a mudar (aqui ou via variável de ambiente)
    # quando um novo pleito estiver disponível (ex.: 2022 -> 2026). TSE_CODIGO_ELEICAO
    # é o código que o TSE atribui a cada pleito e só existe depois que o TSE o publica.
    ELECTION_YEAR: int = 2022
    TSE_CODIGO_ELEICAO: str = "2040602022"
    DEFAULT_CARGO_CODE: int = 7  # Deputado Estadual — cargo padrão quando nenhum é informado
    
    # Auth — sem valor padrão: obrigatório vir de variável de ambiente (.env)
    SECRET_KEY: str
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30

    # Usuário administrador criado automaticamente no startup, se ainda não existir
    # ADMIN_PASSWORD é obrigatória e sem default: um valor fraco previsível aqui
    # criaria um admin com senha conhecida em qualquer deploy que esqueça o .env.
    ADMIN_EMAIL: str = "operador@campanha.com.br"
    ADMIN_PASSWORD: str
    ADMIN_TENANT_ID: str = "11111111-2222-3333-4444-555555555555"

    # Base GeoLite2-City (MaxMind) para localizar IPs suspeitos. Vazio = sem localização (ADR 040).
    GEOIP_DB_PATH: str = ""

    # Balcão Inteligente. A chave do HMAC do CPF vem só do ambiente (nunca do código) e sem ela o CPF
    # não é extraído nem gravado. Provedor de IA vazio = IA desligada; nenhum provedor real é embutido.
    BALCAO_CPF_HMAC_KEY: str = ""

    # Telefone e e-mail de lideranças são cifrados em repouso (Fernet). Chave só do ambiente.
    # Gerar: python -c "from cryptography.fernet import Fernet; print(Fernet.generate_key().decode())"
    CONTATOS_CHAVE_CIFRA: str = ""
    BALCAO_IA_PROVIDER: str = ""
    BALCAO_IA_MODEL: str = ""
    BALCAO_IA_API_KEY: str = ""
    BALCAO_IA_BASE_URL: str = ""

    # CORS - lista separada por vírgula das origens do frontend
    ALLOWED_ORIGINS: str = "http://localhost:3000"

    # E-mail (SMTP). Host vazio = envio desligado; em dev aponta para o Mailpit local (captura, nada sai).
    SMTP_HOST: str = ""
    SMTP_PORT: int = 1025
    SMTP_USER: str = ""
    SMTP_PASSWORD: str = ""
    SMTP_FROM: str = "DATAPOLIRS <nao-responda@datapoli.local>"

    @property
    def cors_origins(self) -> list[str]:
        return [origin.strip() for origin in self.ALLOWED_ORIGINS.split(",") if origin.strip()]

    @model_validator(mode="after")
    def exigir_chave_hmac_do_balcao(self):
        """Fora de desenvolvimento e de teste, a API não sobe sem a chave do HMAC do CPF (Balcão).
        Sem a chave o CPF seria ignorado em silêncio; falhar na partida torna a falta visível."""
        if self.ENVIRONMENT not in ("development", "test") and not self.BALCAO_CPF_HMAC_KEY:
            raise ValueError(
                "BALCAO_CPF_HMAC_KEY é obrigatória fora de development/test (defina no .env do ambiente)."
            )
        return self

    @model_validator(mode="after")
    def exigir_chave_de_cifra_dos_contatos(self):
        """Fora de desenvolvimento e de teste, a API não sobe sem a chave que cifra telefone e e-mail."""
        if self.ENVIRONMENT not in ("development", "test") and not self.CONTATOS_CHAVE_CIFRA:
            raise ValueError(
                "CONTATOS_CHAVE_CIFRA é obrigatória fora de development/test (defina no .env do ambiente)."
            )
        return self

    model_config = SettingsConfigDict(
        env_file=Path(__file__).resolve().parents[3] / ".env",
        env_file_encoding="utf-8",
        extra="ignore"
    )


settings = AppSettings()
