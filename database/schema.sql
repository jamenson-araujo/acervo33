CREATE DATABASE IF NOT EXISTS acervo33
CHARACTER SET utf8mb4
COLLATE utf8mb4_unicode_ci;

USE acervo33;

-- 1. Tabela de Artistas
CREATE TABLE IF NOT EXISTS artistas (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nome VARCHAR(100) NOT NULL,
    nacionalidade VARCHAR(50) NULL
) ENGINE=InnoDB;

-- 2. Tabela de Álbuns
CREATE TABLE IF NOT EXISTS albuns (
    id INT AUTO_INCREMENT PRIMARY KEY,
    titulo VARCHAR(150) NOT NULL,
    ano_lancamento INT NULL,
    artista_id INT NOT NULL,
    CONSTRAINT fk_album_artista
        FOREIGN KEY (artista_id) REFERENCES artistas(id)
        ON DELETE RESTRICT
) ENGINE=InnoDB;

-- 3. Tabela de Músicas (Faixas)
CREATE TABLE IF NOT EXISTS musicas (
    id INT AUTO_INCREMENT PRIMARY KEY,
    titulo VARCHAR(150) NOT NULL,
    faixa_numero INT NOT NULL,
    favorita TINYINT(1) DEFAULT 0,
    album_id INT NOT NULL,
    CONSTRAINT fk_musica_album
        FOREIGN KEY (album_id) REFERENCES albuns(id)
        ON DELETE CASCADE
) ENGINE=InnoDB;

-- 4. Tabela de Mídias Físicas
CREATE TABLE IF NOT EXISTS midias_fisicas (
    id INT AUTO_INCREMENT PRIMARY KEY,
    tipo VARCHAR(50) NOT NULL,
    estado_conservacao VARCHAR(50) NULL,
    album_id INT NOT NULL,
    CONSTRAINT fk_midia_album
        FOREIGN KEY (album_id) REFERENCES albuns(id)
        ON DELETE CASCADE
) ENGINE=InnoDB;