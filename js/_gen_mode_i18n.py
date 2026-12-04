#!/usr/bin/env python3
"""Generate docs/legal/js/mode_i18n.js. Do not hand-edit the .js file."""
import json
from pathlib import Path

OUT = Path(__file__).with_name("mode_i18n.js")
ROOT = Path(__file__).resolve().parents[1] / "guide"
TPL = (ROOT / "_mode_page.html").read_text(encoding="utf-8")


def page(h1, lead, shot, alt, cap, paras, headers, rows, callout):
    return {
        "h1": h1,
        "lead": lead,
        "shot": shot,
        "shot_alt": alt,
        "shot_cap": cap,
        "paras": paras,
        "headers": headers,
        "rows": rows,
        "callout": callout,
    }


def pack(mosaic, session, cuts, per_take, cuts_free):
    return {
        "mosaic": mosaic,
        "session": session,
        "cuts": cuts,
        "per_take": per_take,
        "cuts_free": cuts_free,
    }


H = {
    "en": ["Control", "What it does"],
    "fr": ["Commande", "Rôle"],
    "de": ["Steuerung", "Wirkung"],
    "es": ["Control", "Qué hace"],
    "it": ["Comando", "Cosa fa"],
    "pt": ["Controlo", "O que faz"],
    "pt_BR": ["Controle", "O que faz"],
    "nl": ["Knop", "Wat het doet"],
    "pl": ["Sterowanie", "Co robi"],
    "el": ["Χειριστήριο", "Τι κάνει"],
    "tr": ["Kontrol", "Ne yapar"],
    "ja": ["操作", "はたらき"],
    "ko": ["조작", "하는 일"],
    "zh": ["操作", "作用"],
    "zh_TW": ["操作", "作用"],
    "th": ["ปุ่ม", "ทำอะไร"],
}

LOCALES = {}

LOCALES["en"] = pack(
    page(
        "Mosaic",
        "All the cameras of one take, in one picture. The same screen on iPhone and Android.",
        "07_mosaic.png",
        "Mosaic edit",
        "Mosaic: every camera of the take together. Sound is the Master.",
        [
            "You edit and export one take at a time. The numbers under the preview switch the take. Each take keeps its own layout.",
            "Every camera of that take is in the picture. Sound is the Master camera, the first one registered. Moving a tile does not change the sound.",
            "Display Setup sets the layout of this take only. Sync (±2 seconds per camera) is shared with Session and Cuts.",
            "Leaving a take out of a longer film is done in Session or in Cuts, not in Mosaic.",
        ],
        H["en"],
        [
            ["Display Setup", "Stack, orientation, frame and mask for this take."],
            ["Sync", "Nudge each camera by up to 2 seconds. Shared with Session and Cuts."],
            ["Filter and shape", "One look, and on Basic a shape, per camera."],
            ["Export", "Writes this take."],
        ],
        "Mosaic is available on Free and on Basic.",
    ),
    page(
        "Session",
        "One camera for the whole take. The takes you leave active play one after another. The same screen on iPhone and Android.",
        "08_session.png",
        "Session edit",
        "Session: one camera per take, takes in order. Long-press a number to leave that take out.",
        [
            "You set each take on its own. Under the preview, pick the camera for the whole take. Display Setup (orientation, frame, mask) belongs to that take only. Take 2 does not change take 1.",
            "The film is the active takes in library order, each on the camera you chose. You cannot switch camera in the middle of a take. That is Cuts.",
            "Long-press the take number to make it inactive. The number dims, and that take is left out of the film. Long-press again to put it back. At least one take must stay active. You can still open an inactive take; only the export skips it.",
        ],
        H["en"],
        [
            ["Camera list", "Chooses the camera for the whole current take."],
            ["Take number", "Tap to edit that take. Long-press to make it inactive."],
            ["Display Setup", "Frame of this take only. Shrink, Expand and Fit are not on Session."],
            ["Export", "The active takes, one after another."],
        ],
        "Session is available on Free and on Basic. At least one take stays active.",
    ),
    page(
        "Cuts",
        "One track per camera. You edit one take at a time, and the export chains the takes you leave active. Cuts is not available on Free.",
        "09_cuts.png",
        "Cuts edit",
        "Cuts: one track per camera. The tab is absent on Free.",
        [
            "Cuts is not available on Free. The tab does not appear. Basic, including the 7-day trial, has it.",
            "You set each take on its own. Scissors split a track at the playhead into segments. Display Setup belongs to that segment, not to the Mosaic layout of the take. The edit stays on that take when you change mode.",
            "Export plays the active takes in library order. Each keeps the Cuts edit you set on it. You cannot reorder the takes.",
            "Long-press the take number to make it inactive. Long-press again to put it back. At least one take must stay active.",
            "Sound is the top track that is still active at that moment.",
        ],
        H["en"],
        [
            ["Scissors", "Split the film at the playhead into segments."],
            ["Take number", "Tap to edit that take. Long-press to make it inactive."],
            ["Display Setup", "Layout of the current segment. Not shared with Mosaic."],
            ["Export", "The active takes, each with its own Cuts edit."],
        ],
        "On Free there is no Cuts tab. Open License to get Basic.",
    ),
    "In Session and in Cuts you set the edit on each take separately. Long-press the take number to make that take inactive. At least one take must stay active.",
    "Cuts is not available on Free. The tab does not appear. Basic, including the trial, has it.",
)

LOCALES["fr"] = pack(
    page(
        "Mosaïque",
        "Toutes les caméras d’une prise, dans une seule image. Le même écran sur iPhone et sur Android.",
        "07_mosaic.png",
        "Montage Mosaïque",
        "Mosaïque : toutes les caméras de la prise ensemble. Le son est celui du Master.",
        [
            "On monte et on exporte une prise à la fois. Les numéros sous l’aperçu changent de prise. Chaque prise garde sa propre disposition.",
            "Toutes les caméras de cette prise sont dans l’image. Le son est celui du Master, la première caméra enregistrée. Déplacer une tuile ne change pas le son.",
            "Réglage affichage règle la disposition de cette prise seulement. Sync (±2 secondes par caméra) est commun à Mosaïque, Session et Cuts.",
            "Écarter une prise d’un film plus long se fait dans Session ou dans Cuts, pas dans Mosaïque.",
        ],
        H["fr"],
        [
            ["Réglage affichage", "Pile, orientation, cadre et masque de cette prise."],
            ["Sync", "Décale chaque caméra jusqu’à 2 secondes. Commun à Session et à Cuts."],
            ["Filtre et forme", "Un rendu, et en Basic une forme, par caméra."],
            ["Export", "Écrit cette prise."],
        ],
        "La Mosaïque est disponible en Free et en Basic.",
    ),
    page(
        "Session",
        "Une caméra pour toute la prise. Les prises que vous laissez actives se jouent l’une après l’autre. Le même écran sur iPhone et sur Android.",
        "08_session.png",
        "Montage Session",
        "Session : une caméra par prise, prises dans l’ordre. Appui long sur un numéro pour écarter cette prise.",
        [
            "On définit le montage de chaque prise séparément. Sous l’aperçu, choisissez la caméra pour toute la prise. Réglage affichage (orientation, cadre, masque) appartient à cette prise seulement. La prise 2 ne change pas la prise 1.",
            "Le film, ce sont les prises actives dans l’ordre de la bibliothèque, chacune sur la caméra choisie. On ne change pas de caméra au milieu d’une prise. Pour ça, c’est Cuts.",
            "Un appui long sur le numéro de la prise la rend inactive. Le numéro se grise, et cette prise sort du film. Un second appui long la remet. Au moins une prise doit rester active. On peut encore ouvrir une prise inactive ; seul l’export la saute.",
        ],
        H["fr"],
        [
            ["Liste des caméras", "Choisit la caméra pour toute la prise en cours."],
            ["Numéro de prise", "Toucher pour monter cette prise. Appui long pour la rendre inactive."],
            ["Réglage affichage", "Cadre de cette prise seulement. Diminuer, Agrandir et Ajuster ne sont pas dans Session."],
            ["Export", "Les prises actives, l’une après l’autre."],
        ],
        "Session est disponible en Free et en Basic. Au moins une prise reste active.",
    ),
    page(
        "Cuts",
        "Une piste par caméra. On monte une prise à la fois, et l’export enchaîne les prises laissées actives. Cuts n’est pas disponible en Free.",
        "09_cuts.png",
        "Montage Cuts",
        "Cuts : une piste par caméra. L’onglet est absent en Free.",
        [
            "Cuts n’est pas disponible en mode Free. L’onglet n’apparaît pas. Basic, y compris l’essai de 7 jours, l’a.",
            "On définit le montage de chaque prise séparément. Les ciseaux coupent une piste à la tête de lecture, en segments. Réglage affichage appartient à ce segment, pas à la disposition Mosaïque de la prise. Le montage reste sur cette prise quand on change de mode.",
            "L’export joue les prises actives dans l’ordre de la bibliothèque. Chacune garde le montage Cuts que vous avez défini pour elle. On ne réordonne pas les prises.",
            "Un appui long sur le numéro de la prise la rend inactive. Un second appui long la remet. Au moins une prise doit rester active.",
            "Le son est la piste du haut encore active à cet instant.",
        ],
        H["fr"],
        [
            ["Ciseaux", "Coupe le film à la tête de lecture, en segments."],
            ["Numéro de prise", "Toucher pour monter cette prise. Appui long pour la rendre inactive."],
            ["Réglage affichage", "Disposition du segment en cours. Pas celle de la Mosaïque."],
            ["Export", "Les prises actives, chacune avec son montage Cuts."],
        ],
        "En Free, il n’y a pas d’onglet Cuts. Ouvrez Licence pour passer en Basic.",
    ),
    "En Session et en Cuts, on définit le montage sur chaque prise séparément. Un appui long sur le numéro de la prise la rend inactive. Au moins une prise doit rester active.",
    "Cuts n’est pas disponible en mode Free. L’onglet n’apparaît pas. Basic, y compris l’essai, l’a.",
)

