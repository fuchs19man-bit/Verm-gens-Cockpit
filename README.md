# Vermögens-Cockpit

Persönliche Web-App (PWA) für Depot, Bitcoin-Live-Kurs, News und Watchlist zu Bitcoin, Anthropic, Eli Lilly, NVIDIA und einem Welt-ETF.

- **Läuft direkt im Browser**, ohne claude.ai davor. Auf dem iPhone in Safari: Teilen → „Zum Home-Bildschirm“.
- **Depot** wird nur auf dem eigenen Gerät gespeichert (localStorage). Sicherung über „Depot exportieren“.
- **`data.json`** enthält nur öffentliche Marktinfos (Watchlist, News, Wochenberichte). Diese Datei wird jeden Sonntag von einer Claude-Aufgabe aktualisiert.
- **Bitcoin-Kurs** live über die öffentliche CoinGecko-API.

Keine Anlageberatung im rechtlichen Sinn.
