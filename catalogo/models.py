from django.db import models


class Artista(models.Model):
    nome = models.CharField(max_length=100, verbose_name="Nome do Artista")
    nacionalidade = models.CharField(max_length=50, blank=True, null=True, verbose_name="Nacionalidade")

    class Meta:
        db_table = 'artistas'
        managed = False
        verbose_name = 'Artista'
        verbose_name_plural = 'Artistas'
        ordering = ['nome']

    def __str__(self):
        return self.nome


class Album(models.Model):
    titulo = models.CharField(max_length=150, verbose_name="Título do Álbum")
    ano_lancamento = models.IntegerField(blank=True, null=True, verbose_name="Ano de Lançamento")
    artista = models.ForeignKey(
        Artista,
        on_delete=models.RESTRICT,
        db_column='artista_id',
        related_name='albuns',
        verbose_name="Artista"
    )

    class Meta:
        db_table = 'albuns'
        managed = False
        verbose_name = 'Álbum'
        verbose_name_plural = 'Álbuns'
        ordering = ['titulo']

    def __str__(self):
        return f"{self.titulo} ({self.artista.nome})"


class Musica(models.Model):
    titulo = models.CharField(max_length=150, verbose_name="Título da Música")
    faixa_numero = models.IntegerField(verbose_name="Nº da Faixa")
    favorita = models.BooleanField(default=False, verbose_name="Favorita?")
    album = models.ForeignKey(
        Album,
        on_delete=models.CASCADE,
        db_column='album_id',
        related_name='musicas',
        verbose_name="Álbum"
    )

    class Meta:
        db_table = 'musicas'
        managed = False
        verbose_name = 'Música'
        verbose_name_plural = 'Músicas'
        ordering = ['faixa_numero']

    def __str__(self):
        return f"{self.faixa_numero}. {self.titulo}"


class MidiaFisica(models.Model):
    TIPOS_MIDIA = [
        ('Vinil', 'Disco de Vinil (LP)'),
        ('CD', 'CD'),
        ('Cassete', 'Fita Cassete'),
        ('Outro', 'Outro Formato'),
    ]

    tipo = models.CharField(max_length=50, choices=TIPOS_MIDIA, verbose_name="Tipo de Mídia")
    estado_conservacao = models.CharField(max_length=50, blank=True, null=True, verbose_name="Estado de Conservação")
    album = models.ForeignKey(
        Album,
        on_delete=models.CASCADE,
        db_column='album_id',
        related_name='midias',
        verbose_name="Álbum"
    )

    class Meta:
        db_table = 'midias_fisicas'
        managed = False
        verbose_name = 'Mídia Física'
        verbose_name_plural = 'Mídias Físicas'

    def __str__(self):
        return f"{self.tipo} - {self.album.titulo}"