def add(lang, mosaic, session, cuts, per_take, cuts_free, h=None):
    hh = h or H[lang]
    LOCALES[lang] = pack(mosaic, session, cuts, per_take, cuts_free)
    for key in ("mosaic", "session", "cuts"):
        LOCALES[lang][key]["headers"] = hh


# German
add(
    "de",
    page("Mosaik", "Alle Kameras einer Aufnahme in einem Bild. Derselbe Bildschirm auf iPhone und Android.", "07_mosaic.png", "Mosaik-Schnitt", "Mosaik: alle Kameras der Aufnahme zusammen. Ton vom Master.", [
        "Sie schneiden und exportieren eine Aufnahme nach der anderen. Die Nummern unter der Vorschau wechseln die Aufnahme. Jede Aufnahme behält ihr eigenes Layout.",
        "Jede Kamera dieser Aufnahme ist im Bild. Der Ton ist die Master-Kamera, die zuerst registrierte. Eine Kachel verschieben ändert den Ton nicht.",
        "Anzeige einrichten gilt nur für diese Aufnahme. Sync (±2 Sekunden je Kamera) gilt für Mosaik, Session und Cuts.",
        "Eine Aufnahme aus einem längeren Film herausnehmen geht in Session oder Cuts, nicht im Mosaik.",
    ], H["de"], [
        ["Anzeige einrichten", "Stapel, Ausrichtung, Rahmen und Maske dieser Aufnahme."],
        ["Sync", "Verschiebt jede Kamera um bis zu 2 Sekunden. Gemeinsam mit Session und Cuts."],
        ["Filter und Form", "Ein Look, und mit Basic eine Form, pro Kamera."],
        ["Export", "Schreibt diese Aufnahme."],
    ], "Mosaik gibt es in Free und in Basic."),
    page("Session", "Eine Kamera für die ganze Aufnahme. Die aktiven Aufnahmen spielen nacheinander. Derselbe Bildschirm auf iPhone und Android.", "08_session.png", "Session-Schnitt", "Session: eine Kamera pro Aufnahme, der Reihe nach. Lang drücken, um eine Aufnahme auszulassen.", [
        "Sie setzen den Schnitt jeder Aufnahme für sich. Unter der Vorschau wählen Sie die Kamera für die ganze Aufnahme. Anzeige einrichten (Ausrichtung, Rahmen, Maske) gehört nur zu dieser Aufnahme. Aufnahme 2 ändert Aufnahme 1 nicht.",
        "Der Film sind die aktiven Aufnahmen in Bibliotheksreihenfolge, jede auf der gewählten Kamera. Mitten in einer Aufnahme wechselt die Kamera nicht. Dafür gibt es Cuts.",
        "Lang auf die Aufnahmenummer drücken macht sie inaktiv. Die Nummer wird blass, die Aufnahme fällt aus dem Film. Noch einmal lang drücken nimmt sie zurück. Mindestens eine Aufnahme muss aktiv bleiben. Eine inaktive Aufnahme lässt sich noch öffnen; nur der Export überspringt sie.",
    ], H["de"], [
        ["Kameraliste", "Wählt die Kamera für die ganze aktuelle Aufnahme."],
        ["Aufnahmenummer", "Tippen bearbeitet diese Aufnahme. Lang drücken macht sie inaktiv."],
        ["Anzeige einrichten", "Rahmen nur dieser Aufnahme. Verkleinern, Vergrößern und Einpassen gibt es in Session nicht."],
        ["Export", "Die aktiven Aufnahmen, eine nach der anderen."],
    ], "Session gibt es in Free und in Basic. Mindestens eine Aufnahme bleibt aktiv."),
    page("Cuts", "Eine Spur pro Kamera. Sie schneiden eine Aufnahme nach der anderen, der Export reiht die aktiven aneinander. Cuts gibt es in Free nicht.", "09_cuts.png", "Cuts-Schnitt", "Cuts: eine Spur pro Kamera. Der Tab fehlt in Free.", [
        "Cuts ist im Modus Free nicht verfügbar. Der Tab erscheint nicht. Basic, einschließlich der 7-Tage-Testversion, hat ihn.",
        "Sie setzen den Schnitt jeder Aufnahme für sich. Die Schere teilt eine Spur an der Abspielposition in Abschnitte. Anzeige einrichten gehört zu diesem Abschnitt, nicht zum Mosaik-Layout der Aufnahme. Der Schnitt bleibt auf dieser Aufnahme, wenn Sie den Modus wechseln.",
        "Der Export spielt die aktiven Aufnahmen in Bibliotheksreihenfolge. Jede behält den Cuts-Schnitt, den Sie für sie gesetzt haben. Die Aufnahmen lassen sich nicht umsortieren.",
        "Lang auf die Aufnahmenummer drücken macht sie inaktiv. Noch einmal lang drücken nimmt sie zurück. Mindestens eine Aufnahme muss aktiv bleiben.",
        "Der Ton ist die oberste Spur, die in diesem Moment noch aktiv ist.",
    ], H["de"], [
        ["Schere", "Schneidet den Film an der Abspielposition in Abschnitte."],
        ["Aufnahmenummer", "Tippen bearbeitet diese Aufnahme. Lang drücken macht sie inaktiv."],
        ["Anzeige einrichten", "Layout des aktuellen Abschnitts. Nicht das des Mosaiks."],
        ["Export", "Die aktiven Aufnahmen, jede mit ihrem eigenen Cuts-Schnitt."],
    ], "In Free gibt es keinen Cuts-Tab. Öffnen Sie Lizenz, um Basic zu erhalten."),
    "In Session und in Cuts setzen Sie den Schnitt jeder Aufnahme für sich. Lang auf die Aufnahmenummer drücken macht diese Aufnahme inaktiv. Mindestens eine Aufnahme muss aktiv bleiben.",
    "Cuts ist im Modus Free nicht verfügbar. Der Tab erscheint nicht. Basic, einschließlich der Testversion, hat ihn.",
)

add(
    "es",
    page("Mosaico", "Todas las cámaras de una toma, en una sola imagen. La misma pantalla en iPhone y en Android.", "07_mosaic.png", "Montaje Mosaico", "Mosaico: todas las cámaras de la toma juntas. El sonido es el del Master.", [
        "Se monta y se exporta una toma cada vez. Los números bajo la vista previa cambian de toma. Cada toma guarda su propia disposición.",
        "Todas las cámaras de esa toma están en la imagen. El sonido es el de la cámara Master, la primera registrada. Mover una baldosa no cambia el sonido.",
        "Ajuste de pantalla vale solo para esta toma. Sync (±2 segundos por cámara) es común a Mosaico, Session y Cuts.",
        "Dejar una toma fuera de una película más larga se hace en Session o en Cuts, no en Mosaico.",
    ], H["es"], [
        ["Ajuste de pantalla", "Pila, orientación, marco y máscara de esta toma."],
        ["Sync", "Desplaza cada cámara hasta 2 segundos. Común con Session y Cuts."],
        ["Filtro y forma", "Un aspecto, y en Basic una forma, por cámara."],
        ["Exportar", "Escribe esta toma."],
    ], "El Mosaico está en Free y en Basic."),
    page("Session", "Una cámara para toda la toma. Las tomas que deja activas se reproducen una tras otra. La misma pantalla en iPhone y en Android.", "08_session.png", "Montaje Session", "Session: una cámara por toma, en orden. Mantenga pulsado un número para dejar fuera esa toma.", [
        "El montaje se define en cada toma por separado. Bajo la vista previa, elija la cámara para toda la toma. Ajuste de pantalla (orientación, marco, máscara) es solo de esa toma. La toma 2 no cambia la toma 1.",
        "La película son las tomas activas en el orden de la biblioteca, cada una con la cámara elegida. No se cambia de cámara a mitad de una toma. Para eso está Cuts.",
        "Una pulsación larga en el número de la toma la deja inactiva. El número se atenúa y esa toma sale de la película. Otra pulsación larga la devuelve. Al menos una toma debe seguir activa. Se puede abrir una toma inactiva; solo la exportación la salta.",
    ], H["es"], [
        ["Lista de cámaras", "Elige la cámara para toda la toma actual."],
        ["Número de toma", "Toque para montar esa toma. Pulsación larga para dejarla inactiva."],
        ["Ajuste de pantalla", "Marco solo de esta toma. Reducir, Ampliar y Ajustar no están en Session."],
        ["Exportar", "Las tomas activas, una tras otra."],
    ], "Session está en Free y en Basic. Al menos una toma sigue activa."),
    page("Cuts", "Una pista por cámara. Se monta una toma cada vez, y la exportación encadena las que deja activas. Cuts no está en Free.", "09_cuts.png", "Montaje Cuts", "Cuts: una pista por cámara. La pestaña no aparece en Free.", [
        "Cuts no está disponible en el modo Free. La pestaña no aparece. Basic, incluida la prueba de 7 días, la tiene.",
        "El montaje se define en cada toma por separado. Las tijeras cortan una pista en el cabezal, en segmentos. Ajuste de pantalla es de ese segmento, no de la disposición Mosaico de la toma. El montaje se queda en esa toma al cambiar de modo.",
        "La exportación reproduce las tomas activas en el orden de la biblioteca. Cada una conserva el montaje Cuts que definió para ella. No se reordenan las tomas.",
        "Una pulsación larga en el número de la toma la deja inactiva. Otra pulsación larga la devuelve. Al menos una toma debe seguir activa.",
        "El sonido es la pista de arriba que sigue activa en ese momento.",
    ], H["es"], [
        ["Tijeras", "Corta la película en el cabezal, en segmentos."],
        ["Número de toma", "Toque para montar esa toma. Pulsación larga para dejarla inactiva."],
        ["Ajuste de pantalla", "Disposición del segmento actual. No la del Mosaico."],
        ["Exportar", "Las tomas activas, cada una con su montaje Cuts."],
    ], "En Free no hay pestaña Cuts. Abra Licencia para pasar a Basic."),
    "En Session y en Cuts el montaje se define en cada toma por separado. Una pulsación larga en el número de la toma la deja inactiva. Al menos una toma debe seguir activa.",
    "Cuts no está disponible en el modo Free. La pestaña no aparece. Basic, incluida la prueba, lo tiene.",
)

