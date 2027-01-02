# peBs Update-Überwachung – Hinweise für die Arbeit am Repo

**Erster Schritt bei jeder Änderung** (Regel des Nutzers vom 2.1.2027): die Prüfliste durchgehen – `docs/pruefliste.md` im Repo
peBs-ha-assistent. Sind alle festen Regeln in dieser Karte enthalten und richtig umgesetzt, und stimmen die Hilfetexte hinter dem
Fragezeichen noch? Was fehlt oder falsch ist, gleich mit ändern und ihm danach sagen. Schnellprüfung (zeigt nur Abweichungen):
`python werkzeuge/karten_pruefen.py <Repo-Ordner>` im Repo peBs-ha-assistent.

| Thema | Datei (in `custom_components/pebs_update_ueberwachung/`) |
|---|---|
| Pakete erkennen, Feed lesen, offene Prüfungen, Vorschläge prüfen, Zählung | `logik.py` (ohne Home Assistant) |
| Zustände beim Abhaken, Schlüssel für den Verbund | `hinweise.py` (wie in den anderen peBs-Integrationen) |
| Abruf, Reparaturen, Protokoll, Code-Suche, Speicher | `kern.py` |
| Dienste, Websocket, Karte anmelden | `__init__.py`, `services.yaml`, `translations/` |
| Sensoren | `sensor.py` |
| Karte | `frontend/pebs-update-ueberwachung-karte.js` |
| Text der geplanten Claude-Aufgabe / ausführlicher Ablauf | `anweisung/aufgabe.md` / `anweisung/arbeitsanweisung.md` |

- **Version** steht dreimal gleich: `manifest.json`, `const.py`, Karte. Push auf `main` mit neuer Nummer erzeugt Tag und Release von selbst. Commit-Betreff `x.y.z: Was ist neu`, darunter auf Deutsch, was sich ändert. Nie von Hand taggen. Danach im Marketplace `update_information` und `download`; den Neustart nicht selbst auslösen, sondern in die Neustart-Zentrale eintragen (`pebs_logs_auswertung.neustart`: vor der Installation `aktion: arbeite`, danach `aktion: wunsch`) – Regel des Nutzers seit 29.12.2026.
- **Prüfen:** `python -m pytest -q tests`, `node --check` für die Karte.
- **Öffentliches Repo:** keine Namen, Zugangsdaten oder echten Daten des Nutzers.
- **Nur vorschlagen:** Die Integration installiert, ändert und startet nichts.
- **Pakete:** Update-Entitäten der Plattformen `marketplace` (früher `hacs`) und `hassio`; Schlüssel `besitzer/repo`, `ha/core|os|supervisor`, `app/<entität>`. Repos, deren Name mit „peBs“ beginnt, sind eigene: nicht überwacht, aber von `code_suchen` durchsucht.
- **Geprüft:** `daten["geprueft"][key]` = letzte von Claude durchgesehene Version. Fehlt sie, gelten Versionen der letzten `ERSTE_TAGE`. Apps bekommen beim ersten Sehen den aktuellen Stand als Ausgangspunkt.
- **Vorschläge:** Kennung = Paket + `schluessel` von Claude; dieselbe Kennung frischt auf und behält Nummer, Antwort und „gelesen“. `nummer` ist fest und wird nie neu vergeben. `info` zählt nie als ungelesen.
- **Zahlen:** orange = ungelesen und offen (`muss` + `lohnt`), auf jeder Stufe dieselbe Summe: Menü und Tab (peBs Menü-Zahlen, liest den Sensor), Reiter, Gruppe, „NEU“ am Eintrag. In der Karte heißt die Klasse `.g-zahl`; `.zahl` ist nur eine Anzahl.
- **Claude-Aufgabe:** Änderungen am Ablauf nur in `arbeitsanweisung.md` (kommt mit der Integration). Braucht Claude einen neuen Dienst, muss er auch in `aufgabe.md` – dann den Text der geplanten Aufgabe neu setzen.
- **Vorschläge speichern (ab 1.2.5):** `tun` ist eine Liste kurzer Schritte; so steht es jetzt ausdrücklich in `arbeitsanweisung.md`. Kommt doch ein einzelner Text, nimmt `logik.eintrag_pruefen` ihn als einen Schritt an, statt den Eintrag abzulehnen (vorher: „tun muss eine Liste sein“, der Lauf musste neu senden). Anderes als Text oder Liste wird weiter abgelehnt.
- **Karte:** Die Blöcke „gleich in allen peBs-Karten“ (PebsPosition … PebsVerbund) unverändert aus den anderen Karten übernehmen. Neue Funktionen zugeklappt mit `_hilfe` auf dem betroffenen Reiter erklären (steht seit 1.3.0 hinter dem Fragezeichen, siehe „Fragezeichen und Zahnrad“).
- **Geplante Aufgabe:** Der gespeicherte Text ist genau `aufgabe.md` (seit 1.0.2 mit den Hinweisen zu Shell und BestPracticeKey). Die Aufgabe in einem Chat **ohne** angehängtes GitHub-Repo anlegen – sonst hängt sie am Repo und schlägt fehl, sobald es weg ist.
- **Betas (ab 1.0.2):** Der GitHub-Feed zeigt nur zehn Einträge. Fehlt darin die angebotene oder die zuletzt geprüfte Version (`logik.zu_kurz`), holt `kern._api` 60 Releases über die GitHub-API (ohne Schlüssel, 60 Abrufe je Stunde). `logik.auswahl` lässt Vorabversionen weg. `logik.LESER` erhöhen, wenn gespeicherte Notes neu geholt werden müssen (`uebersehen`).
- **Menü-Zahl:** Eintrag `pebs-update-ueberwachung-karte` in `www/peBs-menue-zahlen/peBs-menue-zahlen.js` (Liste `KARTEN`), Tab `updates` im Dashboard „Sonstiges“.

