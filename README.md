# Jóga Permanentky

Webová aplikace pro správu jógových permanentek a evidenci docházky.

## Soubory

| Soubor | Popis |
|---|---|
| `index.html` | Hlavní aplikace (SPA, HTML + CSS + JS) |
| `server.py` | Python HTTP server — slouží appce a ukládá data |
| `start.command` | Spouštěč serveru na Macu (dvojklik) |
| `yoga_data.json` | Data aplikace (vytvoří se automaticky) |
| `yoga_passes.py` | Původní CLI skript (archiv, nepoužívá se) |
| `passes.csv` | Původní data z CLI skriptu |

## Spuštění

```bash
python3 server.py
# nebo dvojklik na start.command
```

Server běží na portu **8080**:
- Mac: http://localhost:8080
- iPhone (stejná WiFi): http://192.168.x.x:8080

## Git

**Repozitář:** https://github.com/PetrZahalka/joga-permanentka
**Remote:** `git@github.com:PetrZahalka/joga-permanentka.git` (SSH)
**Větev:** `main`
**GitHub Pages:** https://petrzahalka.github.io/joga-permanentka/

### Základní příkazy

```bash
# Zjistit stav
git status

# Uložit změny
git add index.html
git commit -m "feat: popis změny"
git push

# Stáhnout změny
git pull
```

### Co se verzuje (a co ne)

Verzuje se:
- `index.html`
- `server.py`
- `start.command`
- `README.md`

**Nezverzuje se** (lokální/citlivá data):
- `yoga_data.json` — data aplikace
- `passes.csv` — původní data
- `*.bak_*` — zálohy

### .gitignore

Pokud chceš explicitně vyloučit datové soubory:

```
yoga_data.json
*.bak_*
passes.csv
__pycache__/
.DS_Store
```

## GitHub Pages

Appka je dostupná online na:
**https://petrzahalka.github.io/joga-permanentka/**

Při otevření přes GitHub Pages se data ukládají do `localStorage` v prohlížeči (každé zařízení zvlášť). Pro sdílení dat mezi Macem a iPhonem použij buď:
- **Python server** na Macu (doporučeno, stejná WiFi)
- **JSONBin.io** (nastavení v záložce Přehled → Úložiště)