add(
    "it",
    page("Mosaico", "Tutte le camere di una ripresa, in una sola immagine. La stessa schermata su iPhone e Android.", "07_mosaic.png", "Montaggio Mosaico", "Mosaico: tutte le camere della ripresa insieme. L’audio è quello del Master.", [
        "Si monta e si esporta una ripresa alla volta. I numeri sotto l’anteprima cambiano ripresa. Ogni ripresa tiene il proprio layout.",
        "Tutte le camere di quella ripresa sono nell’immagine. L’audio è la camera Master, la prima registrata. Spostare una tessera non cambia l’audio.",
        "Impostazione schermo vale solo per questa ripresa. Sync (±2 secondi per camera) è comune a Mosaico, Session e Cuts.",
        "Lasciare fuori una ripresa da un film più lungo si fa in Session o in Cuts, non nel Mosaico.",
    ], H["it"], [
        ["Impostazione schermo", "Pila, orientamento, riquadro e maschera di questa ripresa."],
        ["Sync", "Sposta ogni camera fino a 2 secondi. In comune con Session e Cuts."],
        ["Filtro e forma", "Un look, e con Basic una forma, per camera."],
        ["Esporta", "Scrive questa ripresa."],
    ], "Il Mosaico c’è in Free e in Basic."),
    page("Session", "Una camera per tutta la ripresa. Le riprese che lasci attive si susseguono. La stessa schermata su iPhone e Android.", "08_session.png", "Montaggio Session", "Session: una camera per ripresa, in ordine. Pressione lunga su un numero per escluderla.", [
        "Il montaggio si definisce su ogni ripresa separatamente. Sotto l’anteprima scegli la camera per tutta la ripresa. Impostazione schermo (orientamento, riquadro, maschera) è solo di quella ripresa. La ripresa 2 non cambia la ripresa 1.",
        "Il film sono le riprese attive nell’ordine della libreria, ciascuna sulla camera scelta. Non si cambia camera a metà ripresa. Per quello c’è Cuts.",
        "Una pressione lunga sul numero della ripresa la rende inattiva. Il numero si attenua e quella ripresa esce dal film. Un’altra pressione lunga la rimette. Almeno una ripresa deve restare attiva. Una ripresa inattiva si può ancora aprire; solo l’export la salta.",
    ], H["it"], [
        ["Elenco camere", "Sceglie la camera per tutta la ripresa corrente."],
        ["Numero ripresa", "Tocca per montare quella ripresa. Pressione lunga per renderla inattiva."],
        ["Impostazione schermo", "Riquadro solo di questa ripresa. Riduci, Ingrandisci e Adatta non ci sono in Session."],
        ["Esporta", "Le riprese attive, una dopo l’altra."],
    ], "Session c’è in Free e in Basic. Almeno una ripresa resta attiva."),
    page("Cuts", "Una traccia per camera. Si monta una ripresa alla volta, e l’export concatena quelle lasciate attive. Cuts non c’è in Free.", "09_cuts.png", "Montaggio Cuts", "Cuts: una traccia per camera. La scheda non compare in Free.", [
        "Cuts non è disponibile in modalità Free. La scheda non compare. Basic, prova di 7 giorni compresa, ce l’ha.",
        "Il montaggio si definisce su ogni ripresa separatamente. Le forbici tagliano una traccia alla testina, in segmenti. Impostazione schermo è di quel segmento, non del layout Mosaico della ripresa. Il montaggio resta su quella ripresa quando cambi modo.",
        "L’export riproduce le riprese attive nell’ordine della libreria. Ciascuna tiene il montaggio Cuts che hai definito per lei. Le riprese non si riordinano.",
        "Una pressione lunga sul numero della ripresa la rende inattiva. Un’altra pressione lunga la rimette. Almeno una ripresa deve restare attiva.",
        "L’audio è la traccia in alto ancora attiva in quel momento.",
    ], H["it"], [
        ["Forbici", "Taglia il film alla testina, in segmenti."],
        ["Numero ripresa", "Tocca per montare quella ripresa. Pressione lunga per renderla inattiva."],
        ["Impostazione schermo", "Layout del segmento corrente. Non quello del Mosaico."],
        ["Esporta", "Le riprese attive, ciascuna col proprio montaggio Cuts."],
    ], "In Free non c’è la scheda Cuts. Apri Licenza per passare a Basic."),
    "In Session e in Cuts il montaggio si definisce su ogni ripresa separatamente. Una pressione lunga sul numero della ripresa la rende inattiva. Almeno una ripresa deve restare attiva.",
    "Cuts non è disponibile in modalità Free. La scheda non compare. Basic, prova compresa, ce l’ha.",
)

# Remaining locales share the same facts. Written in full so the guide is not English.
add(
    "pt",
    page("Mosaico", "Todas as câmaras de uma toma, numa só imagem. O mesmo ecrã no iPhone e no Android.", "07_mosaic.png", "Montagem Mosaico", "Mosaico: todas as câmaras da toma juntas. O som é o do Master.", [
        "Monta-se e exporta-se uma toma de cada vez. Os números sob a pré-visualização mudam de toma. Cada toma guarda a sua disposição.",
        "Todas as câmaras dessa toma estão na imagem. O som é a câmara Master, a primeira registada. Mover um mosaico não muda o som.",
        "Ajuste de ecrã vale só para esta toma. Sync (±2 segundos por câmara) é comum a Mosaico, Session e Cuts.",
        "Deixar uma toma fora de um filme mais longo faz-se em Session ou em Cuts, não no Mosaico.",
    ], H["pt"], [
        ["Ajuste de ecrã", "Pilha, orientação, quadro e máscara desta toma."],
        ["Sync", "Desloca cada câmara até 2 segundos. Comum a Session e Cuts."],
        ["Filtro e forma", "Um aspeto, e em Basic uma forma, por câmara."],
        ["Exportar", "Escreve esta toma."],
    ], "O Mosaico existe em Free e em Basic."),
    page("Session", "Uma câmara para a toma inteira. As tomas que deixa ativas passam uma a seguir à outra. O mesmo ecrã no iPhone e no Android.", "08_session.png", "Montagem Session", "Session: uma câmara por toma, por ordem. Toque longo num número para a deixar de fora.", [
        "O montagem define-se em cada toma à parte. Sob a pré-visualização, escolha a câmara para a toma inteira. Ajuste de ecrã (orientação, quadro, máscara) é só dessa toma. A toma 2 não muda a toma 1.",
        "O filme são as tomas ativas na ordem da biblioteca, cada uma na câmara escolhida. Não se muda de câmara a meio de uma toma. Para isso existe o Cuts.",
        "Um toque longo no número da toma torna-a inativa. O número esbate-se e essa toma sai do filme. Outro toque longo volta a pô-la. Pelo menos uma toma tem de ficar ativa. Uma toma inativa ainda se abre; só a exportação a salta.",
    ], H["pt"], [
        ["Lista de câmaras", "Escolhe a câmara para toda a toma atual."],
        ["Número da toma", "Toque para montar essa toma. Toque longo para a tornar inativa."],
        ["Ajuste de ecrã", "Quadro só desta toma. Reduzir, Ampliar e Ajustar não existem em Session."],
        ["Exportar", "As tomas ativas, uma a seguir à outra."],
    ], "Session existe em Free e em Basic. Pelo menos uma toma fica ativa."),
    page("Cuts", "Uma faixa por câmara. Monta-se uma toma de cada vez, e a exportação encadeia as que ficam ativas. O Cuts não existe em Free.", "09_cuts.png", "Montagem Cuts", "Cuts: uma faixa por câmara. O separador não aparece em Free.", [
        "O Cuts não está disponível no modo Free. O separador não aparece. O Basic, incluindo o teste de 7 dias, tem-no.",
        "O montagem define-se em cada toma à parte. A tesoura corta uma faixa na cabeça de leitura, em segmentos. Ajuste de ecrã é desse segmento, não da disposição Mosaico da toma. A montagem fica nessa toma quando muda de modo.",
        "A exportação reproduz as tomas ativas na ordem da biblioteca. Cada uma guarda a montagem Cuts que definiu para ela. As tomas não se reordenam.",
        "Um toque longo no número da toma torna-a inativa. Outro toque longo volta a pô-la. Pelo menos uma toma tem de ficar ativa.",
        "O som é a faixa de cima que ainda está ativa nesse momento.",
    ], H["pt"], [
        ["Tesoura", "Corta o filme na cabeça de leitura, em segmentos."],
        ["Número da toma", "Toque para montar essa toma. Toque longo para a tornar inativa."],
        ["Ajuste de ecrã", "Disposição do segmento atual. Não a do Mosaico."],
        ["Exportar", "As tomas ativas, cada uma com a sua montagem Cuts."],
    ], "Em Free não há separador Cuts. Abra Licença para passar a Basic."),
    "Em Session e em Cuts o montagem define-se em cada toma à parte. Um toque longo no número da toma torna-a inativa. Pelo menos uma toma tem de ficar ativa.",
    "O Cuts não está disponível no modo Free. O separador não aparece. O Basic, incluindo o teste, tem-no.",
)

# Fix the two grammar slips in European Portuguese ("O montagem" -> "A montagem").
for key in ("session", "cuts"):
    LOCALES["pt"][key]["paras"][0] = LOCALES["pt"][key]["paras"][0].replace("O montagem", "A montagem")
LOCALES["pt"]["per_take"] = LOCALES["pt"]["per_take"].replace("o montagem", "a montagem")