Umbenannt am 28.12.2026: Das Repo hieß bis dahin `peBs-ha-integrationen-update-berwachung`. GitHub leitet alte Adressen
weiter; der Marketplace behält in Home Assistant Ordner und Domain unverändert.

## Dubletten (Regel für alle peBs-Integrationen, festgelegt am 27.12.2026)

- Wunsch des Nutzers: Vor jedem automatischen Anlegen oder Übernehmen prüfen, ob es das schon gibt.
  - Sicher doppelt: das neue Exemplar von selbst weg, das ältere bleibt mit allem, was daran hängt. Nur eine Meldung
    „… war eine Dublette“ – keine Aufgabe, zählt nirgends mit –, mit „Zurückholen“, wo es geht.
  - Unsicher: eine Frage „Ist das doppelt?“ mit Ja und Nein und beiden Dokumenten bzw. Einträgen direkt darunter
    (nebeneinander, am Handy untereinander). Nur dann eine Aufgabe.
  - Anderes Datum, anderer Betrag, andere Nummer oder eine andere Person im Haushalt: kein Doppel, keine Frage.
- Dokumente (Paperless, Synology Drive) prüft und löscht nur peBs Assistent; hier geht es um die eigenen Einträge.
  Vorbild: Repo peBs-ha-assistent, `dubletten_logik.py`, `dubletten.py`, in der Karte `_dublettenHtml` und
  `_dubletteFrageHtml` (dort in der CLAUDE.md: „Dubletten ab“).
- Diese Regel ist hier nur festgehalten. Was es in dieser Integration schon gegen Doppeltes gibt, steht oben; bei der
  nächsten passenden Änderung angleichen. Verlangt eine Regel oben ausdrücklich ein OK vor dem Löschen, vorher fragen.

## Aktualisieren-Knopf und „Zuletzt aktualisiert“ (feste Regel für alle peBs-Karten, 27.12.2026)

- Jeder Knopf, der Daten neu holt, nutzt den gemeinsamen Baustein `PebsAktualisieren` (Attribut `data-pebs-ak`, unverändert
  aus den anderen Karten): Solange es läuft, dreht sich das ⟳; danach kurz ✓ (grün) oder rot mit dem Grund. Holt die
  Integration von selbst Daten, setzt die Karte `data-pebs-ak="laeuft"`.
