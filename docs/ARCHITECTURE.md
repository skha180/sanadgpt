# SANADGPT application architecture

```text
Browser (responsive templates)
        |
        v
Django URL dispatcher
        |
        +-- core: landing / workspace dashboard
        +-- accounts: registration / login / profile / settings
        +-- library: source catalogue CRUD + provenance metadata
        +-- research: question capture / history / record detail
        |
        v
Django ORM (SQLite for local development)
        |
        +-- auth.User ---- Profile
        +-- auth.User ---- KnowledgeSource
        +-- auth.User ---- ResearchQuestion

Future engine boundary (NOT IMPLEMENTED)
Question -> intent/language analysis -> hybrid retrieval -> evidence review
         -> citation validation -> response governance -> answer with sources
```

## Model summary
- `Profile`: institution, research interests, preferred language, email preference.
- `KnowledgeSource`: owner, source type, author, title, language, edition, rights basis, attachment/URL and review status.
- `ResearchQuestion`: owner, question, language, domain, workflow status and reserved engine response.

## Key design decisions
- User-scoped records and ownership checks in every detail/edit/delete view.
- A source's review status is not user-editable in the normal source form; it is controlled in Django admin.
- Source acquisition rights are recorded but not legally adjudicated by the software.
- The interface consistently labels the engine as not connected.
