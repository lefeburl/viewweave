#!/usr/bin/env python3
"""Generate docs/legal/js/library_i18n.js. Do not hand-edit the .js file."""
from __future__ import annotations

import json
from pathlib import Path

OUT = Path(__file__).with_name("library_i18n.js")
ROOT = Path(__file__).resolve().parents[1] / "guide"
TPL = (ROOT / "_library_page.html").read_text(encoding="utf-8")
EXTRA_PATH = Path(__file__).with_name("_guide_extra.json")

LOCALES = [
    "en", "de", "el", "es", "fr", "it", "ja", "ko",
    "nl", "pl", "pt", "pt_BR", "th", "tr", "zh", "zh_TW",
]


def page(
    h1,
    lead,
    paras,
    headers,
    rows,
    callout,
    nav_guide,
    shot_alt,
    shot_cap,
):
    return {
        "h1": h1,
        "lead": lead,
        "shot": "05_library.png",
        "shot_alt": shot_alt,
        "shot_cap": shot_cap,
        "paras": paras,
        "headers": headers,
        "rows": rows,
        "callout": callout,
        "nav_guide": nav_guide,
    }


LIB_EN = page(
    "Library — import and delete",
    "After transfer, the Master keeps every take here. The same Library screen on iPhone and Android.",
    [
        "A session groups takes (Classic or Instant). Each take lists how many angles are on the Master and when it was recorded.",
        "On Free, the import icons are not shown. Basic, including the 7-day trial, can import a video or a still from the gallery.",
        "Select mode is only for deleting takes or empty sessions — not for building a multi-take edit.",
    ],
    ["Control", "What it does"],
    [
        [
            "Session chevron",
            "Expand or collapse the take list for that session (default is collapsed).",
        ],
        [
            "☰ menu",
            "Expand all, Collapse all, Clear slaves, or Select.",
        ],
        [
            "Tap session name",
            "Open Edit and pick a take in the hub.",
        ],
        [
            "Tap a take",
            "Open Edit on that take (Cuts tab if Basic+, otherwise Mosaic).",
        ],
        [
            "Long-press session name",
            "Rename the session.",
        ],
        [
            "Import video (Basic+)",
            "Pick a gallery video → one-angle Import take in this session. The original date is kept when possible.",
        ],
        [
            "Import image (Basic+)",
            "Pick a gallery still → Import take, 3 s by default. Use the timer icon on the row for 0.5–120 s. In Cuts, ± on the photo track changes the same duration.",
        ],
        [
            "Select / long-press a take",
            "Turn on Select, tick takes or an empty session, then Delete. Local angle files and catalog entries are removed.",
        ],
        [
            "Clear slaves",
            "Ask connected Camera phones to delete their copies after transfer. Does not touch the Master library.",
        ],
    ],
    "Files live in the app sandbox (visible over USB on some devices). A store update keeps them. Uninstalling erases everything. For development installs without wiping, use scripts/install_keep_data.sh.",
    "Back to the full guide — Library",
    "Library",
    "Library: sessions, takes, and import icons (Basic+).",
)

LIB_FR = page(
    "Bibliothèque — importer et supprimer",
    "Après le rapatriement, le Master conserve les prises ici. Le même écran Bibliothèque sur iPhone et Android.",
    [
        "Une session regroupe les prises (Classique ou Instant). Chaque prise affiche combien d’angles sont sur le Master et la date.",
        "En Free, les icônes d’import sont absentes. En Basic, y compris l’essai, vous pouvez importer une vidéo ou une image depuis la galerie.",
        "Le mode Sélectionner sert uniquement à supprimer des prises ou des sessions vides — pas à monter plusieurs prises d’un coup.",
    ],
    ["Commande", "Rôle"],
    [
        [
            "Chevron de session",
            "Étendre ou regrouper la liste des prises (défaut = regroupé).",
        ],
        [
            "Menu ☰",
            "Étendre tout, Regrouper tout, Vider les esclaves ou Sélectionner.",
        ],
        [
            "Tap sur le nom de session",
            "Ouvre le montage et permet de choisir la prise dans le hub.",
        ],
        [
            "Tap sur une prise",
            "Ouvre le montage sur cette prise (onglet Cuts si Basic+, sinon Mosaic).",
        ],
        [
            "Appui long sur le nom de session",
            "Renommer la session.",
        ],
        [
            "Importer une vidéo (Basic+)",
            "Choisir une vidéo dans la galerie → prise Import à un angle dans cette session. La date d’origine est conservée quand c’est possible.",
        ],
        [
            "Importer une image (Basic+)",
            "Choisir une image → prise Import, 3 s par défaut. L’icône minuteur sur la ligne règle 0,5–120 s. En Cuts, les −/+ sur la piste photo changent la même durée.",
        ],
        [
            "Sélectionner / appui long sur une prise",
            "Active Sélectionner, cochez des prises ou une session vide, puis Supprimer. Fichiers locaux et entrée catalogue effacés.",
        ],
        [
            "Vider les esclaves",
            "Demande aux Caméras connectées d’effacer leurs copies déjà rapatriées. Ne touche pas à la bibliothèque Master.",
        ],
    ],
    "Les fichiers vivent dans le bac à sable de l’app (visibles en USB sur certains appareils). Une mise à jour conserve les données. Une désinstallation tout efface. Pour installer en dev sans effacer : scripts/install_keep_data.sh.",
    "Retour au guide — Bibliothèque",
    "Bibliothèque",
    "Bibliothèque : sessions, prises et icônes d’import (Basic+).",
)


