"""Backfill da cifra de telefone e e-mail de lideranças (R4, fase Backfill).

Cifra os registros que ainda não têm a forma cifrada. Não apaga nada: a forma em claro fica.
É idempotente: rodar de novo só pega o que sobrou.

Uso (com CONTATOS_CHAVE_CIFRA e DATABASE_URL no ambiente):
    python -m scripts.cifrar_contatos_liderancas --dry-run
    python -m scripts.cifrar_contatos_liderancas
"""
import argparse
import asyncio

import asyncpg

from app.core.cifra_contatos import cifrarContato
from app.core.config import settings

LOTE = 200


async def executar(dry_run: bool) -> int:
    if not settings.CONTATOS_CHAVE_CIFRA:
        raise SystemExit("CONTATOS_CHAVE_CIFRA ausente: nada a cifrar.")
    conexao = await asyncpg.connect(dsn=settings.DATABASE_URL)
    total = 0
    try:
        pendentes = await conexao.fetchval(
            """
            SELECT count(*) FROM tb_gabinete_liderancas
            WHERE (nr_telefone IS NOT NULL AND nr_telefone_cifrado IS NULL)
               OR (ds_email IS NOT NULL AND ds_email_cifrado IS NULL);
            """
        )
        print(f"Registros com contato sem forma cifrada: {pendentes}")
        if dry_run:
            return 0
        while True:
            linhas = await conexao.fetch(
                """
                SELECT id_lideranca, nr_telefone, ds_email FROM tb_gabinete_liderancas
                WHERE (nr_telefone IS NOT NULL AND nr_telefone_cifrado IS NULL)
                   OR (ds_email IS NOT NULL AND ds_email_cifrado IS NULL)
                ORDER BY id_lideranca
                LIMIT $1;
                """,
                LOTE,
            )
            if not linhas:
                break
            async with conexao.transaction():
                for linha in linhas:
                    await conexao.execute(
                        """
                        UPDATE tb_gabinete_liderancas
                        SET nr_telefone_cifrado = COALESCE(nr_telefone_cifrado, $2),
                            ds_email_cifrado = COALESCE(ds_email_cifrado, $3)
                        WHERE id_lideranca = $1;
                        """,
                        linha["id_lideranca"],
                        cifrarContato(linha["nr_telefone"]),
                        cifrarContato(linha["ds_email"]),
                    )
                    total += 1
        print(f"Cifrados: {total}")
        return total
    finally:
        await conexao.close()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--dry-run", action="store_true", help="só conta, sem gravar")
    args = parser.parse_args()
    asyncio.run(executar(args.dry_run))
