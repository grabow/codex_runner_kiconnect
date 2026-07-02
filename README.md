# Codex Runner fuer KI:Connect

Dieses Repository richtet Codex CLI fuer den KI:Connect-Endpunkt ein.

Das Skript fragt nach:

- deinem KI:Connect API-Key
- dem Modellnamen; als funktionierender Standard ist `EA1_Labor_GPT-5.5` voreingestellt

Danach schreibt es die passende Codex-Konfiguration und startet Codex mit dem Profil `ki_con1`.

## Voraussetzungen

Du brauchst:

- Python
- Node.js mit `npm`
- `uv`
- Codex CLI
- einen KI:Connect API-Key

Das getestete Standardmodell ist:

```text
EA1_Labor_GPT-5.5
```

## Codex CLI installieren

Installiere Codex CLI mit `npm`:

```bash
npm install -g @openai/codex
```

Pruefe danach:

```bash
codex --version
```

Wenn der Befehl nicht gefunden wird, starte das Terminal neu.

## uv installieren

Falls `uv` noch nicht installiert ist:

macOS/Linux:

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

Windows PowerShell:

```powershell
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

Pruefe danach:

```bash
uv --version
```

## Repository herunterladen

Mit Git:

```bash
git clone https://github.com/grabow/codex_runner_kiconnect.git
cd codex_runner_kiconnect
```

Oder ueber GitHub als ZIP herunterladen, entpacken und im Terminal in den entpackten Ordner wechseln.

## Setup starten

Im Ordner dieses Repositories:

```bash
uv run python setup_codex_ki_con1.py
```

Das Skript fragt dann nach:

1. KI:Connect API-Key
2. Modellname

Beim Modellnamen wird `EA1_Labor_GPT-5.5` vorgeschlagen. Mit Enter uebernimmst du diesen getesteten Standard. Falls du einen anderen Modellnamen erhalten hast, kannst du ihn stattdessen eingeben.

## Was das Skript macht

Das Skript erstellt oder aktualisiert diese Dateien:

```text
~/.codex/config.toml
~/.codex/ki_con1.config.toml
```

Der Provider wird auf KI:Connect gesetzt:

```text
https://chat.kiconnect.nrw/api/v1
```

Das Profil heisst:

```text
ki_con1
```

Codex wird danach mit diesem Profil gestartet:

```bash
codex -p ki_con1
```

Vorhandene Config-Dateien werden vorher als Backup gesichert.

## Spaeter Codex starten

Nach dem ersten Setup reicht:

```bash
codex -p ki_con1
```

## Nur konfigurieren, nicht starten

Wenn du nur die Config schreiben willst:

```bash
uv run python setup_codex_ki_con1.py --no-launch
```

## Ohne kleines Eingabefenster

Falls das Eingabefenster nicht funktioniert oder du alles im Terminal eingeben willst:

```bash
uv run python setup_codex_ki_con1.py --no-gui
```

## Modell direkt angeben

```bash
uv run python setup_codex_ki_con1.py --model MODELLNAME
```

Beispiel:

```bash
uv run python setup_codex_ki_con1.py --model EA1_Labor_GPT-5.5
```

## API-Key nicht weitergeben

Der KI:Connect API-Key ist persoenlich. Gib ihn nicht weiter und lade ihn nicht in GitHub hoch.
