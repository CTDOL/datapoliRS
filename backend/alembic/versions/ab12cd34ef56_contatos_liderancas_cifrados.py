"""Contatos de lideranças cifrados — fase Expand (R4).

Acrescenta colunas cifradas ao lado das em claro. Nenhum dado é apagado nem alterado aqui.
A escrita passa a gravar as duas formas; o backfill dos registros antigos é o script
scripts/cifrar_contatos_liderancas.py, rodado pelo operador com a chave no ambiente.

Rollback: downgrade remove só as colunas novas. As em claro continuam intactas.
"""
from typing import Sequence, Union

from alembic import op

revision: str = "ab12cd34ef56"
down_revision: Union[str, Sequence[str], None] = "z6d7e8f9a0b1"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.execute("""
        ALTER TABLE tb_gabinete_liderancas
            ADD COLUMN IF NOT EXISTS nr_telefone_cifrado TEXT,
            ADD COLUMN IF NOT EXISTS ds_email_cifrado TEXT;
    """)


def downgrade() -> None:
    op.execute("""
        ALTER TABLE tb_gabinete_liderancas
            DROP COLUMN IF EXISTS nr_telefone_cifrado,
            DROP COLUMN IF EXISTS ds_email_cifrado;
    """)