- Beim Knopf steht immer `pebsStand(zeit)`: „Zuletzt aktualisiert: TT.MM.JJJJ, HH:MM Uhr“ – mit Datum, nicht „Stand“,
  „heute“ oder „vor 5 Min.“. `zeit` ist der letzte gelungene Abruf der Integration; lädt der Knopf nur die Ansicht neu,
  der Zeitpunkt dieses Ladens. Nach dem Aktualisieren muss dort die neue Zeit stehen.
- `pebsStand` steht direkt hinter `PebsAktualisieren` und ist in allen peBs-Karten gleich.

## „Antworten“ im Baustein „Weitergeben“ (gemeinsamer Baustein, von Anfang an; Erklärung in der Karte ab 1.1.1)

- Wunsch des Nutzers (20.12.2026): direkt unter Claudes Antwort antworten können, ohne woandershin zu springen.
- Unter der letzten beantworteten Rückfrage aus „Claude fragen“ steht „Antworten“ – das Feld öffnet sich genau dort
  (`fragenFormular(karte, k, auf)`), gesendet über `pebs_assistent.frage` mit `antwort_auf`; Claude sieht dabei Frage
  und Antwort davor. Erklärung zugeklappt in der Hilfe („Claude antworten“). Abhaken durch Claude: diese
  Karte gibt bei offenen Einträgen `erledigen` (domain, ziel, was) mit, der peBs Assistent ruft danach
  `eintrag_erledigt` auf (ab Assistent 1.68.0). Den Baustein in allen peBs-Karten gleich halten (Vorlage: eine
  aktuelle Karte, z. B. peBs Kontoauszüge).

## Fragen an Claude als orange Zahl (ab 1.2.0, Regel für alle peBs-Karten mit „Claude fragen“)

- Wunsch des Nutzers (27.12.2026): Alles, was er in Home Assistant in ein Claude-Feld eingibt, bekommt eine orange Zahl
  und zählt in jedem Bereich mit, wo das geht – vom Absenden, bis die Antwort gesehen ist.
- Der Baustein „Weitergeben“ (gleich in allen peBs-Karten, Stand peBs Assistent 1.97.0) schickt beim Fragen den Reiter
  mit (`pebsReiter()` der Karte) und hat die Helfer `claudeAnzahl` (je Eintrag, Schlüssel wie bei
  `PebsWeitergeben.knoepfe`), `claudeJeReiter` (Fragen ohne oder mit unbekanntem Reiter zählen beim angegebenen Reiter,
  so ergeben die Reiter zusammen alle Fragen der Karte), `claudeZahl` (orange mit Sprechblase, `.pebs-claude-zahl`) und
  `claudeNeu` (in `set hass`: neu zeichnen, wenn sich die Zahlen ändern). Daten: `sensor.pebs_assistent_in_arbeit`,
  Attribute `claude_schluessel` und `claude_reiter`. peBs Menü-Zahlen färbt die Zahl grau, wenn „Fragen an Claude“ der
  Karte nicht mitzählt.
- Hier: Zahl an den Reitern (`claudeJeReiter`, ältere Fragen ohne Reiter beim ersten Reiter), `pebsReiter()` = `this._tab`, `set hass` zeichnet bei `claudeNeu` neu. Die Hinweise tragen die Zahl am Knopf „Claude fragen“ (peBs Menü-Zahlen). Hilfe: Punkt in „Wichtig zu wissen“.
- Neue Einträge mit „Claude fragen“ bekommen die Zahl ebenso, neue Bereiche die Summe ihrer Einträge.

## Zeitgeber erst nach dem Start (ab 1.2.1, gemeinsamer Baustein)

