# Antworten und Entscheide zum Umbaukonzept

Quelle der Entscheide zu `umbaukonzept.md`. Neue Entscheide werden hier nummeriert eingetragen.

## Entscheide

| Nr | Thema | Entscheid | Datum |
|---|---|---|---|
| 1 | Dokumentformat | Konzept plus Entscheidungsliste (diese Datei), kein ADR-Ordner | 2026-12-04 |
| 2 | Backup des Ist-Standes | Voll: Git-Tag und Archiv-Branch, Dump und Media per restic, Image-Tags behalten, Restore-Test | 2026-12-04 |
| 3 | Reihenfolge nach der Migration | Inhaltsmodell, dann PDF-Pilot, Admin, Radio, Audio | 2026-12-04 |
| 4 | Board | Stories im Repo `mycv`, eigenes GitHub-Project | 2026-12-04 |
| 5 | Zeitpunkt | Der Umbau beginnt nach Abschluss der Serverkonsolidierung | 2026-12-04 |
| 6 | PDF | Komplett neu, Design an der Website orientiert, Einseiter zusätzlich zur erweiterten Version, Pilot in mehreren Iterationen | 2026-12-04 |
| 7 | Admin | Komplett überarbeitet, Bedienung und UI vereinheitlichen und stark vereinfachen | 2026-12-04 |
| 8 | Audio | Zusammenhängender, flüssiger, unterhaltsamer Text ohne Wiederholungen, gemeinsam mit dem vollständigen Inhalt erarbeitet | 2026-12-04 |
| 9 | Radio (Pilot) | Layout G1, Bahnen aus G3, Startseite wie G2, Name "Radio bynico.ch", "Zeitreise Podcast", Ansage "Podcast Nummer N" nur im Automatikmodus, Manuell ohne Stimme und Rauschen | 2026-12-04 |

## Offene Punkte

Jeder Punkt wartet auf Nicolas. Der Vorschlag ist nur eine Empfehlung.

| Nr | Frage | Vorschlag |
|---|---|---|
| O1 | Wie weit ist die Serverkonsolidierung (Phase 1 mycv ff.), und ab wann darf der Umbau starten? | Start nach Freigabe in `infra` |
| O2 | Gestalt des Inhaltsmodells: Kapitel als zentrale Einheit mit Sprechtext, Sichtbarkeit und Medien? Bleiben die heutigen Tabellen (zum Beispiel `Experience`, `Education`) bestehen oder gehen sie im Kapitelmodell auf? | Kapitelmodell, Altdaten per Datenmigration |
| O3 | Admin-Technik: eigene Vue-Oberfläche neu aufbauen oder Django-Admin erweitern? Zuerst ein klickbarer Pilot der Bedienung? | Vue weiterführen, erst Pilot |
| O4 | Endgültige Farbpalette und Display-Look des Radios? Was passiert mit Dog, Virus, Power und der bisherigen Startseite? | Pilot-Auswahl abwarten, keine Vorentscheidung |
| O5 | Umfang der Bewerbungsprofile (Auswahl und Reihenfolge pro Bewerbung, Link mit Schlüssel)? | Zuerst nur Auswahl von Kapiteln und Fähigkeiten |
| O6 | Bleibt WeasyPrint die PDF-Engine, wenn der Pilot dort sauber rendert? | Ja, im Pilot prüfen |
| O7 | Bleibt der PDF-Export staff-only, oder sollen Besucher mit Schlüssel den Einseiter laden dürfen? | Staff-only beibehalten |
| O8 | Parallelbetrieb unter einer Test-Subdomain bis zur Umschaltung (Abstimmung mit `infra`, DNS bei Infomaniak)? | Ja, wenn der Server es zulässt |
| O9 | Audio auch auf Englisch (Kosten, zweiter Text)? | Zuerst Deutsch |
| O10 | Cookiefreie Statistik (gehörte Stationen und Folgen)? | Später entscheiden |
| O11 | Regelmässiger JSON-Export der Inhalte in ein privates Repo? | Später entscheiden |