add(
    "pt_BR",
    page("Mosaico", "Todas as câmeras de uma tomada, numa só imagem. A mesma tela no iPhone e no Android.", "07_mosaic.png", "Montagem Mosaico", "Mosaico: todas as câmeras da tomada juntas. O som é o do Master.", [
        "A montagem e a exportação são de uma tomada por vez. Os números sob a pré-visualização trocam a tomada. Cada tomada guarda o próprio layout.",
        "Todas as câmeras dessa tomada estão na imagem. O som é a câmera Master, a primeira registrada. Mover um bloco não muda o som.",
        "Ajuste de tela vale só para esta tomada. Sync (±2 segundos por câmera) é comum a Mosaico, Session e Cuts.",
        "Deixar uma tomada fora de um filme mais longo é em Session ou em Cuts, não no Mosaico.",
    ], H["pt_BR"], [
        ["Ajuste de tela", "Pilha, orientação, quadro e máscara desta tomada."],
        ["Sync", "Desloca cada câmera em até 2 segundos. Comum a Session e Cuts."],
        ["Filtro e forma", "Um visual, e no Basic uma forma, por câmera."],
        ["Exportar", "Grava esta tomada."],
    ], "O Mosaico existe no Free e no Basic."),
    page("Session", "Uma câmera para a tomada inteira. As tomadas que você deixa ativas passam uma depois da outra. A mesma tela no iPhone e no Android.", "08_session.png", "Montagem Session", "Session: uma câmera por tomada, em ordem. Toque longo num número para deixá-la de fora.", [
        "A montagem é definida em cada tomada separadamente. Sob a pré-visualização, escolha a câmera para a tomada inteira. Ajuste de tela (orientação, quadro, máscara) é só dessa tomada. A tomada 2 não muda a tomada 1.",
        "O filme são as tomadas ativas na ordem da biblioteca, cada uma na câmera escolhida. Não se troca de câmera no meio de uma tomada. Para isso existe o Cuts.",
        "Um toque longo no número da tomada a deixa inativa. O número esmaece e essa tomada sai do filme. Outro toque longo a coloca de volta. Pelo menos uma tomada precisa continuar ativa. Uma tomada inativa ainda abre; só a exportação a pula.",
    ], H["pt_BR"], [
        ["Lista de câmeras", "Escolhe a câmera para toda a tomada atual."],
        ["Número da tomada", "Toque para montar essa tomada. Toque longo para deixá-la inativa."],
        ["Ajuste de tela", "Quadro só desta tomada. Reduzir, Ampliar e Ajustar não existem em Session."],
        ["Exportar", "As tomadas ativas, uma depois da outra."],
    ], "Session existe no Free e no Basic. Pelo menos uma tomada continua ativa."),
    page("Cuts", "Uma faixa por câmera. Monta-se uma tomada por vez, e a exportação encadeia as que ficam ativas. O Cuts não existe no Free.", "09_cuts.png", "Montagem Cuts", "Cuts: uma faixa por câmera. A aba não aparece no Free.", [
        "O Cuts não está disponível no modo Free. A aba não aparece. O Basic, inclusive o teste de 7 dias, tem.",
        "A montagem é definida em cada tomada separadamente. A tesoura corta uma faixa na cabeça de reprodução, em segmentos. Ajuste de tela é desse segmento, não do layout Mosaico da tomada. A montagem fica nessa tomada quando você muda de modo.",
        "A exportação reproduz as tomadas ativas na ordem da biblioteca. Cada uma guarda a montagem Cuts que você definiu para ela. As tomadas não são reordenadas.",
        "Um toque longo no número da tomada a deixa inativa. Outro toque longo a coloca de volta. Pelo menos uma tomada precisa continuar ativa.",
        "O som é a faixa de cima que ainda está ativa naquele momento.",
    ], H["pt_BR"], [
        ["Tesoura", "Corta o filme na cabeça de reprodução, em segmentos."],
        ["Número da tomada", "Toque para montar essa tomada. Toque longo para deixá-la inativa."],
        ["Ajuste de tela", "Layout do segmento atual. Não o do Mosaico."],
        ["Exportar", "As tomadas ativas, cada uma com a sua montagem Cuts."],
    ], "No Free não há aba Cuts. Abra Licença para passar ao Basic."),
    "Em Session e em Cuts a montagem é definida em cada tomada separadamente. Um toque longo no número da tomada a deixa inativa. Pelo menos uma tomada precisa continuar ativa.",
    "O Cuts não está disponível no modo Free. A aba não aparece. O Basic, inclusive o teste, tem.",
)

add(
    "nl",
    page("Mozaïek", "Alle camera’s van één opname in één beeld. Hetzelfde scherm op iPhone en Android.", "07_mosaic.png", "Mozaïekmontage", "Mozaïek: alle camera’s van de opname samen. Geluid van de Master.", [
        "U monteert en exporteert één opname tegelijk. De nummers onder het voorbeeld wisselen de opname. Elke opname houdt zijn eigen indeling.",
        "Elke camera van die opname staat in beeld. Het geluid is de Master-camera, de eerst geregistreerde. Een tegel verschuiven verandert het geluid niet.",
        "Weergave instellen geldt alleen voor deze opname. Sync (±2 seconden per camera) geldt voor Mozaïek, Session en Cuts.",
        "Een opname uit een langere film laten vallen doet u in Session of Cuts, niet in Mozaïek.",
    ], H["nl"], [
        ["Weergave instellen", "Stapel, oriëntatie, kader en masker van deze opname."],
        ["Sync", "Schuift elke camera tot 2 seconden. Gedeeld met Session en Cuts."],
        ["Filter en vorm", "Eén look, en met Basic een vorm, per camera."],
        ["Export", "Schrijft deze opname."],
    ], "Mozaïek is er in Free en in Basic."),
    page("Session", "Eén camera voor de hele opname. De opnames die u actief laat, spelen na elkaar. Hetzelfde scherm op iPhone en Android.", "08_session.png", "Session-montage", "Session: één camera per opname, op volgorde. Lang indrukken op een nummer laat die opname weg.", [
        "U zet de montage van elke opname apart. Onder het voorbeeld kiest u de camera voor de hele opname. Weergave instellen (oriëntatie, kader, masker) hoort alleen bij die opname. Opname 2 verandert opname 1 niet.",
        "De film zijn de actieve opnames in bibliotheekvolgorde, elk op de gekozen camera. U wisselt niet van camera midden in een opname. Daarvoor is Cuts.",
        "Lang op het opnamenummer drukken maakt het inactief. Het nummer wordt vaal en die opname valt uit de film. Nog eens lang drukken zet hem terug. Minstens één opname moet actief blijven. Een inactieve opname kunt u nog openen; alleen de export slaat hem over.",
    ], H["nl"], [
        ["Cameralijst", "Kiest de camera voor de hele huidige opname."],
        ["Opnamenummer", "Tik om die opname te monteren. Lang indrukken maakt hem inactief."],
        ["Weergave instellen", "Kader alleen van deze opname. Kleiner, Groter en Passen zijn er niet in Session."],
        ["Export", "De actieve opnames, na elkaar."],
    ], "Session is er in Free en in Basic. Minstens één opname blijft actief."),
    page("Cuts", "Eén spoor per camera. U monteert één opname tegelijk, en de export rijgt de actieve aan elkaar. Cuts is er niet in Free.", "09_cuts.png", "Cuts-montage", "Cuts: één spoor per camera. Het tabblad ontbreekt in Free.", [
        "Cuts is niet beschikbaar in de modus Free. Het tabblad verschijnt niet. Basic, inclusief de proef van 7 dagen, heeft het.",
        "U zet de montage van elke opname apart. De schaar knipt een spoor op de afspeelkop in stukken. Weergave instellen hoort bij dat stuk, niet bij de Mozaïek-indeling van de opname. De montage blijft op die opname als u van modus wisselt.",
        "De export speelt de actieve opnames in bibliotheekvolgorde. Elk houdt de Cuts-montage die u ervoor zette. De opnames zijn niet te herschikken.",
        "Lang op het opnamenummer drukken maakt het inactief. Nog eens lang drukken zet het terug. Minstens één opname moet actief blijven.",
        "Het geluid is het bovenste spoor dat op dat moment nog actief is.",
    ], H["nl"], [
        ["Schaar", "Knipt de film op de afspeelkop in stukken."],
        ["Opnamenummer", "Tik om die opname te monteren. Lang indrukken maakt hem inactief."],
        ["Weergave instellen", "Indeling van het huidige stuk. Niet die van het Mozaïek."],
        ["Export", "De actieve opnames, elk met de eigen Cuts-montage."],
    ], "In Free is er geen Cuts-tabblad. Open Licentie om Basic te krijgen."),
    "In Session en in Cuts zet u de montage van elke opname apart. Lang op het opnamenummer drukken maakt die opname inactief. Minstens één opname moet actief blijven.",
    "Cuts is niet beschikbaar in de modus Free. Het tabblad verschijnt niet. Basic, inclusief de proef, heeft het.",
)

