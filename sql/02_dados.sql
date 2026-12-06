
TRUNCATE TABLE historico_movimentacao, ferramenta, local RESTART IDENTITY CASCADE;

INSERT INTO local (nome_local) VALUES
    ('Oficina'),
    ('Maleta Box'),
    ('Maleta Apoio'),
    ('Box')
ON CONFLICT (nome_local) DO NOTHING;

INSERT INTO ferramenta (nome, categoria, estado, id_local) VALUES
    ('Jogo de Chaves Combinadas', 'Chaves Manuais', 'Padrao', 3),
    ('Multimetro Digital', 'Eletrica e Eletronica', 'Padrao', 4),
    ('Esmerilhadeira 02', 'Corte e Desbaste', 'Danificada', 1),
    ('Paquimetro 01', 'Metrologia', 'Padrao', 4),
    ('Alicate de Pressao 01', 'Alicates', 'Padrao', 3);

INSERT INTO historico_movimentacao (id_ferramenta, id_local_origem, id_local_destino, responsavel) VALUES
    (4, 1, 4, 'Ludmila (Freio)'),
    (1, 1, 3, 'Alicia (Motor)'),
    (2, NULL, 4, 'Cadastro inicial'),
    (3, NULL, 1, 'Cadastro inicial'),
    (5, NULL, 3, 'Cadastro inicial');