- `nach_start.py` ist in allen Integrationen mit diesem Baustein gleich (Änderungen überall mitziehen): `async_call_later`
  und `async_track_time_interval` von dort statt aus `homeassistant.helpers.event` nehmen – `tests/test_nach_start.py`
  prüft das. Die Zeit läuft erst ab dem fertigen Start. Grund: Home Assistant wartet am Ende des Starts auf alle
  angemeldeten Aufgaben, höchstens 5 Minuten; das Einlesen hielt den Start so lange auf. Auch der erste Lauf beim Start
  gehört dahin – kein `hass.async_create_task` in `async_start`.
  Eingebaut in (Stand 27.12.2026): Assistent, Kostenaufstellung, Versicherungen, Strom & Wasser, Gehaltsabrechnungen,
  Kontoauszüge, Krankenkassenleistungen, Diabetes-Live, Hausanalyse, Garantieablaufliste, Google Play, Laborwerte,
  Einkäufe, Update-Überwachung, Grundlast, YouTube-Serien, FRITZ!Box-Infos, BVB-Infos, Geräteverwaltung. Bewusst nicht:
  YourLoops und Medikamente (Alarme und Erinnerungen sollen nach einem Neustart nicht später kommen), Warmwasser und
  Aquarium (Steuerung), Logs-Auswertung (misst den Start selbst); Fahrtenbuch und Dawarich warten schon selbst mit
  `async_at_started`; die übrigen haben beim Start keine solche Aufgabe.

## Veröffentlichung: Lizenz, Haftungsausschluss, keine echten Daten

Das Repo ist öffentlich. Seit 6.12.2026 gilt (so für alle peBs-Repos festgelegt):

- Lizenz MIT (Datei `LICENSE`). Die README endet mit dem Abschnitt „Haftungsausschluss“ (privates Hobbyprojekt,
  kostenlos und ohne Gewähr, Nutzung auf eigene Gefahr, darunter eine englische Zeile) – beim Überarbeiten der
  README stehen lassen.
- Tests, Beispiele und Kommentare nur mit erfundenen Namen und Orten (z. B. „Musterstadt“): keine echten Namen,
  Adressen, Koordinaten, Kennzeichen, Vertrags- oder Versichertennummern, Zugangsdaten oder Messwerte.

## ✕ zum Leeren (gemeinsamer Baustein)

- Regel für alle peBs-Karten (Wunsch des Nutzers vom 8.12.2026): in jedem Eingabe- und Suchfeld ein ✕ zum Löschen des
  Eingetippten. `PebsLeeren` in
  `custom_components/pebs_update_ueberwachung/frontend/pebs-update-ueberwachung-karte.js` steht vor „Markieren und
  kopieren“ und ist in allen peBs-Karten mit Eingabefeldern gleich – Änderungen in allen Karten mitziehen; für neue
  Karten unverändert aus einer bestehenden nehmen. Eingebunden mit `PebsLeeren.anbinden(this.shadowRoot)` in
  `PebsUpdateUeberwachungKarte`. Neue Felder brauchen nichts: Der Baustein kennzeichnet sie selbst (MutationObserver,
  Attribut `data-pebs-x`).
- Verhalten: Steht etwas im Feld, zeigt es rechts ein ✕ – in Suchfeldern immer (`type="search"` oder „such“, „search“,
  „filter“ in Name, Klasse, Platzhalter bzw. `data-*` → `data-pebs-x="suche"`), in anderen Feldern nur mit Fokus, am
  Rechner auch beim Darüberfahren. Schmale Felder (unter 110 px, `data-pebs-x-eng`) bekommen ein kleineres ✕,
  mehrzeilige eins oben rechts (links vom Rollbalken). Tipp aufs ✕: Feld leer, `input` sofort, `change` beim Verlassen
  des Felds wie beim Tippen – oder sofort, wenn es nicht ausgewählt war; ein nicht ausgewähltes Suchfeld bekommt dabei
  keinen Fokus (am Handy geht keine Tastatur auf). Strg+Z gleich danach holt den Text zurück.
- Technik: Das ✕ ist ein Hintergrundbild im Feld (kein zusätzliches Element, das Layout bleibt); der Tipp in seinen
  Bereich wird in der Capture-Phase der Wurzel abgefangen (`pointerdown`, `mousedown`, `click`). Felder ohne
  Platzhalter bekommen `placeholder=" "`, damit `:placeholder-shown` „leer“ erkennt. Seit 28.12.2026 (Version 1.2.2)
  prüft auch `mousedown` den Tipp, wenn kein `pointerdown` ankam – am Handy schluckt der Griff zum Vergrößern
  niedriger Textfelder (unten rechts, für Finger rund 30 px groß) sonst die Berührung, nur `mousedown` und `click`
  kommen an.
