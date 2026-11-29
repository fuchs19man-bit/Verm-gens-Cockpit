# Vermögens-Cockpit

Persönliche Web-App (PWA): Depot, Live-Kurse für Krypto, News, Watchlist und Wochenberichte für Aktien, ETFs und Krypto.

- **Läuft direkt im Browser**, ohne claude.ai davor. Auf dem iPhone in Safari: Teilen → „Zum Home-Bildschirm“.
- **Depot** wird nur auf dem eigenen Gerät gespeichert (localStorage). Sicherung über „Depot exportieren“.
- **`data.json`** enthält nur öffentliche Marktinfos (Watchlist, News, Wochenberichte). Diese Datei wird jeden Sonntag von einer Claude-Aufgabe aktualisiert.
- **Krypto-Kurse** live über die öffentliche CoinGecko-API (alle 30 s, Ersatzquelle Coinbase für Bitcoin).
- **Eigene Watchlist-Werte** werden nur auf dem eigenen Gerät gespeichert.

Keine Anlageberatung im rechtlichen Sinn.
- **Berater:** Fragen gehen mit eigenem Claude-API-Schlüssel direkt an Claude (Websuche inklusive). Der Schlüssel und der Frageverlauf bleiben nur auf dem Gerät. Ohne Schlüssel öffnet „In Claude fragen“ die Frage in claude.ai.
