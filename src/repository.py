from src.database import get_connection


class OficinaRepository:
    #locais
    def listar_locais(self):
        with get_connection() as conn, conn.cursor() as cur:
            cur.execute("SELECT id_local, nome_local FROM local ORDER BY id_local;")
            return cur.fetchall()

    def criar_local(self, nome_local: str) -> int:
        with get_connection() as conn, conn.cursor() as cur:
            cur.execute(
                "INSERT INTO local (nome_local) VALUES (%s) RETURNING id_local;",
                (nome_local,),
            )
            return cur.fetchone()[0]

    #ferramentas
    def listar_ferramentas(self, id_local: int | None = None, estado: str | None = None):
        query = """
            SELECT f.id_ferramenta, f.nome, f.categoria, f.estado, l.nome_local
            FROM ferramenta f
            JOIN local l ON f.id_local = l.id_local
            WHERE (%s IS NULL OR f.id_local = %s)
              AND (%s IS NULL OR f.estado = %s)
            ORDER BY f.id_ferramenta;
        """
        with get_connection() as conn, conn.cursor() as cur:
            cur.execute(query, (id_local, id_local, estado, estado))
            return cur.fetchall()

    def buscar_ferramenta_por_id(self, id_ferramenta: int):
        query = """
            SELECT f.id_ferramenta, f.nome, f.categoria, f.estado, f.id_local, l.nome_local
            FROM ferramenta f
            JOIN local l ON f.id_local = l.id_local
            WHERE f.id_ferramenta = %s;
        """
        with get_connection() as conn, conn.cursor() as cur:
            cur.execute(query, (id_ferramenta,))
            return cur.fetchone()

    def cadastrar_ferramenta(
        self, nome: str, categoria: str, estado: str, id_local: int, responsavel: str
    ) -> int:
        with get_connection() as conn, conn.cursor() as cur:
            cur.execute(
                """
                INSERT INTO ferramenta (nome, categoria, estado, id_local)
                VALUES (%s, %s, %s, %s)
                RETURNING id_ferramenta;
                """,
                (nome, categoria, estado, id_local),
            )
            id_ferramenta = cur.fetchone()[0]

            # Registra entrada inicial no histórico (origem = NULL)
            cur.execute(
                """
                INSERT INTO historico_movimentacao
                    (id_ferramenta, id_local_origem, id_local_destino, responsavel)
                VALUES (%s, NULL, %s, %s);
                """,
                (id_ferramenta, id_local, responsavel),
            )
            return id_ferramenta

    def atualizar_estado(self, id_ferramenta: int, novo_estado: str) -> bool:
        with get_connection() as conn, conn.cursor() as cur:
            cur.execute(
                "UPDATE ferramenta SET estado = %s WHERE id_ferramenta = %s;",
                (novo_estado, id_ferramenta),
            )
            return cur.rowcount > 0

    #historico
    def movimentar_ferramenta(
        self, id_ferramenta: int, id_local_destino: int, responsavel: str
    ):
        with get_connection() as conn, conn.cursor() as cur:
            cur.execute(
                "SELECT id_local, estado FROM ferramenta WHERE id_ferramenta = %s FOR UPDATE;",
                (id_ferramenta,),
            )
            row = cur.fetchone()
            if not row:
                raise ValueError("Ferramenta nao encontrada.")

            id_local_origem, estado = row

            if estado == "Danificada":
                raise ValueError(
                    "Ferramenta danificada não pode ser movimentada. "
                    "Atualize o estado para Padrão antes."
                )
                
            if id_local_origem == id_local_destino:
                raise ValueError("A ferramenta já esta neste local.")

            cur.execute(
                "UPDATE ferramenta SET id_local = %s WHERE id_ferramenta = %s;",
                (id_local_destino, id_ferramenta),
            )
            cur.execute(
                """
                INSERT INTO historico_movimentacao
                    (id_ferramenta, id_local_origem, id_local_destino, responsavel)
                VALUES (%s, %s, %s, %s);
                """,
                (id_ferramenta, id_local_origem, id_local_destino, responsavel),
            )

    def listar_historico(self, id_ferramenta: int | None = None):
        query = """
            SELECT h.id_movimentacao,
                   f.nome AS ferramenta,
                   COALESCE(lo.nome_local, 'Cadastro Inicial') AS origem,
                   ld.nome_local AS destino,
                   h.data_movimentacao,
                   h.responsavel
            FROM historico_movimentacao h
            JOIN ferramenta f ON h.id_ferramenta = f.id_ferramenta
            LEFT JOIN local lo ON h.id_local_origem = lo.id_local
            JOIN local ld ON h.id_local_destino = ld.id_local
            WHERE (%s IS NULL OR h.id_ferramenta = %s)
            ORDER BY h.data_movimentacao DESC;
        """
        with get_connection() as conn, conn.cursor() as cur:
            cur.execute(query, (id_ferramenta, id_ferramenta))
            return cur.fetchall()