- Ohne ✕ bleiben Datum und Uhrzeit, Haken, Schieber und Dateiauswahl, schreibgeschützte Felder und Felder mit
  `data-pebs-x="aus"` – für Felder mit eigenem Knopf zum Leeren (hier keins).
- Erklärt zugeklappt unter „Wichtig zu wissen“ (Punkt „✕ zum Leeren“, seit 1.2.3).

## Fragezeichen und Zahnrad (ab 1.3.0, gemeinsamer Baustein `PebsLeiste`)

- Regel des Nutzers für alle peBs-Karten (30.12.2026, Muster: peBs FRITZ!Box-Infos 1.14.0): Erklärungen stehen nur hinter
  einem Fragezeichen, Einstellungen nur hinter einem Zahnrad – beide rechts außen in einer schmalen Zeile über der Karte.
  Nur die Zeichen öffnen (nicht die Zeile, kein Pfeil nach unten). Der Bereich geht direkt darunter auf: Erklärungen grün
  umrandet, Einstellungen blau (`#1976d2`), Kopf- und Fußzeile in der Rahmenfarbe mit Pfeil nach oben, beide schließen auf
  ganzer Breite. Abschnitte der Erklärungen als kräftige Balken: „Zu den Einstellungen“ (nur solange sie offen sind),
  „Zum Reiter …“ (nur der gerade offene Reiter – nicht überall dieselbe Hilfe), „Allgemein“.
- Baustein `PebsLeiste` (Block „Fragezeichen und Zahnrad (gleich in allen peBs-Karten)“, Vorlage: diese Karte) –
  unverändert übernehmen. Er hält Zeile und Bereiche in einem eigenen Knoten (`#pl`) und setzt ihn nach jedem Zeichnen an
  den Anfang des Schattenbaums: `PebsLeiste.zeichnen(this, { hilfe, einst, einstHilfe, geaendert, neu })` direkt nach
  dem Zeichnen, vor dem Anbinden der Klicks. Offen/zu: `PebsLeiste.offen(karte, name)`, `PebsLeiste.oeffnen(…)`.
- peBs Menü-Zahlen (ab 2.14.0): `pebsEinstellungenPlatz()` gibt `PebsLeiste.platz(this)` zurück – bei offenen
  Einstellungen `#pl-mz`, sonst `null`. Dort stehen die Schalter „Im Menü mitzählen“; Menü-Zahlen zeigt für die Karte kein
  eigenes Zahnrad mehr. Hat die Karte keine eigenen Einstellungen, zeigt sie das Zahnrad nur, wenn Menü-Zahlen nachfragt.
- In dieser Karte:
  - Keine eigenen Einstellungen: nur das Fragezeichen; das Zahnrad erscheint für die Schalter von Menü-Zahlen.
  - `_render` sammelt die `_hilfe`-Blöcke des offenen Reiters in `this._plTeile` (in `_hilfe`: alles außer `allgemein`) und gibt sie als „Zum Reiter …“ weiter; `_hilfeAllgemein()` steht unter „Allgemein“ und nicht mehr über den Reitern.
  - Diese Karte ist die Vorlage für den Baustein (erste Karte damit).
- Auf- und Zuklappen: gemeinsamer Baustein `PebsKlappen` (unverändert aus peBs News 1.10.0), eingebunden mit
  `PebsKlappen.anbinden(shadowRoot)` – Doppelpfeil rechts an jeder aufklappbaren Zeile, ganze Zeile antippbar, Zeile
  „Zuklappen“ am Ende; ausnehmen mit `data-pebs-klapp="aus"`. Keine eigene `summary::after`-Gestaltung in der Karte.
