# django-todo

Prosta lista zadan w Django: dodawanie, odhaczanie i usuwanie zadan, plus panel admina.

## Uruchomienie

```
uv sync
cp .env.example .env        # i wpisz w DJANGO_SECRET_KEY losowy ciag
uv run python manage.py migrate
uv run python manage.py runserver
```

Strona: http://127.0.0.1:8000/  
Admin: http://127.0.0.1:8000/admin/ (najpierw `uv run python manage.py createsuperuser`)

Losowy klucz: `uv run python -c "import secrets; print(secrets.token_urlsafe(50))"`

## Testy

```
uv run python manage.py test
```

## Struktura

- `config/` - ustawienia projektu i glowne adresy URL
- `todo/models.py` - model `Task` (tytul, zrobione, data utworzenia)
- `todo/views.py` - lista + dodawanie, przelaczanie i usuwanie (tylko POST)
- `todo/templates/todo/task_list.html` - jedyny szablon