add(
    "pl",
    page("Mozaika", "Wszystkie kamery jednego ujęcia w jednym obrazie. Ten sam ekran na iPhonie i na Androidzie.", "07_mosaic.png", "Montaż Mozaika", "Mozaika: wszystkie kamery ujęcia razem. Dźwięk z Mastera.", [
        "Montuje się i eksportuje jedno ujęcie naraz. Numery pod podglądem zmieniają ujęcie. Każde ujęcie trzyma własny układ.",
        "Każda kamera tego ujęcia jest w obrazie. Dźwięk to kamera Master, pierwsza zarejestrowana. Przesunięcie kafelka nie zmienia dźwięku.",
        "Ustawienie obrazu dotyczy tylko tego ujęcia. Sync (±2 sekundy na kamerę) jest wspólny dla Mozaiki, Session i Cuts.",
        "Wyłączenie ujęcia z dłuższego filmu robi się w Session albo w Cuts, nie w Mozaice.",
    ], H["pl"], [
        ["Ustawienie obrazu", "Stos, orientacja, kadr i maska tego ujęcia."],
        ["Sync", "Przesuwa każdą kamerę do 2 sekund. Wspólne z Session i Cuts."],
        ["Filtr i kształt", "Jeden wygląd, a w Basic kształt, na kamerę."],
        ["Eksport", "Zapisuje to ujęcie."],
    ], "Mozaika jest w Free i w Basic."),
    page("Session", "Jedna kamera na całe ujęcie. Ujęcia, które zostawisz aktywne, idą jedno po drugim. Ten sam ekran na iPhonie i na Androidzie.", "08_session.png", "Montaż Session", "Session: jedna kamera na ujęcie, po kolei. Długie naciśnięcie numeru wyłącza to ujęcie.", [
        "Montaż ustawia się na każdym ujęciu osobno. Pod podglądem wybierz kamerę na całe ujęcie. Ustawienie obrazu (orientacja, kadr, maska) należy tylko do tego ujęcia. Ujęcie 2 nie zmienia ujęcia 1.",
        "Film to aktywne ujęcia w kolejności biblioteki, każde na wybranej kamerze. Nie zmienia się kamery w środku ujęcia. Do tego jest Cuts.",
        "Długie naciśnięcie numeru ujęcia robi je nieaktywnym. Numer blednie i to ujęcie wypada z filmu. Drugie długie naciśnięcie je przywraca. Przynajmniej jedno ujęcie musi zostać aktywne. Nieaktywne ujęcie nadal się otwiera; tylko eksport je pomija.",
    ], H["pl"], [
        ["Lista kamer", "Wybiera kamerę na całe bieżące ujęcie."],
        ["Numer ujęcia", "Dotknięcie montuje to ujęcie. Długie naciśnięcie robi je nieaktywnym."],
        ["Ustawienie obrazu", "Kadr tylko tego ujęcia. Zmniejsz, Powiększ i Dopasuj nie ma w Session."],
        ["Eksport", "Aktywne ujęcia, jedno po drugim."],
    ], "Session jest w Free i w Basic. Przynajmniej jedno ujęcie zostaje aktywne."),
    page("Cuts", "Jedna ścieżka na kamerę. Montuje się jedno ujęcie naraz, a eksport łączy te, które zostają aktywne. Cuts nie ma w Free.", "09_cuts.png", "Montaż Cuts", "Cuts: jedna ścieżka na kamerę. Karty nie ma w Free.", [
        "Cuts nie jest dostępny w trybie Free. Karta się nie pojawia. Basic, łącznie z 7-dniową próbą, go ma.",
        "Montaż ustawia się na każdym ujęciu osobno. Nożyczki tną ścieżkę w głowicy na odcinki. Ustawienie obrazu należy do tego odcinka, nie do układu Mozaiki ujęcia. Montaż zostaje na tym ujęciu przy zmianie trybu.",
        "Eksport odtwarza aktywne ujęcia w kolejności biblioteki. Każde zachowuje montaż Cuts ustawiony dla niego. Ujęć nie przestawia się.",
        "Długie naciśnięcie numeru ujęcia robi je nieaktywnym. Drugie długie naciśnięcie je przywraca. Przynajmniej jedno ujęcie musi zostać aktywne.",
        "Dźwięk to najwyższa ścieżka, która w tej chwili jest jeszcze aktywna.",
    ], H["pl"], [
        ["Nożyczki", "Tnie film w głowicy na odcinki."],
        ["Numer ujęcia", "Dotknięcie montuje to ujęcie. Długie naciśnięcie robi je nieaktywnym."],
        ["Ustawienie obrazu", "Układ bieżącego odcinka. Nie układ Mozaiki."],
        ["Eksport", "Aktywne ujęcia, każde ze swoim montażem Cuts."],
    ], "W Free nie ma karty Cuts. Otwórz Licencję, żeby przejść na Basic."),
    "W Session i w Cuts montaż ustawia się na każdym ujęciu osobno. Długie naciśnięcie numeru ujęcia robi je nieaktywnym. Przynajmniej jedno ujęcie musi zostać aktywne.",
    "Cuts nie jest dostępny w trybie Free. Karta się nie pojawia. Basic, łącznie z próbą, go ma.",
)

add(
    "nl" if False else "el",
    page("Μωσαϊκό", "Όλες οι κάμερες μιας λήψης σε μία εικόνα. Η ίδια οθόνη σε iPhone και Android.", "07_mosaic.png", "Μοντάζ Μωσαϊκό", "Μωσαϊκό: όλες οι κάμερες της λήψης μαζί. Ο ήχος είναι του Master.", [
        "Το μοντάζ και η εξαγωγή γίνονται μία λήψη τη φορά. Οι αριθμοί κάτω από την προεπισκόπηση αλλάζουν λήψη. Κάθε λήψη κρατά τη δική της διάταξη.",
        "Κάθε κάμερα αυτής της λήψης είναι στην εικόνα. Ο ήχος είναι η κάμερα Master, η πρώτη που καταγράφηκε. Η μετακίνηση ενός πλακιδίου δεν αλλάζει τον ήχο.",
        "Η Ρύθμιση προβολής ισχύει μόνο για αυτή τη λήψη. Το Sync (±2 δευτερόλεπτα ανά κάμερα) είναι κοινό σε Μωσαϊκό, Session και Cuts.",
        "Το να μείνει μια λήψη έξω από μια μεγαλύτερη ταινία γίνεται στο Session ή στο Cuts, όχι στο Μωσαϊκό.",
    ], H["el"], [
        ["Ρύθμιση προβολής", "Στοίβα, προσανατολισμός, κάδρο και μάσκα αυτής της λήψης."],
        ["Sync", "Μετατοπίζει κάθε κάμερα έως 2 δευτερόλεπτα. Κοινό με Session και Cuts."],
        ["Φίλτρο και σχήμα", "Μία όψη, και στο Basic ένα σχήμα, ανά κάμερα."],
        ["Εξαγωγή", "Γράφει αυτή τη λήψη."],
    ], "Το Μωσαϊκό υπάρχει σε Free και σε Basic."),
    page("Session", "Μία κάμερα για όλη τη λήψη. Οι λήψεις που αφήνετε ενεργές παίζουν η μία μετά την άλλη. Η ίδια οθόνη σε iPhone και Android.", "08_session.png", "Μοντάζ Session", "Session: μία κάμερα ανά λήψη, με τη σειρά. Παρατεταμένο πάτημα σε αριθμό για να μείνει έξω.", [
        "Το μοντάζ ορίζεται σε κάθε λήψη χωριστά. Κάτω από την προεπισκόπηση διαλέγετε την κάμερα για όλη τη λήψη. Η Ρύθμιση προβολής (προσανατολισμός, κάδρο, μάσκα) ανήκει μόνο σε αυτή τη λήψη. Η λήψη 2 δεν αλλάζει τη λήψη 1.",
        "Η ταινία είναι οι ενεργές λήψεις με τη σειρά της βιβλιοθήκης, καθεμία στην κάμερα που διαλέξατε. Δεν αλλάζει κάμερα στη μέση μιας λήψης. Γι’ αυτό υπάρχει το Cuts.",
        "Παρατεταμένο πάτημα στον αριθμό της λήψης την κάνει ανενεργή. Ο αριθμός σβήνει και αυτή η λήψη βγαίνει από την ταινία. Δεύτερο παρατεταμένο πάτημα την ξαναβάζει. Τουλάχιστον μία λήψη πρέπει να μείνει ενεργή. Μια ανενεργή λήψη ανοίγει ακόμη· μόνο η εξαγωγή την παραλείπει.",
    ], H["el"], [
        ["Λίστα καμερών", "Διαλέγει την κάμερα για όλη την τρέχουσα λήψη."],
        ["Αριθμός λήψης", "Άγγιγμα για μοντάζ αυτής της λήψης. Παρατεταμένο πάτημα για να γίνει ανενεργή."],
        ["Ρύθμιση προβολής", "Κάδρο μόνο αυτής της λήψης. Σμίκρυνση, Μεγέθυνση και Προσαρμογή δεν υπάρχουν στο Session."],
        ["Εξαγωγή", "Οι ενεργές λήψεις, η μία μετά την άλλη."],
    ], "Το Session υπάρχει σε Free και σε Basic. Τουλάχιστον μία λήψη μένει ενεργή."),
    page("Cuts", "Ένα κανάλι ανά κάμερα. Το μοντάζ είναι μία λήψη τη φορά, και η εξαγωγή ενώνει όσες μείνουν ενεργές. Το Cuts δεν υπάρχει σε Free.", "09_cuts.png", "Μοντάζ Cuts", "Cuts: ένα κανάλι ανά κάμερα. Η καρτέλα λείπει σε Free.", [
        "Το Cuts δεν είναι διαθέσιμο στη λειτουργία Free. Η καρτέλα δεν εμφανίζεται. Το Basic, μαζί με τη δοκιμή 7 ημερών, το έχει.",
        "Το μοντάζ ορίζεται σε κάθε λήψη χωριστά. Το ψαλίδι κόβει ένα κανάλι στην κεφαλή, σε τμήματα. Η Ρύθμιση προβολής ανήκει σε αυτό το τμήμα, όχι στη διάταξη Μωσαϊκού της λήψης. Το μοντάζ μένει σε αυτή τη λήψη όταν αλλάζετε λειτουργία.",
        "Η εξαγωγή παίζει τις ενεργές λήψεις με τη σειρά της βιβλιοθήκης. Καθεμία κρατά το μοντάζ Cuts που ορίσατε για αυτή. Οι λήψεις δεν αναδιατάσσονται.",
        "Παρατεταμένο πάτημα στον αριθμό της λήψης την κάνει ανενεργή. Δεύτερο παρατεταμένο πάτημα την ξαναβάζει. Τουλάχιστον μία λήψη πρέπει να μείνει ενεργή.",
        "Ο ήχος είναι το πάνω κανάλι που είναι ακόμα ενεργό εκείνη τη στιγμή.",
    ], H["el"], [
        ["Ψαλίδι", "Κόβει την ταινία στην κεφαλή, σε τμήματα."],
        ["Αριθμός λήψης", "Άγγιγμα για μοντάζ αυτής της λήψης. Παρατεταμένο πάτημα για να γίνει ανενεργή."],
        ["Ρύθμιση προβολής", "Διάταξη του τρέχοντος τμήματος. Όχι αυτή του Μωσαϊκού."],
        ["Εξαγωγή", "Οι ενεργές λήψεις, καθεμία με το δικό της μοντάζ Cuts."],
    ], "Σε Free δεν υπάρχει καρτέλα Cuts. Ανοίξτε την Άδεια για να περάσετε σε Basic."),
    "Σε Session και σε Cuts το μοντάζ ορίζεται σε κάθε λήψη χωριστά. Παρατεταμένο πάτημα στον αριθμό της λήψης την κάνει ανενεργή. Τουλάχιστον μία λήψη πρέπει να μείνει ενεργή.",
    "Το Cuts δεν είναι διαθέσιμο στη λειτουργία Free. Η καρτέλα δεν εμφανίζεται. Το Basic, μαζί με τη δοκιμή, το έχει.",
)

