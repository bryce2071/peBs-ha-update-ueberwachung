"""Konstanten von peBs Update-Überwachung."""

from __future__ import annotations

DOMAIN = "pebs_update_ueberwachung"
NAME = "peBs Update-Überwachung"
VERSION = "1.7.2"

# Karte (wird von der Integration ausgeliefert und auf allen Dashboards geladen)
STATIC_URL = "/pebs_update_ueberwachung_dateien"
KARTE_URL = f"{STATIC_URL}/pebs-update-ueberwachung-karte.js?v={VERSION}"
WS_DATEN = f"{DOMAIN}/daten"
WS_ABO = f"{DOMAIN}/abonnieren"

SIGNAL_NEU = f"{DOMAIN}_neu"
SPEICHER_VERSION = 1
VERBUND_ZENTRALE = ("pebs_assistent", "verbund_status")

START_WARTEN_S = 180  # nach dem Start von Home Assistant, bevor Release-Notes geholt werden
ABRUF_STUNDEN = 12
ABRUF_ZEIT_S = 20
ABRUF_PAUSE_S = 1.0  # zwischen zwei Abrufen bei GitHub

DIENST_ANWEISUNG = "anweisung"
DIENST_OFFENE_PRUEFUNG = "offene_pruefung"
DIENST_CODE_SUCHEN = "code_suchen"
DIENST_PRUEFUNG_SPEICHERN = "pruefung_speichern"
DIENST_DATEN = "daten"
DIENST_AKTUALISIEREN = "aktualisieren"
DIENST_HINWEIS_ANTWORT = "hinweis_antwort"
DIENST_GELESEN = "gelesen"
DIENST_EINTRAG_ERLEDIGT = "eintrag_erledigt"
DIENST_ASSISTENT_OFFEN = "assistent_offen"  # für „Zu entscheiden“ im peBs Assistenten (lernen.py)
DIENST_ASSISTENT_ENTSCHEIDEN = "assistent_entscheiden"
