# Läslistan – testprojekt (G)

Det här repot är min inlämning för examinationsdelen i kursen. Jag har testat webbappen [Läslistan](https://tap-ht25-testverktyg.github.io/exam/) med Python i backend och Behave + Playwright mot frontend.


## Vad jag har testat

### Backend (pytest, TDD)

Jag har byggt klasserna `BookStore` och `FavoriteBooks` och skrivit tester först, sedan kod.

- **FavoriteBooks** – `add` och `remove` (enhetstester)
- **BookStore** – `addBook` och `toggleFavorite` (enhetstester)
- **Integrationstester** – att `BookStore` och `FavoriteBooks` funkar ihop (lägga till bok, favoritmarkera, ta bort favorit)

### Frontend (Behave + Playwright)

E2E-testerna körs headless. 
Jag använder `data-testid` från sidan där det går, t.ex. `star-{titel}` och `add-input-title`.

- **Navigation** – Katalog, Lägg till bok, Mina böcker
- **Katalog** – böcker syns, går att favoritmarkera och ta bort markering
- **Lägg till bok** – fylla i titel/författare och se boken i katalogen
- **Mina böcker** – favoriter visas, tom lista när man inte valt något

User stories finns i `STORIES.md` och teorifrågorna i `ANSWERS.md`.

## Kom igång

Python 3.10+  och Git.

Skapa venv och installera paket:

```bash
python -m venv .venv
```

Aktivera venv:

- **Windows (PowerShell):** `.venv\Scripts\Activate.ps1`
- **Mac/Linux:** `source .venv/bin/activate`

Sedan:

```bash
pip install -r requirements.txt
playwright install chromium
```

## Köra testerna

Stå i projektets rotmapp med venv aktiverat:

```bash
pytest
behave
```

Allt ska bli grönt. Om `behave` kraschar på Windows med Unicode-fel (hände mig ibland), kör först:

```powershell
$env:PYTHONIOENCODING='utf-8'
$env:PYTHONUTF8='1'
behave
```

## Mappstruktur (ungefär)

```
src/                 # Backend-kod + features/steps för Behave
tests/unit/          # Enhetstester
tests/integration/   # Integrationstester
.github/workflows/   # CI kör pytest + behave vid push till main
```