add(
    "tr",
    page("Mozaik", "Bir çekimin tüm kameraları tek görüntüde. iPhone ve Android’de aynı ekran.", "07_mosaic.png", "Mozaik kurgusu", "Mozaik: çekimin tüm kameraları birlikte. Ses Master’dan gelir.", [
        "Kurgu ve dışa aktarma bir çekimdedir. Önizlemenin altındaki numaralar çekimi değiştirir. Her çekim kendi yerleşimini tutar.",
        "O çekimin her kamerası görüntüdedir. Ses, ilk kaydolan Master kameradır. Bir karoyu oynatmak sesi değiştirmez.",
        "Görüntü ayarı yalnız bu çekim içindir. Sync (kamera başına ±2 saniye) Mozaik, Session ve Cuts için ortaktır.",
        "Bir çekimi daha uzun bir filmden çıkarmak Session veya Cuts’ta yapılır, Mozaik’te değil.",
    ], H["tr"], [
        ["Görüntü ayarı", "Bu çekimin yığını, yönü, çerçevesi ve maskesi."],
        ["Sync", "Her kamerayı 2 saniyeye kadar kaydırır. Session ve Cuts ile ortak."],
        ["Filtre ve şekil", "Kamera başına bir görünüm, Basic’te bir şekil."],
        ["Dışa aktar", "Bu çekimi yazar."],
    ], "Mozaik, Free ve Basic’te vardır."),
    page("Session", "Çekimin tamamı için bir kamera. Etkin bıraktığınız çekimler art arda oynar. iPhone ve Android’de aynı ekran.", "08_session.png", "Session kurgusu", "Session: çekim başına bir kamera, sırayla. Bir numaraya uzun basmak o çekimi dışarıda bırakır.", [
        "Kurgu her çekimde ayrı tanımlanır. Önizlemenin altında, çekimin tamamı için kamerayı seçin. Görüntü ayarı (yön, çerçeve, maske) yalnız o çekime aittir. Çekim 2, çekim 1’i değiştirmez.",
        "Film, kitaplık sırasındaki etkin çekimlerdir; her biri seçilen kameradadır. Bir çekimin ortasında kamera değişmez. Bunun için Cuts vardır.",
        "Çekim numarasına uzun basmak onu etkisiz yapar. Numara solar ve o çekim filmden çıkar. Yeniden uzun basmak geri koyar. En az bir çekim etkin kalmalıdır. Etkisiz bir çekim yine açılır; yalnız dışa aktarma onu atlar.",
    ], H["tr"], [
        ["Kamera listesi", "Geçerli çekimin tamamı için kamerayı seçer."],
        ["Çekim numarası", "O çekimi kurmak için dokunun. Etkisiz yapmak için uzun basın."],
        ["Görüntü ayarı", "Yalnız bu çekimin çerçevesi. Küçült, Büyüt ve Sığdır Session’da yoktur."],
        ["Dışa aktar", "Etkin çekimler, birbiri ardına."],
    ], "Session, Free ve Basic’te vardır. En az bir çekim etkin kalır."),
    page("Cuts", "Kamera başına bir iz. Bir çekim kurulur, dışa aktarma etkin kalanları birbirine bağlar. Cuts, Free’de yoktur.", "09_cuts.png", "Cuts kurgusu", "Cuts: kamera başına bir iz. Free’de sekme görünmez.", [
        "Cuts, Free modunda yoktur. Sekme görünmez. 7 günlük deneme dahil Basic’te vardır.",
        "Kurgu her çekimde ayrı tanımlanır. Makas, bir izi oynatma kafasında parçalara böler. Görüntü ayarı o parçaya aittir, çekimin Mozaik yerleşimine değil. Mod değişince kurgu o çekimde kalır.",
        "Dışa aktarma, etkin çekimleri kitaplık sırasında oynatır. Her biri, onun için tanımladığınız Cuts kurgusunu tutar. Çekimler yeniden sıralanamaz.",
        "Çekim numarasına uzun basmak onu etkisiz yapar. Yeniden uzun basmak geri koyar. En az bir çekim etkin kalmalıdır.",
        "Ses, o anda hâlâ etkin olan en üst izdir.",
    ], H["tr"], [
        ["Makas", "Filmi oynatma kafasında parçalara böler."],
        ["Çekim numarası", "O çekimi kurmak için dokunun. Etkisiz yapmak için uzun basın."],
        ["Görüntü ayarı", "Geçerli parçanın yerleşimi. Mozaikin değil."],
        ["Dışa aktar", "Etkin çekimler, her biri kendi Cuts kurgusuyla."],
    ], "Free’de Cuts sekmesi yoktur. Basic için Lisans’ı açın."),
    "Session ve Cuts’ta kurgu her çekimde ayrı tanımlanır. Çekim numarasına uzun basmak o çekimi etkisiz yapar. En az bir çekim etkin kalmalıdır.",
    "Cuts, Free modunda yoktur. Sekme görünmez. Deneme dahil Basic’te vardır.",
)

add(
    "ja",
    page("モザイク", "一つのテイクのすべてのカメラを一つの画面に。iPhone と Android で同じです。", "07_mosaic.png", "モザイク編集", "モザイク: そのテイクの全カメラ。音は Master。", [
        "編集と書き出しはテイクごとです。プレビュー下の番号でテイクを切り替えます。各テイクは自分の配置を持ちます。",
        "そのテイクのすべてのカメラが画面に入ります。音は最初に登録された Master です。タイルを動かしても音は変わりません。",
        "表示設定はこのテイクだけです。Sync（カメラごとに ±2 秒）はモザイク、Session、Cuts で共通です。",
        "長いフィルムからテイクを外すのは Session か Cuts です。モザイクではしません。",
    ], H["ja"], [
        ["表示設定", "このテイクの積み方、向き、フレーム、マスク。"],
        ["Sync", "各カメラを最大 2 秒ずらします。Session と Cuts と共通。"],
        ["フィルターと形", "カメラごとに一つのルック。Basic では形も。"],
        ["書き出し", "このテイクを書き出します。"],
    ], "モザイクは Free でも Basic でも使えます。"),
    page("Session", "テイク全体でカメラは一台。残したテイクが順に再生されます。iPhone と Android で同じです。", "08_session.png", "Session 編集", "Session: テイクごとに一台、順番に。番号を長押しするとそのテイクを外します。", [
        "編集はテイクごとに別です。プレビューの下で、そのテイク全体のカメラを選びます。表示設定（向き、フレーム、マスク）はそのテイクだけです。テイク 2 はテイク 1 を変えません。",
        "フィルムは、ライブラリの順の有効なテイクです。それぞれ選んだカメラです。テイクの途中でカメラは切り替えません。それは Cuts です。",
        "テイク番号を長押しすると無効になります。番号が薄くなり、そのテイクはフィルムから外れます。もう一度長押しすると戻ります。少なくとも一つのテイクは有効のままです。無効なテイクも開けます。書き出しだけが飛ばします。",
    ], H["ja"], [
        ["カメラ一覧", "今のテイク全体のカメラを選びます。"],
        ["テイク番号", "タップでそのテイクを編集。長押しで無効。"],
        ["表示設定", "このテイクのフレームだけ。縮小、拡大、合わせるは Session にはありません。"],
        ["書き出し", "有効なテイクを順に。"],
    ], "Session は Free でも Basic でも使えます。少なくとも一つのテイクは有効のままです。"),
    page("Cuts", "カメラごとに一本のトラック。編集はテイクごとで、書き出しは残したテイクをつなぎます。Cuts は Free にはありません。", "09_cuts.png", "Cuts 編集", "Cuts: カメラごとに一本。Free ではタブがありません。", [
        "Cuts は Free では使えません。タブは出ません。7 日の試用を含む Basic にあります。",
        "編集はテイクごとに別です。はさみは再生位置でトラックを区間に切ります。表示設定はその区間のもので、テイクのモザイク配置ではありません。モードを変えても編集はそのテイクに残ります。",
        "書き出しは、ライブラリの順に有効なテイクを再生します。それぞれに決めた Cuts の編集を保ちます。テイクの順番は変えられません。",
        "テイク番号を長押しすると無効になります。もう一度長押しすると戻ります。少なくとも一つのテイクは有効のままです。",
        "音は、その瞬間まだ有効ないちばん上のトラックです。",
    ], H["ja"], [
        ["はさみ", "再生位置でフィルムを区間に切ります。"],
        ["テイク番号", "タップでそのテイクを編集。長押しで無効。"],
        ["表示設定", "今の区間の配置。モザイクのものではありません。"],
        ["書き出し", "有効なテイク。それぞれ自分の Cuts 編集。"],
    ], "Free に Cuts のタブはありません。Basic はライセンスから。"),
    "Session と Cuts では、編集をテイクごとに別に決めます。テイク番号の長押しでそのテイクを無効にします。少なくとも一つのテイクは有効のままです。",
    "Cuts は Free では使えません。タブは出ません。試用を含む Basic にあります。",
)