def merge_extra(code: str, S: dict, en: dict) -> dict:
    """Build a locale page from guide extra strings, falling back to English."""

    def pick(key: str, alt: str | None = None) -> str:
        return S.get(key) or (S.get(alt) if alt else "") or en.get(key, "")

    h1 = pick("library_page_h1") or pick("s8_t").replace("8. ", "", 1) + " — " + (
        pick("library_page_suffix") or en["h1"].split(" — ", 1)[-1]
    )
    lead = pick("library_page_lead") or en["lead"]
    nav = pick("library_nav_guide") or en["nav_guide"]
    callout = pick("library_page_callout") or S.get("s8_note") or en["callout"]
    shot_alt = S.get("alt_lib") or en["shot_alt"]
    shot_cap = pick("library_shot_cap") or en["shot_cap"]

    paras = [
        pick("library_p1") or en["paras"][0],
        pick("library_p2") or en["paras"][1],
        pick("library_p3") or en["paras"][2],
    ]

    headers = [
        pick("library_h0", "h_action") or en["headers"][0],
        pick("library_h1", "h_role") or en["headers"][1],
    ]

    rows = [
        [S.get("chevron") or en["rows"][0][0], S.get("chevron_role") or en["rows"][0][1]],
        [S.get("menu") or en["rows"][1][0], S.get("menu_role") or en["rows"][1][1]],
        [pick("tap_session") or en["rows"][2][0], pick("tap_session_role") or en["rows"][2][1]],
        [S.get("tap_take") or en["rows"][3][0], S.get("tap_take_role") or en["rows"][3][1]],
        [pick("rename_session") or en["rows"][4][0], pick("rename_session_role") or en["rows"][4][1]],
        [pick("import_video_row") or en["rows"][5][0], pick("import_video_row_role") or en["rows"][5][1]],
        [pick("import_image_row") or en["rows"][6][0], pick("import_image_row_role") or en["rows"][6][1]],
        [pick("select_delete") or en["rows"][7][0], pick("select_delete_role") or en["rows"][7][1]],
        [S.get("clear_slaves") or en["rows"][8][0], S.get("clear_slaves_role") or en["rows"][8][1]],
    ]

    return page(h1, lead, paras, headers, rows, callout, nav, shot_alt, shot_cap)


EXTRA = json.loads(EXTRA_PATH.read_text(encoding="utf-8"))
PAGES: dict[str, dict] = {"en": LIB_EN, "fr": LIB_FR}
for code in LOCALES:
    if code in PAGES:
        continue
    PAGES[code] = merge_extra(code, EXTRA.get(code, {}), LIB_EN)

missing = [c for c in LOCALES if c not in PAGES]
if missing:
    raise SystemExit(f"Missing library locales: {missing}")

OUT.write_text(
    "/* Generated by _gen_library_i18n.py. Do not edit. */\n"
    "window.VW_LIBRARY_I18N = "
    + json.dumps(PAGES, ensure_ascii=False, indent=2)
    + ";\n",
    encoding="utf-8",
)
print(OUT, OUT.stat().st_size)

(ROOT / "library.html").write_text(
    TPL.replace("__TITLE__", "Library"), encoding="utf-8"
)
print("wrote library.html")