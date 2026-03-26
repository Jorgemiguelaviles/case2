SELECT user, host, authentication_string
FROM mysql.user;

DROP DATABASE Mastermind;

CREATE DATABASE Mastermind;

USE Mastermind;

CREATE TABLE usuario (
    id_usuario BINARY(16) PRIMARY KEY DEFAULT (UUID_TO_BIN(UUID())),
    nome VARCHAR(36) NOT NULL,
    email VARCHAR(36) NOT NULL,
    senha VARCHAR(255) NOT NULL,
    path_avatar VARCHAR(255),
    data_criacao TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE partida (
    id_partida BINARY(16) PRIMARY KEY DEFAULT (UUID_TO_BIN(UUID())),
    id_usuario BINARY(16) NOT NULL,
    tempo_partida TIMESTAMP NULL,
    pontuacao_final INT NULL, -- Mudei para INT para facilitar os gráficos
    max_rodada INT NOT NULL,  -- Mudei para INT
    dificuldade VARCHAR(36) NOT NULL,

    FOREIGN KEY (id_usuario) REFERENCES usuario(id_usuario)
);


CREATE TABLE gabarito (
    id_gabarito BINARY(16) PRIMARY KEY DEFAULT (UUID_TO_BIN(UUID())),
    id_partida BINARY(16) NOT NULL,
    posicao VARCHAR(2) NOT NULL,
    cor VARCHAR(36) NOT NULL,

    FOREIGN KEY (id_partida)
        REFERENCES partida(id_partida)
);


CREATE TABLE rodada (
    id_rodada BINARY(16) PRIMARY KEY DEFAULT (UUID_TO_BIN(UUID())),
    id_partida BINARY(16) NOT NULL,
    pretos VARCHAR(36) NOT NULL,
    brancos VARCHAR(36) NOT NULL,
    n_rodada VARCHAR(36) NOT NULL,

    FOREIGN KEY (id_partida)
        REFERENCES partida(id_partida)
);


CREATE TABLE tentativas_posicao (
    id_tentativa BINARY(16) PRIMARY KEY DEFAULT (UUID_TO_BIN(UUID())),
    id_rodada BINARY(16) NOT NULL,
    posicao VARCHAR(2) NOT NULL,
    cor VARCHAR(36) NOT NULL,

    FOREIGN KEY (id_rodada)
        REFERENCES rodada(id_rodada)
)









             USE Mastermind;

-- 1. Criando o Usuário (Jorge)
INSERT INTO usuario (id_usuario, nome, email, senha, path_avatar) 
VALUES (UUID_TO_BIN(UUID()), 'Jorge', 'jorge@email.com', 'senha_hash_aqui', 'https://api.dicebear.com/7.x/avataaars/svg?seed=Jorge');

-- Pegando o ID do Jorge para as próximas inserções (Simulando uma variável)
SET @jorge_id = (SELECT id_usuario FROM usuario WHERE nome = 'Jorge' LIMIT 1);

-- 2. Inserindo Partidas de Teste (Variação de Datas e Dificuldades)

-- Partida 1: Fácil - Vitória (Ontem)
INSERT INTO partida (id_partida, id_usuario, tempo_partida, pontuacao_final, max_rodada, dificuldade)
VALUES (UUID_TO_BIN(UUID()), @jorge_id, DATE_SUB(NOW(), INTERVAL 1 DAY), 850, 10, 'Fácil');

-- Partida 2: Médio - Vitória (Há 2 dias)
INSERT INTO partida (id_partida, id_usuario, tempo_partida, pontuacao_final, max_rodada, dificuldade)
VALUES (UUID_TO_BIN(UUID()), @jorge_id, DATE_SUB(NOW(), INTERVAL 2 DAY), 1200, 8, 'Médio');

-- Partida 3: Difícil - Derrota (Há 3 dias - pontuacao_final NULL)
INSERT INTO partida (id_partida, id_usuario, tempo_partida, pontuacao_final, max_rodada, dificuldade)
VALUES (UUID_TO_BIN(UUID()), @jorge_id, DATE_SUB(NOW(), INTERVAL 3 DAY), NULL, 6, 'Difícil');

-- Partida 4: Insano - Vitória (Hoje)
INSERT INTO partida (id_partida, id_usuario, tempo_partida, pontuacao_final, max_rodada, dificuldade)
VALUES (UUID_TO_BIN(UUID()), @jorge_id, NOW(), 2500, 4, 'Insano');

-- Partida 5: Fácil - Vitória (Mês Passado para testar gráfico mensal)
INSERT INTO partida (id_partida, id_usuario, tempo_partida, pontuacao_final, max_rodada, dificuldade)
VALUES (UUID_TO_BIN(UUID()), @jorge_id, DATE_SUB(NOW(), INTERVAL 35 DAY), 700, 10, 'Fácil');

-- 3. Criando um Gabarito para a última partida (Insano)
SET @partida_insana = (SELECT id_partida FROM partida WHERE dificuldade = 'Insano' LIMIT 1);

INSERT INTO gabarito (id_partida, posicao, cor) VALUES 
(@partida_insana, '1', '#FF0000'),
(@partida_insana, '2', '#00FF00'),
(@partida_insana, '3', '#0000FF'),
(@partida_insana, '4', '#FFFF00');

-- 4. Criando uma Rodada de exemplo para a partida insana
INSERT INTO rodada (id_rodada, id_partida, pretos, brancos, n_rodada)
VALUES (UUID_TO_BIN(UUID()), @partida_insana, '2', '1', '1');

SET @rodada_id = (SELECT id_rodada FROM rodada WHERE id_partida = @partida_insana LIMIT 1);

-- 5. Tentativas dessa rodada
INSERT INTO tentativas_posicao (id_rodada, posicao, cor) VALUES 
(@rodada_id, '1', '#FF0000'), -- Acertou cor e posição
(@rodada_id, '2', '#0000FF'), -- Cor certa, posição errada
(@rodada_id, '3', '#CCCCCC'), -- Errou
(@rodada_id, '4', '#FFFF00'); -- Acertou cor e posição