add(
    "ko",
    page("모자이크", "한 테이크의 모든 카메라가 한 화면입니다. iPhone과 Android에서 같습니다.", "07_mosaic.png", "모자이크 편집", "모자이크: 그 테이크의 모든 카메라. 소리는 Master.", [
        "편집과 내보내기는 테이크마다입니다. 미리보기 아래 번호가 테이크를 바꿉니다. 각 테이크는 자기 배치를 유지합니다.",
        "그 테이크의 모든 카메라가 화면에 있습니다. 소리는 먼저 등록된 Master 카메라입니다. 타일을 옮겨도 소리는 바뀌지 않습니다.",
        "화면 설정은 이 테이크만입니다. Sync(카메라마다 ±2초)는 모자이크, Session, Cuts가 함께 씁니다.",
        "더 긴 필름에서 테이크를 빼는 것은 Session이나 Cuts입니다. 모자이크가 아닙니다.",
    ], H["ko"], [
        ["화면 설정", "이 테이크의 쌓기, 방향, 프레임, 마스크."],
        ["Sync", "각 카메라를 최대 2초 밉니다. Session, Cuts와 공통."],
        ["필터와 모양", "카메라마다 하나의 룩. Basic에서는 모양도."],
        ["내보내기", "이 테이크를 씁니다."],
    ], "모자이크는 Free와 Basic에 있습니다."),
    page("Session", "테이크 전체에 카메라 하나. 켜 둔 테이크가 차례로 재생됩니다. iPhone과 Android에서 같습니다.", "08_session.png", "Session 편집", "Session: 테이크마다 카메라 하나, 순서대로. 번호를 길게 누르면 그 테이크를 뺍니다.", [
        "편집은 테이크마다 따로 정합니다. 미리보기 아래에서 그 테이크 전체의 카메라를 고릅니다. 화면 설정(방향, 프레임, 마스크)은 그 테이크만의 것입니다. 테이크 2는 테이크 1을 바꾸지 않습니다.",
        "필름은 라이브러리 순서의 켜진 테이크입니다. 각각 고른 카메라입니다. 테이크 중간에 카메라를 바꾸지 않습니다. 그건 Cuts입니다.",
        "테이크 번호를 길게 누르면 꺼집니다. 번호가 흐려지고 그 테이크는 필름에서 빠집니다. 다시 길게 누르면 돌아옵니다. 적어도 하나의 테이크는 켜져 있어야 합니다. 꺼진 테이크도 열 수 있습니다. 내보내기만 건너뜁니다.",
    ], H["ko"], [
        ["카메라 목록", "현재 테이크 전체의 카메라를 고릅니다."],
        ["테이크 번호", "누르면 그 테이크를 편집합니다. 길게 누르면 꺼집니다."],
        ["화면 설정", "이 테이크의 프레임만. 축소, 확대, 맞추기는 Session에 없습니다."],
        ["내보내기", "켜진 테이크를 차례로."],
    ], "Session은 Free와 Basic에 있습니다. 적어도 하나의 테이크는 켜져 있습니다."),
    page("Cuts", "카메라마다 트랙 하나. 편집은 테이크마다이고, 내보내기는 켜 둔 테이크를 잇습니다. Cuts는 Free에 없습니다.", "09_cuts.png", "Cuts 편집", "Cuts: 카메라마다 트랙 하나. Free에는 탭이 없습니다.", [
        "Cuts는 Free 모드에서 쓸 수 없습니다. 탭이 나타나지 않습니다. 7일 체험을 포함한 Basic에 있습니다.",
        "편집은 테이크마다 따로 정합니다. 가위는 재생 머리에서 트랙을 구간으로 자릅니다. 화면 설정은 그 구간의 것이고, 테이크의 모자이크 배치가 아닙니다. 모드를 바꿔도 편집은 그 테이크에 남습니다.",
        "내보내기는 라이브러리 순서로 켜진 테이크를 재생합니다. 각각에 정해 둔 Cuts 편집을 유지합니다. 테이크 순서는 바꿀 수 없습니다.",
        "테이크 번호를 길게 누르면 꺼집니다. 다시 길게 누르면 돌아옵니다. 적어도 하나의 테이크는 켜져 있어야 합니다.",
        "소리는 그 순간 아직 켜진 맨 위 트랙입니다.",
    ], H["ko"], [
        ["가위", "재생 머리에서 필름을 구간으로 자릅니다."],
        ["테이크 번호", "누르면 그 테이크를 편집합니다. 길게 누르면 꺼집니다."],
        ["화면 설정", "현재 구간의 배치. 모자이크의 배치가 아닙니다."],
        ["내보내기", "켜진 테이크. 각각 자신의 Cuts 편집."],
    ], "Free에는 Cuts 탭이 없습니다. Basic은 라이선스에서."),
    "Session과 Cuts에서는 편집을 테이크마다 따로 정합니다. 테이크 번호를 길게 누르면 그 테이크가 꺼집니다. 적어도 하나의 테이크는 켜져 있어야 합니다.",
    "Cuts는 Free 모드에서 쓸 수 없습니다. 탭이 나타나지 않습니다. 체험을 포함한 Basic에 있습니다.",
)

add(
    "zh",
    page("马赛克", "一个片段的所有相机在同一画面里。iPhone 和 Android 相同。", "07_mosaic.png", "马赛克剪辑", "马赛克：该片段的所有相机。声音来自 Master。", [
        "剪辑和导出一次一个片段。预览下方的编号用来切换片段。每个片段保留自己的布局。",
        "该片段的每台相机都在画面里。声音是最先登记的 Master 相机。移动一块不会改变声音。",
        "显示设置只属于这个片段。Sync（每台相机 ±2 秒）在马赛克、Session 和 Cuts 之间共用。",
        "把一个片段从更长的影片里去掉，是在 Session 或 Cuts 里做的，不是在马赛克里。",
    ], H["zh"], [
        ["显示设置", "这个片段的堆叠、方向、画框和遮罩。"],
        ["Sync", "每台相机最多挪 2 秒。与 Session、Cuts 共用。"],
        ["滤镜和形状", "每台相机一个样子；Basic 还可以有形状。"],
        ["导出", "写出这个片段。"],
    ], "马赛克在 Free 和 Basic 里都有。"),
    page("Session", "整个片段用一台相机。留下的片段按顺序播放。iPhone 和 Android 相同。", "08_session.png", "Session 剪辑", "Session：每个片段一台相机，按顺序。长按编号可去掉该片段。", [
        "剪辑在每个片段上单独设定。在预览下方，为整个片段选择相机。显示设置（方向、画框、遮罩）只属于这个片段。片段 2 不会改变片段 1。",
        "影片是资料库顺序里仍然启用的片段，各自用选定的相机。片段中间不能换相机。那是 Cuts。",
        "长按片段编号会把它关掉。编号变淡，该片段退出影片。再长按一次会加回来。至少要有一个片段保持启用。关掉的片段仍可打开；只有导出会跳过它。",
    ], H["zh"], [
        ["相机列表", "为当前整个片段选择相机。"],
        ["片段编号", "点按编辑该片段。长按把它关掉。"],
        ["显示设置", "只属于这个片段的画框。缩小、放大、适应不在 Session 里。"],
        ["导出", "启用的片段，一个接一个。"],
    ], "Session 在 Free 和 Basic 里都有。至少有一个片段保持启用。"),
    page("Cuts", "每台相机一条轨道。一次编辑一个片段，导出把留下的片段接起来。Cuts 在 Free 里没有。", "09_cuts.png", "Cuts 剪辑", "Cuts：每台相机一条轨道。Free 里没有这个标签。", [
        "Cuts 在 Free 模式里不可用。标签不会出现。Basic 有，包括 7 天试用。",
        "剪辑在每个片段上单独设定。剪刀在播放头把一条轨道切成段。显示设置属于这一段，不属于该片段的马赛克布局。换模式后，剪辑仍留在这个片段上。",
        "导出按资料库顺序播放启用的片段。每一段保留你为它设定的 Cuts 剪辑。片段不能重排。",
        "长按片段编号会把它关掉。再长按一次会加回来。至少要有一个片段保持启用。",
        "声音是此刻仍启用的最上面那条轨道。",
    ], H["zh"], [
        ["剪刀", "在播放头把影片切成段。"],
        ["片段编号", "点按编辑该片段。长按把它关掉。"],
        ["显示设置", "当前这一段的布局。不是马赛克的布局。"],
        ["导出", "启用的片段，各自带着自己的 Cuts 剪辑。"],
    ], "Free 里没有 Cuts 标签。要 Basic，请打开许可。"),
    "在 Session 和 Cuts 里，剪辑是在每个片段上单独设定的。长按片段编号会把该片段关掉。至少要有一个片段保持启用。",
    "Cuts 在 Free 模式里不可用。标签不会出现。Basic 有，包括试用。",
)

