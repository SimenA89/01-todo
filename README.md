# Django TODO Applikasjon

En enkel TODO-applikasjon bygget med Django som lar deg opprette, redigere, slette og markere TODOs som løst.

## Funksjoner

- ✅ Opprett, rediger og slett TODOs
- 📅 Tildel forfallsdatoer
- ✓ Marker TODOs som løst/uløst
- ⚠️ Viser varsel for forfalte TODOs
- 🎨 Moderne og responsiv UI med Bootstrap

## Installasjon

### Med uv (anbefalt)

1. Installer uv hvis du ikke har det:
```bash
# Windows (PowerShell)
powershell -c "irm https://astral.sh/uv/install.ps1 | iex"

# macOS/Linux
curl -LsSf https://astral.sh/uv/install.sh | sh
```

2. Installer avhengigheter:
```bash
uv sync
```

3. Aktiver virtual environment:
```bash
# Windows
.venv\Scripts\Activate.ps1

# macOS/Linux
source .venv/bin/activate
```

### Med pip (alternativ)

1. Opprett virtual environment:
```bash
python -m venv venv
```

2. Aktiver virtual environment:
```bash
# Windows
venv\Scripts\activate

# macOS/Linux
source venv/bin/activate
```

3. Installer avhengigheter:
```bash
pip install -r requirements.txt
```

## Oppsett

1. Kjør migrasjoner for å opprette databasen:
```bash
python manage.py migrate
```

2. (Valgfritt) Opprett en superbruker for admin-panelet:
```bash
python manage.py createsuperuser
```

## Kjøring

Start utviklingsserveren:
```bash
python manage.py runserver
```

Åpne nettleseren og gå til:
- Hovedside: http://127.0.0.1:8000/
- Admin-panel: http://127.0.0.1:8000/admin/

## Bruk

- **Opprett TODO**: Klikk på "Ny TODO" og fyll ut skjemaet
- **Rediger TODO**: Klikk på "Rediger" på en TODO
- **Marker som løst**: Klikk på "Marker løst" på en TODO
- **Slett TODO**: Klikk på "Slett" og bekreft

## Prosjektstruktur

```
todo-app/
├── manage.py
├── requirements.txt
├── pyproject.toml
├── todo_project/          # Django-prosjektinnstillinger
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
└── todos/                 # TODO-applikasjonen
    ├── models.py          # Todo-modell
    ├── views.py           # Views for CRUD-operasjoner
    ├── forms.py           # Django-skjemaer
    ├── admin.py           # Admin-konfigurasjon
    ├── urls.py            # URL-routing
    └── templates/         # HTML-templates
        └── todos/
            ├── base.html
            ├── todo_list.html
            ├── todo_form.html
            └── todo_confirm_delete.html
```

## Teknologier

- Django 5.0+
- Bootstrap 5.3 (for UI)
- SQLite (standard database)


