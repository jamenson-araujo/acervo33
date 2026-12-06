from django.contrib import admin
from .models import Artista, Album, Musica, MidiaFisica



class MusicaInline(admin.TabularInline):
    model = Musica
    extra = 1
    fields = ('faixa_numero', 'titulo', 'favorita')



class MidiaFisicaInline(admin.TabularInline):
    model = MidiaFisica
    extra = 1
    fields = ('tipo', 'estado_conservacao')


@admin.register(Artista)
class ArtistaAdmin(admin.ModelAdmin):
    list_display = ('id', 'nome', 'nacionalidade')
    search_fields = ('nome', 'nacionalidade')


@admin.register(Album)
class AlbumAdmin(admin.ModelAdmin):
    list_display = ('id', 'titulo', 'artista', 'ano_lancamento')
    list_filter = ('artista', 'ano_lancamento')
    search_fields = ('titulo', 'artista__nome')
    inlines = [MusicaInline, MidiaFisicaInline]