- Neue Erklärungen weiter mit `_hilfe(…)` im betroffenen Reiter schreiben – sie landen von selbst hinter dem Fragezeichen.
  Nicht wieder unten in den Reiter oder als eigenen Reiter „Hilfe“/„Einstellungen“ bauen.
- Geprüft am 30.12.2026 im Test-Browser (echtes Chrome mit nachgebautem Home Assistant: Fragezeichen, Reiterwechsel,
  Zuklappen, Platz für Menü-Zahlen übersteht das Neuzeichnen); im echten Home Assistant vom Nutzer noch nicht angesehen.

### Zeilenfarben, Version in der Kopfzeile (ab 1.3.2, Baustein `PebsLeiste` wie in peBs-ha-youtube 1.26.5)

- Aufklappbare Zeilen im grünen und blauen Bereich hinterlegt (`--pl-zeile` grau, `--pl-zeile-offen` hellgrün/hellblau, oben und „Zuklappen“ unten) und schmaler.
- Im blauen Bereich keine Trennlinien (`section`, `hr`) und kein Leerraum vor den Überschriften-Balken.
- Versionsnummer rechts in der Kopfzeile: Getter `pebsVersion` der Karte (oder `version` an `PebsLeiste.zeichnen`); eigene Versionszeilen in Erklärungen/Einstellungen entfernt.

## Zustand als helles Feld mit Liste (ab 1.4.0, gemeinsamer Baustein `PebsAuswahl`)

- Wunsch des Nutzers (1.1.2027): Auswahlfelder sollen überall aussehen wie „Gerätekategorie“ in peBs Geräteverwaltung –
  helles Feld mit Wert und Pfeil, darunter klappt die Liste auf. Vorlage war „Stand“ in peBs Hausanalyse Live 1.31.0; nach
  seiner Freigabe am 1.1.2027 in allen Karten mit Zustands-Auswahl in einem Rutsch eingebaut (Krankenkassenleistungen,
  Kontoauszüge, Strom & Wasser, Versicherungen, Google Play, Update-Überwachung, Logs-Auswertung, Assistent).
- `PebsAuswahl` steht vor „✕ zum Leeren“ und ist in allen diesen Karten gleich – Änderungen überall mitziehen. Eingebunden
  mit `PebsAuswahl.anbinden(this.shadowRoot, "select.st-wahl")` direkt nach `PebsLeeren.anbinden(…)`.
- Das `<select class="st-wahl">` bleibt im HTML der Karte und in den Tests, wie es ist: Der Baustein blendet es aus
  (`pebs-aw-quelle`), stellt dahinter `button.pebs-aw-knopf` und beim Antippen `.pebs-aw-box` (ab 9 Einträgen mit
  Suchfeld, Gruppen aus `<optgroup>`), setzt beim Antippen einer Zeile den Wert und löst `change` aus. Nach dem
  Neuzeichnen der Karte öffnet er eine offene Liste wieder (Schlüssel aus den `data-…`-Attributen des Felds).
- Weitere Auswahlfelder der Karte bekommen den Baustein über die Auswahl im zweiten Argument von `anbinden` – bisher
  bewusst nur der Zustand; die übrigen Felder (Zeitraum, Sortierung, Filter …) sind normale Auswahlfelder geblieben.
- Hilfe: „Wichtig zu wissen“ (Punkt „Zustand als helles Feld mit Liste“). Geprüft am 1.1.2027 nur der Baustein allein im
  Test-Browser (Handybreite), nicht diese Karte im Bild.

## `PebsAuswahl` Fassung 2 (ab 1.4.1)

- Nur der gemeinsame Baustein ist ersetzt (gleich in allen Karten damit): kann jetzt auch `<input list>` und „neu
  anlegen“ (`data-pebs-aw-neu`), gebraucht in Geräteverwaltung und Medikamente. Hier ändert sich nichts Sichtbares.
- Entscheidung des Nutzers (1.1.2027): In dieser Karte bleibt es beim Zustand – die übrigen Auswahlfelder nicht umbauen.

## „Stimmt nicht“ und eigene Antworten (ab 1.5.0)

