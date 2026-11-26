# SANADGPT — Django Research Workspace

A mobile-first Django foundation for the SANADGPT research project. This release includes account management, a personal source catalogue, research-question records, settings, admin and a responsive dark emerald/gold interface.

> **Important:** The Islamic knowledge retrieval / RAG / language-model engine is intentionally not implemented. Saving a question does not produce a religious answer or fatwa. Sources are user-entered and unverified by default. Do not treat this prototype as a religious authority.

## Requirements
- Python 3.14.9 (recommended for your current setup); Django 5.2.8+ supports Python 3.14
- pip

## Windows quick start (Python 3.14)
Open PowerShell or Command Prompt in the extracted `SANADGPT` folder.

```powershell
py -3.14 -m pip install --upgrade pip
py -3.14 -m pip install -r requirements.txt
py -3.14 manage.py migrate
py -3.14 manage.py createsuperuser
py -3.14 manage.py runserver
```

Open http://127.0.0.1:8000/ . Admin: http://127.0.0.1:8000/admin/ . You can also double-click `setup.bat` for dependency installation and migrations, then `run.bat` to start the server.

This quick start installs Django into the selected Python 3.14 environment. For a separate project environment, create and activate `.venv` first, then use `python -m pip install -r requirements.txt` and `python manage.py ...` instead.

## Included pages
- Public landing page
- Register, login, logout, password reset/change
- Authenticated dashboard
- Profile and settings
- Knowledge library: list, search, filter, add, edit, detail, delete, file attachment
- Research: ask/save question, history, detail and delete
- Django admin for profiles, sources and research records

## Apps
- `core`: landing page and dashboard
- `accounts`: profile model, registration and preferences
- `library`: provenance-aware knowledge-source catalogue
- `research`: saved research questions and engine integration placeholder
- `config`: Django settings and URL routing

## Data and integrity rules
1. Every library record belongs to its owner.
2. New knowledge sources are `unreviewed` by default.
3. The owner can manage only their own sources and research questions.
4. The prototype does not claim a source is authentic or a scholarly view is verified.
5. Preserve original files and confirm copyright / licence / permission before importing source texts.
6. Do not store private user data or confidential scholar interview material without a defined consent and retention process.

## Engine integration seam
`research.models.ResearchQuestion` stores the user's question, language, domain and status. `engine_response` is reserved for a future validated response. The next phase should add separate services for query understanding, corpus retrieval, reranking, evidence assembly, citation validation, abstention and response generation. Do not put model calls directly inside Django views.

## Current limitations
- SQLite is used for local development; PostgreSQL should be configured before production or larger-scale corpus work.
- Email uses Django's console backend; password reset links appear in the runserver terminal. Configure a real email provider before deployment.
- Uploaded files are stored locally under `media/`; production requires private object storage, file validation, limits and backups.
- No corpus ingestion, OCR, tokenization, embeddings, vector search, RAG, fatwa generation, scholar review workflow or automated source verification is included yet.
- Google Fonts are loaded remotely; system fallbacks are included.

## Tests
Run `python manage.py test` or double-click `test.bat`.

## Production checklist
Set a strong `SECRET_KEY`, `DEBUG=False`, correct `ALLOWED_HOSTS`, HTTPS, secure cookies, PostgreSQL, configured email, private file storage, backups, logging, dependency review and an explicit privacy/retention policy. Run `python manage.py check --deploy`.