add(
    "zh_TW",
    page("馬賽克", "一個片段的所有相機在同一個畫面。iPhone 與 Android 相同。", "07_mosaic.png", "馬賽克剪接", "馬賽克：該片段的所有相機。聲音來自 Master。", [
        "剪接和輸出一次一個片段。預覽下方的編號用來切換片段。每個片段保留自己的配置。",
        "該片段的每台相機都在畫面裡。聲音是最先登記的 Master 相機。移動一塊不會改變聲音。",
        "顯示設定只屬於這個片段。Sync（每台相機 ±2 秒）在馬賽克、Session 與 Cuts 之間共用。",
        "把一個片段從更長的影片裡拿掉，是在 Session 或 Cuts 裡做的，不是在馬賽克裡。",
    ], H["zh_TW"], [
        ["顯示設定", "這個片段的堆疊、方向、畫框與遮罩。"],
        ["Sync", "每台相機最多挪 2 秒。與 Session、Cuts 共用。"],
        ["濾鏡和形狀", "每台相機一個樣子；Basic 還可以有形狀。"],
        ["輸出", "寫出這個片段。"],
    ], "馬賽克在 Free 與 Basic 都有。"),
    page("Session", "整個片段用一台相機。留下的片段依序播放。iPhone 與 Android 相同。", "08_session.png", "Session 剪接", "Session：每個片段一台相機，依序。長按編號可拿掉該片段。", [
        "剪接在每個片段上分開設定。在預覽下方，為整個片段選擇相機。顯示設定（方向、畫框、遮罩）只屬於這個片段。片段 2 不會改變片段 1。",
        "影片是資料庫順序裡仍然啟用的片段，各自用選定的相機。片段中間不能換相機。那是 Cuts。",
        "長按片段編號會把它關掉。編號變淡，該片段退出影片。再長按一次會加回來。至少要有一個片段保持啟用。關掉的片段仍可打開；只有輸出會跳過它。",
    ], H["zh_TW"], [
        ["相機列表", "為目前整個片段選擇相機。"],
        ["片段編號", "點一下剪接該片段。長按把它關掉。"],
        ["顯示設定", "只屬於這個片段的畫框。縮小、放大、符合不在 Session。"],
        ["輸出", "啟用的片段，一個接一個。"],
    ], "Session 在 Free 與 Basic 都有。至少有一個片段保持啟用。"),
    page("Cuts", "每台相機一條軌。一次剪接一個片段，輸出把留下的片段接起來。Cuts 在 Free 裡沒有。", "09_cuts.png", "Cuts 剪接", "Cuts：每台相機一條軌。Free 裡沒有這個標籤。", [
        "Cuts 在 Free 模式不可用。標籤不會出現。Basic 有，包括 7 天試用。",
        "剪接在每個片段上分開設定。剪刀在播放頭把一條軌切成段。顯示設定屬於這一段，不屬於該片段的馬賽克配置。換模式後，剪接仍留在這個片段上。",
        "輸出依資料庫順序播放啟用的片段。每一段保留你為它設定的 Cuts 剪接。片段不能重排。",
        "長按片段編號會把它關掉。再長按一次會加回來。至少要有一個片段保持啟用。",
        "聲音是此刻仍啟用的最上面那條軌。",
    ], H["zh_TW"], [
        ["剪刀", "在播放頭把影片切成段。"],
        ["片段編號", "點一下剪接該片段。長按把它關掉。"],
        ["顯示設定", "目前這一段的配置。不是馬賽克的配置。"],
        ["輸出", "啟用的片段，各自帶著自己的 Cuts 剪接。"],
    ], "Free 裡沒有 Cuts 標籤。要 Basic，請打開授權。"),
    "在 Session 與 Cuts 裡，剪接是在每個片段上分開設定的。長按片段編號會把該片段關掉。至少要有一個片段保持啟用。",
    "Cuts 在 Free 模式不可用。標籤不會出現。Basic 有，包括試用。",
)

add(
    "th",
    page("โมเสก", "กล้องทั้งหมดของเทคหนึ่งอยู่ในภาพเดียว หน้าจอเดียวกันบน iPhone และ Android", "07_mosaic.png", "ตัดต่อโมเสก", "โมเสก: กล้องทั้งหมดของเทค เสียงมาจาก Master", [
        "ตัดต่อและส่งออกทีละเทค ตัวเลขใต้ตัวอย่างเปลี่ยนเทค แต่ละเทคเก็บผังของตัวเอง",
        "กล้องทุกตัวของเทคนั้นอยู่ในภาพ เสียงคือกล้อง Master ตัวที่ลงทะเบียนก่อน เลื่อนแผ่นไม่เปลี่ยนเสียง",
        "ตั้งค่าการแสดงใช้กับเทคนี้เท่านั้น Sync (±2 วินาทีต่อกล้อง) ใช้ร่วมกันในโมเสก Session และ Cuts",
        "การเอาเทคออกจากฟิล์มที่ยาวกว่าทำใน Session หรือ Cuts ไม่ใช่ในโมเสก",
    ], H["th"], [
        ["ตั้งค่าการแสดง", "การวาง ทิศทาง กรอบ และมาสก์ของเทคนี้"],
        ["Sync", "เลื่อนแต่ละกล้องได้ถึง 2 วินาที ใช้ร่วมกับ Session และ Cuts"],
        ["ฟิลเตอร์และรูปทรง", "ลุคหนึ่งต่อกล้อง และใน Basic มีรูปทรง"],
        ["ส่งออก", "เขียนเทคนี้"],
    ], "โมเสกมีทั้งใน Free และ Basic"),
    page("Session", "กล้องหนึ่งตัวทั้งเทค เทคที่เปิดไว้เล่นต่อกัน หน้าจอเดียวกันบน iPhone และ Android", "08_session.png", "ตัดต่อ Session", "Session: กล้องหนึ่งตัวต่อเทค ตามลำดับ กดค้างที่เลขเพื่อเอาเทคนั้นออก", [
        "กำหนดการตัดต่อแยกกันในแต่ละเทค ใต้ตัวอย่าง เลือกกล้องสำหรับทั้งเทค ตั้งค่าการแสดง (ทิศทาง กรอบ มาสก์) เป็นของเทคนั้นเท่านั้น เทค 2 ไม่เปลี่ยนเทค 1",
        "ฟิล์มคือเทคที่ยังเปิด ตามลำดับในคลัง แต่ละเทคใช้กล้องที่เลือก ไม่สลับกล้องกลางเทค สำหรับนั้นคือ Cuts",
        "กดค้างที่เลขเทคเพื่อทำให้ไม่ทำงาน เลขจาง และเทคนั้นออกจากฟิล์ม กดค้างอีกครั้งเพื่อนำกลับ ต้องมีอย่างน้อยหนึ่งเทคที่ยังทำงาน เทคที่ไม่ทำงานยังเปิดได้ มีแต่การส่งออกที่ข้าม",
    ], H["th"], [
        ["รายการกล้อง", "เลือกกล้องสำหรับทั้งเทคปัจจุบัน"],
        ["เลขเทค", "แตะเพื่อตัดต่อเทคนั้น กดค้างเพื่อทำให้ไม่ทำงาน"],
        ["ตั้งค่าการแสดง", "กรอบของเทคนี้เท่านั้น ย่อ ขยาย และพอดีไม่มีใน Session"],
        ["ส่งออก", "เทคที่ทำงาน ต่อกัน"],
    ], "Session มีทั้งใน Free และ Basic ต้องมีอย่างน้อยหนึ่งเทคที่ยังทำงาน"),
    page("Cuts", "หนึ่งแทร็กต่อกล้อง ตัดต่อทีละเทค และการส่งออกต่อเทคที่เปิดไว้ Cuts ไม่มีใน Free", "09_cuts.png", "ตัดต่อ Cuts", "Cuts: หนึ่งแทร็กต่อกล้อง ใน Free ไม่มีแท็บ", [
        "Cuts ไม่มีในโหมด Free แท็บไม่ปรากฏ Basic มี รวมช่วงทดลอง 7 วัน",
        "กำหนดการตัดต่อแยกกันในแต่ละเทค กรรไกรตัดแทร็กที่หัวเล่นเป็นช่วง ตั้งค่าการแสดงเป็นของช่วงนั้น ไม่ใช่ผังโมเสกของเทค การตัดต่ออยู่กับเทคนั้นเมื่อเปลี่ยนโหมด",
        "การส่งออกเล่นเทคที่ทำงานตามลำดับในคลัง แต่ละเทคเก็บการตัดต่อ Cuts ที่กำหนดไว้ จัดลำดับเทคใหม่ไม่ได้",
        "กดค้างที่เลขเทคเพื่อทำให้ไม่ทำงาน กดค้างอีกครั้งเพื่อนำกลับ ต้องมีอย่างน้อยหนึ่งเทคที่ยังทำงาน",
        "เสียงคือแทร็กบนสุดที่ยังทำงานในขณะนั้น",
    ], H["th"], [
        ["กรรไกร", "ตัดฟิล์มที่หัวเล่นเป็นช่วง"],
        ["เลขเทค", "แตะเพื่อตัดต่อเทคนั้น กดค้างเพื่อทำให้ไม่ทำงาน"],
        ["ตั้งค่าการแสดง", "ผังของช่วงปัจจุบัน ไม่ใช่ของโมเสก"],
        ["ส่งออก", "เทคที่ทำงาน แต่ละเทคกับการตัดต่อ Cuts ของตัวเอง"],
    ], "ใน Free ไม่มีแท็บ Cuts เปิดใบอนุญาตเพื่อใช้ Basic"),
    "ใน Session และ Cuts กำหนดการตัดต่อแยกกันในแต่ละเทค กดค้างที่เลขเทคเพื่อทำให้เทคนั้นไม่ทำงาน ต้องมีอย่างน้อยหนึ่งเทคที่ยังทำงาน",
    "Cuts ไม่มีในโหมด Free แท็บไม่ปรากฏ Basic มี รวมช่วงทดลอง",
)

# The silly `nl if False` branch must not have created a duplicate. el is the key.
assert "el" in LOCALES and "nl" in LOCALES
assert set(LOCALES) == {
    "en", "fr", "de", "es", "it", "pt", "pt_BR", "nl", "pl", "el", "tr",
    "ja", "ko", "zh", "zh_TW", "th",
}

public = {
    lang: {k: v for k, v in pack.items() if k in ("mosaic", "session", "cuts")}
    for lang, pack in LOCALES.items()
}
for lang, pack in public.items():
    for mode in ("mosaic", "session", "cuts"):
        assert pack[mode]["paras"], lang
        assert len(pack[mode]["rows"]) == 4, (lang, mode)
        assert pack[mode]["headers"]

body = json.dumps(public, ensure_ascii=False, indent=2)
OUT.write_text(
    "/* Generated by _gen_mode_i18n.py. Do not edit. */\n"
    "window.VW_MODE_I18N = " + body + ";\n",
    encoding="utf-8",
)
print(OUT, OUT.stat().st_size)

for name, title in (
    ("mode-mosaic.html", "Mosaic"),
    ("mode-session.html", "Session"),
    ("mode-cuts.html", "Cuts"),
):
    (ROOT / name).write_text(TPL.replace("__TITLE__", title), encoding="utf-8")
    print("wrote", name)