- Wunsch des Nutzers (1.1.2027): „stimmt nicht“ und eigene Antworten nicht nur in der Hausanalyse, sondern in jeder
  Karte mit „Stand“/„Zustand“. In einem Rutsch eingebaut in Krankenkassenleistungen, Kontoauszüge, Strom & Wasser,
  Versicherungen, Google Play, Update-Überwachung und Logs-Auswertung (Vorlage: peBs Hausanalyse Live 1.28.0).
- `hinweise.py` (Block gleich in allen diesen Integrationen – Änderungen überall mitziehen): Zustand `falsch`
  („stimmt nicht“, Alias `stimmt_nicht`; Abschluss ohne Tun; Verbund: ignoriert). Eigene Antwort = Dienst-Wert
  `eigen:<Text>` (höchstens 60 Zeichen): `deuten` (Muster `DEUTUNG`, Reihenfolge zählt) → Zustand, sonst „zu klären“;
  „später“ ohne Tag = 30 Tage. Der Text steht als `eigen` an der Antwort und im Stand (`stand()`).
- Dienstschema: Der Zustand nimmt zusätzlich `eigen:…` (`vol.Match`). Mit Assistent: `assistent.py` – `FORM_ZUSTAND`
  mit `falsch`, Feld `eigene_antwort` (geht vor dem Zustand).
- Karte: `AUFGABE_STATUS` mit „stimmt nicht“; `select.st-wahl` trägt `data-pebs-aw-neu` (Neues über das Suchfeld von
  `PebsAuswahl`), `_hStatusWahl` schickt dann `eigen:<Text>`; `statusWahl(st, spaeter, eigen)` zeigt die Gruppe „eigene
  Antworten“ aus `EIGENE_ANTWORTEN` (gesammelt aus den Hinweisen, die eine tragen – keine eigene Liste im Speicher).
- Seit 1.6.0 wird daraus gelernt und nach Unklarem gefragt (nächster Abschnitt) – bis dahin bewusst nicht.
- Test: `tests/test_stimmt_nicht.py`. Karte nur mit `node --check` geprüft, nicht im Bild.

## Aus Antworten lernen, nach unklaren fragen (ab 1.6.0)

- Wunsch des Nutzers (1.1.2027): Die Karten sollen immer aus seinen Antworten lernen, und bei unklaren eigenen Antworten
  soll der Persönliche Assistent nachfragen – in allen eigenen Integrationen mit „Stand“/„Zustand“.
- `lernen.py` (gleich in Krankenkassenleistungen, Kontoauszüge, Strom & Wasser, Versicherungen, Google Play,
  Update-Überwachung, Logs-Auswertung, Assistent – Änderungen überall mitziehen; Vorlage Hausanalyse 1.28.0/1.30.0):
  Speicher `daten["lernen"]` = `wissen` (Antworten von Hand mit „stimmt nicht“, Notiz oder eigenem Text, höchstens 300) und
  `eigene` (Bedeutungen). Dieselbe Sache = Kennung ohne Datum (`spur`) oder gleicher Titel ohne Zahlen (`titel_spur`, nur zum
  Anzeigen). Ab zweimal „stimmt nicht“ zur selben Kennung: mittlere Stufe → Info, wichtige nie. Wird eine Antwort ersetzt
  oder zurückgenommen, fällt ihr Eintrag weg (`@lernend`).
- Unklar (`hinweise.deuten` leer) → Gruppe `antworten` in `assistent_offen` („Was bedeutet deine Antwort …?“, nur wenn es
  etwas zu fragen gibt); die Wahl gilt für alle gleichen Antworten, steht in `hinweise.GELERNT` und geht als Ereignis
  `pebs_antwort_bedeutung` an die anderen peBs-Integrationen – jede Frage nur einmal.
- Hier: `kern.liste` → `lernen.anwenden`; `async_hinweis_antwort` trägt `@lernend`; die Claude-Aufgabe bekommt
  `frueher_geantwortet` mit `offene_pruefung`. Nie zurückgestuft („Info“ hat keinen Kreis). Neue Dienste `assistent_offen` und
  `assistent_entscheiden` nur für diese Frage – die Vorschläge bleiben in der Karte; ohne Administratorrechte leer.
