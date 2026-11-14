CREATE TABLE IF NOT EXISTS local (
    id_local SERIAL PRIMARY KEY,
    nome_local VARCHAR(100) UNIQUE NOT NULL
);

CREATE TABLE IF NOT EXISTS ferramenta (
    id_ferramenta SERIAL PRIMARY KEY,
    nome VARCHAR(100) NOT NULL,
    categoria VARCHAR(60) NOT NULL,
    estado VARCHAR(20) NOT NULL DEFAULT 'Padrao'
        CHECK (estado IN ('Padrao', 'Danificada')),
    id_local INTEGER NOT NULL REFERENCES local(id_local) ON DELETE RESTRICT
);

CREATE TABLE IF NOT EXISTS historico_movimentacao (
    id_movimentacao SERIAL PRIMARY KEY,
    id_ferramenta INTEGER NOT NULL REFERENCES ferramenta(id_ferramenta) ON DELETE CASCADE,
    id_local_origem INTEGER REFERENCES local(id_local) ON DELETE RESTRICT,
    id_local_destino INTEGER NOT NULL REFERENCES local(id_local) ON DELETE RESTRICT,
    data_movimentacao TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    responsavel VARCHAR(100) NOT NULL
);

CREATE INDEX IF NOT EXISTS idx_ferramenta_local ON ferramenta (id_local);
CREATE INDEX IF NOT EXISTS idx_historico_ferramenta ON historico_movimentacao (id_ferramenta);