- Karte: `wissenHtml` (blauer Kasten `.pebs-wissen`, Feld `wissen.satz`). Erklärt unter „Wichtig zu wissen“ („Lernt aus deinen
  Antworten“) samt Aufbewahrung. Neue Integrationen mit Hinweisen: `lernen.py` ebenso einbauen.
- Test: `tests/test_lernen.py`.

### „Was bedeutet deine Antwort …?“ zeigt die Hinweise dazu (ab 1.6.1)

- `lernen.py` (gleich in allen Integrationen damit): Die Frage bringt unter `details` die Hinweise mit, bei denen so geantwortet
  wurde – Titel, Tag, Text, Notiz (Regel vom 2.1.2027: Jede Frage bringt alles zum Beantworten mit).


## Aufklappen statt Springen, Doppelpfeil an jeder Zeile (ab 1.7.0)

- Regeln des Nutzers (2.1.2027) für alle peBs-Karten: (1) „So wenig wie möglich rumspringen“ – was er antippt, öffnet sich
  genau dort als aufklappender Bereich; springen darf nur der Weg in den Persönlichen Berater. (2) Jede aufklappbare Zeile
  hat rechts einen Doppelpfeil (kein einfacher Pfeil links – der sieht aus wie ein Haken), reagiert auf ganzer Breite und
  hat unten eine Zeile „Zuklappen“, ebenfalls auf ganzer Breite.
- Baustein `PebsKlappen` (Stand 02.01.2027, gleich in allen Karten) kann das auch für Bereiche mit eigenem Verfahren:
  `${PebsKlappen.kopf(offen)}` in die Zeile oben (`kopf(offen, true)` mit dem Wort „aufklappen“, `kopf(offen, false, true)`,
  wenn der Inhalt in derselben Zeile steckt), `${PebsKlappen.fuss('data-aktion="…"')}` ans Ende mit denselben data-Angaben,
  `${PebsKlappen.kopfKlein(offen)}` an kleine Knöpfe. Keine eigenen `mdi:chevron-up/down` mehr in solche Zeilen.

## Volle Breite

Regel des Nutzers (30.12.2026) für alle peBs-Karten: Die Karte nutzt immer die ganze Breite, passend zum Gerät. Keine feste
Höchstbreite (`max-width` in Pixeln) und kein `margin: 0 auto` am äußeren Rahmen (`:host`, `ha-card`, äußerster Behälter); begrenzt
werden dürfen nur Teile im Inneren. Steht eine Karte allein auf einer Ansicht, gehört sie in eine Ansicht vom Typ `panel`.
In der Karte hinter dem Fragezeichen erklärt („Volle Breite“).

## Reiterleiste halten (ab 1.7.2, gemeinsamer Baustein `PebsReiter`)

- Anlass (2.1.2027, zuerst in peBs Kontoauszüge 1.69.1 aufgefallen): Passt die Reiterleiste `.tabs` nicht ins Bild, sprang sie bei jedem
  Neuzeichnen an den Anfang zurück, der angetippte Reiter war nicht mehr zu sehen.
- `PebsReiter` steht vor „✕ zum Leeren“ und ist in allen Karten damit gleich – Änderungen überall mitziehen. Eingebunden mit
  `PebsReiter.anbinden(this.shadowRoot)` nach `PebsLeeren.anbinden(…)`. Er merkt sich, wie weit die Leiste gerollt ist, setzt das vor dem
  nächsten Bild wieder ein und rollt nach einem Reiterwechsel nur so weit, dass der gewählte ganz zu sehen ist.
- Der gewählte Reiter muss `an`, `aktiv` oder `aria-selected="true"` tragen. Karten, deren Leiste beim Neuzeichnen dasselbe Element bleibt
  (BVB, FRITZ!Box, Kaufwünsche), brauchen ihn nicht. Kontoauszüge hat dafür `_reiterHalten`.
- Geprüft am 2.1.2027 im Test-Browser (echtes Chrome, leere Inhalte, 360, 390 und 820 px breit), nicht auf einem echten Gerät.
