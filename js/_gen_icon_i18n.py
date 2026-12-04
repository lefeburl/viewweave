#!/usr/bin/env python3
"""Generate docs/legal/js/icons_i18n.js. Do not hand-edit the .js file."""
import json
from pathlib import Path

OUT = Path(__file__).with_name("icons_i18n.js")


def page(h1, lead, shot, alt, cap, headers, rows, callout):
    return {
        "h1": h1,
        "lead": lead,
        "shot": shot,
        "shot_alt": alt,
        "shot_cap": cap,
        "headers": headers,
        "rows": rows,
        "callout": callout,
    }


def pack(capture, edit):
    return {"capture": capture, "edit": edit}


# Same controls on iPhone and Android. Capture shot is the viewfinder row.
# Edit shot is the existing per-locale montage screen (07_mosaic.png).

LOCALES = {
    "en": pack(
        page(
            "Capture icons",
            "These controls sit on the viewfinder. They are the same on iPhone and Android. A joining camera does not get the record button.",
            "10_capture_icons.png",
            "Capture controls on the viewfinder",
            "The same icon row on iPhone and Android. The red button is Classic record on the Master.",
            ["Icon", "What it does", "When"],
            [
                ["EXPO", "Exposure compensation.", "Classic and Instant."],
                ["FILTER", "A look on the recorded image.", "Classic only. Hidden in Instant."],
                ["NIGHT", "Night exposure.", "Basic or above. Both modes."],
                ["Grid", "Grid overlay and a horizon level.", "Both modes."],
                ["Shapes", "Cycles None, circle, oval, square, hexagon, star, heart. There is no triangle.", "Basic or above. Hidden on Free."],
                ["Stabilization", "Steadies the recorded image. Off until you turn it on. Grey if this phone cannot.", "Basic or above, and only if the phone supports it."],
                ["Flip camera", "Switches front and back.", "Disabled in Instant, and while a Classic take is recording."],
                ["1x / 2x", "Optical zoom stops. Tap and a wheel runs up to this phone’s maximum.", "Both modes."],
                ["Red button", "Record, then stop.", "Master only, Classic mode."],
                ["Instant mark", "Replaces the red button. Marks a moment; the cameras are already recording.", "Master only, Instant mode."],
                ["Library", "Opens the takes.", "Both modes."],
                ["Back", "Returns to the waiting room.", "Both modes."],
                ["Video / Instant and the camera count", "The mode, and how many phones are in the session.", "Top of the viewfinder."],
            ],
            "A joining camera shows the tools but no red button and no Instant mark. Only the Master records or marks.",
        ),
        page(
            "Montage icons",
            "These controls sit on the edit screen. They are the same on iPhone and Android.",
            "07_mosaic.png",
            "Montage screen with Mosaic, Session and Cuts",
            "Mode buttons, the tool row, and the three icons down the side of the preview. Same on iPhone and Android.",
            ["Icon", "What it does", "When"],
            [
                ["Mosaic", "All cameras together. Sound comes from the Master.", "Every licence."],
                ["Session", "One camera per take, takes played in order. Long-press a take to leave it out.", "Every licence."],
                ["Cuts", "One track per camera. Sound comes from the top track that is still on.", "Basic or above."],
                ["Scissors", "Splits the film at the playhead into segments.", "Cuts."],
                ["Chevron", "Folds or opens the short hint under the mode buttons.", "All three modes."],
                ["Display Setup", "Opens framing for the preview.", "All three modes."],
                ["Sync", "Nudges each angle by up to 2 seconds. The offset is shared by Mosaic, Session and Cuts.", "All three modes."],
                ["Filter", "One look per video.", "All three modes."],
                ["Shapes", "A shape mask on one video. With a single video it follows the frame mask.", "Basic or above."],
                ["Options", "Export options.", "All three modes."],
                ["Export", "Writes the film.", "All three modes."],
                ["Shape, beside the preview", "Cycles the frame mask: none, then the same shapes as capture. No triangle.", "Basic or above."],
                ["Orientation, beside the preview", "Auto, Portrait, Landscape, Square.", "All three modes. Square only switches Outer and Inner."],
                ["Frame, beside the preview", "Outer, Centered, Inner, Custom.", "Hidden while orientation is Auto."],
                ["Shrink, Expand, Fit", "Under the preview in Display Setup. The three buttons are hidden in Session.", "Display Setup."],
                ["Menu", "Align to the smallest frame, and apply the display setup to every video.", "Display Setup."],
            ],
            "Mosaic sound is the Master. Cuts sound is the highest track that is still active.",
        ),
    ),
    "fr": pack(
        page(
            "Icônes de prise",
            "Ces commandes sont sur le viseur. Elles sont les mêmes sur iPhone et sur Android. Une caméra qui rejoint n’a pas le bouton d’enregistrement.",
            "10_capture_icons.png",
            "Commandes de prise sur le viseur",
            "La même rangée sur iPhone et Android. Le bouton rouge est l’enregistrement Classic du Master.",
            ["Icône", "Rôle", "Quand"],
            [
                ["EXPO", "Correction d’exposition.", "Classic et Instant."],
                ["FILTRE", "Un rendu sur l’image enregistrée.", "Classic seulement. Masqué en Instant."],
                ["NUIT", "Exposition de nuit.", "Basic ou plus. Les deux modes."],
                ["Grille", "Grille et niveau d’horizon.", "Les deux modes."],
                ["Formes", "Enchaîne Aucune, cercle, ovale, carré, hexagone, étoile, cœur. Pas de triangle.", "Basic ou plus. Masqué en Free."],
                ["Stabilisation", "Stabilise l’image enregistrée. Éteinte tant que vous ne l’activez pas. Grisée si le téléphone ne peut pas.", "Basic ou plus, et seulement si le téléphone le permet."],
                ["Retourner", "Passe de la caméra arrière à la caméra avant.", "Désactivé en Instant, et pendant un enregistrement Classic."],
                ["1x / 2x", "Paliers de zoom optique. Un toucher ouvre une molette jusqu’au maximum du téléphone.", "Les deux modes."],
                ["Bouton rouge", "Enregistrer, puis arrêter.", "Master seulement, mode Classic."],
                ["Marque Instant", "Remplace le bouton rouge. Pose une marque ; les caméras tournent déjà.", "Master seulement, mode Instant."],
                ["Bibliothèque", "Ouvre les prises.", "Les deux modes."],
                ["Retour", "Revient à la salle d’attente.", "Les deux modes."],
                ["Vidéo / Instant et le nombre de caméras", "Le mode, et combien de téléphones sont dans la session.", "En haut du viseur."],
            ],
            "Une caméra qui rejoint voit les outils, mais ni bouton rouge ni marque Instant. Seul le Master enregistre ou marque.",
        ),
        page(
            "Icônes de montage",
            "Ces commandes sont sur l’écran de montage. Elles sont les mêmes sur iPhone et sur Android.",
            "07_mosaic.png",
            "Écran de montage avec Mosaïque, Session et Cuts",
            "Boutons de mode, rangée d’outils, et les trois icônes le long de l’aperçu. Pareil sur iPhone et Android.",
            ["Icône", "Rôle", "Quand"],
            [
                ["Mosaïque", "Toutes les caméras ensemble. Le son vient du Master.", "Toutes les licences."],
                ["Session", "Une caméra par prise, prises à la suite. Appui long sur une prise pour l’écarter.", "Toutes les licences."],
                ["Cuts", "Une piste par caméra. Le son vient de la piste du haut encore active.", "Basic ou plus."],
                ["Ciseaux", "Coupe le film à la tête de lecture, en segments.", "Cuts."],
                ["Chevron", "Replie ou ouvre l’indication sous les boutons de mode.", "Les trois modes."],
                ["Réglage affichage", "Ouvre le cadrage de l’aperçu.", "Les trois modes."],
                ["Sync", "Décale chaque angle jusqu’à 2 secondes. Le décalage est commun à Mosaïque, Session et Cuts.", "Les trois modes."],
                ["Filtre", "Un rendu par vidéo.", "Les trois modes."],
                ["Formes", "Un masque de forme sur une vidéo. Avec une seule vidéo, il suit le masque du cadre.", "Basic ou plus."],
                ["Options", "Options d’export.", "Les trois modes."],
                ["Export", "Écrit le film.", "Les trois modes."],
                ["Forme, à côté de l’aperçu", "Fait défiler le masque du cadre : aucun, puis les mêmes formes qu’à la prise. Pas de triangle.", "Basic ou plus."],
                ["Orientation, à côté de l’aperçu", "Auto, Portrait, Paysage, Carré.", "Les trois modes. Carré ne bascule qu’entre Extérieur et Intérieur."],
                ["Cadre, à côté de l’aperçu", "Extérieur, Centré, Intérieur, Personnalisé.", "Masqué tant que l’orientation est Auto."],
                ["Diminuer, Agrandir, Ajuster", "Sous l’aperçu dans Réglage affichage. Les trois boutons sont masqués en Session.", "Réglage affichage."],
                ["Menu", "Aligner sur le plus petit cadre, et appliquer le réglage d’affichage à toutes les vidéos.", "Réglage affichage."],
            ],
            "Le son de la Mosaïque est celui du Master. Le son de Cuts est la piste la plus haute encore active.",
        ),
    ),
}


def de():
    h = ["Symbol", "Wirkung", "Wann"]
    return pack(
        page(
            "Aufnahme-Symbole",
            "Diese Tasten liegen auf dem Sucher. Sie sind auf iPhone und Android dieselben. Eine beitretende Kamera hat keine Aufnahmetaste.",
            "10_capture_icons.png",
            "Aufnahmesteuerung auf dem Sucher",
            "Dieselbe Symbolleiste auf iPhone und Android. Der rote Knopf ist die Classic-Aufnahme des Masters.",
            h,
            [
                ["EXPO", "Belichtungskorrektur.", "Classic und Instant."],
                ["FILTER", "Ein Look auf dem aufgenommenen Bild.", "Nur Classic. In Instant ausgeblendet."],
                ["NIGHT", "Nachtbelichtung.", "Basic oder höher. Beide Modi."],
                ["Raster", "Raster und Horizont.", "Beide Modi."],
                ["Formen", "Wechselt Keine, Kreis, Oval, Quadrat, Sechseck, Stern, Herz. Kein Dreieck.", "Basic oder höher. In Free ausgeblendet."],
                ["Stabilisierung", "Beruhigt das aufgenommene Bild. Aus, bis Sie sie einschalten. Grau, wenn das Telefon es nicht kann.", "Basic oder höher, und nur wenn das Telefon es kann."],
                ["Kamera wechseln", "Zwischen hinten und vorne.", "Gesperrt in Instant und während einer Classic-Aufnahme."],
                ["1x / 2x", "Optische Zoomstufen. Tippen öffnet ein Rad bis zum Maximum des Telefons.", "Beide Modi."],
                ["Roter Knopf", "Aufnehmen, dann stoppen.", "Nur Master, Classic."],
                ["Instant-Marke", "Ersetzt den roten Knopf. Setzt eine Marke; die Kameras laufen schon.", "Nur Master, Instant."],
                ["Bibliothek", "Öffnet die Aufnahmen.", "Beide Modi."],
                ["Zurück", "Zurück in den Warteraum.", "Beide Modi."],
                ["Video / Instant und die Kamerazahl", "Der Modus und wie viele Telefone in der Sitzung sind.", "Oben im Sucher."],
            ],
            "Eine beitretende Kamera zeigt die Werkzeuge, aber keinen roten Knopf und keine Instant-Marke. Nur der Master nimmt auf oder markiert.",
        ),
        page(
            "Schnitt-Symbole",
            "Diese Tasten liegen auf dem Schnittbildschirm. Sie sind auf iPhone und Android dieselben.",
            "07_mosaic.png",
            "Schnitt mit Mosaik, Session und Cuts",
            "Modustasten, Werkzeugleiste und die drei Symbole neben der Vorschau. Gleich auf iPhone und Android.",
            h,
            [
                ["Mosaik", "Alle Kameras zusammen. Ton vom Master.", "Jede Lizenz."],
                ["Session", "Eine Kamera pro Aufnahme, Aufnahmen nacheinander. Lang drücken, um eine auszulassen.", "Jede Lizenz."],
                ["Cuts", "Eine Spur pro Kamera. Ton von der obersten Spur, die noch an ist.", "Basic oder höher."],
                ["Schere", "Schneidet den Film an der Abspielposition in Abschnitte.", "Cuts."],
                ["Winkel", "Klappt den kurzen Hinweis unter den Modustasten auf oder zu.", "Alle drei Modi."],
                ["Anzeige einrichten", "Öffnet die Rahmung der Vorschau.", "Alle drei Modi."],
                ["Sync", "Verschiebt jeden Winkel um bis zu 2 Sekunden. Der Versatz gilt für Mosaik, Session und Cuts.", "Alle drei Modi."],
                ["Filter", "Ein Look pro Video.", "Alle drei Modi."],
                ["Formen", "Eine Formmaske auf einem Video. Bei einem einzelnen Video folgt sie der Rahmenmaske.", "Basic oder höher."],
                ["Optionen", "Exportoptionen.", "Alle drei Modi."],
                ["Export", "Schreibt den Film.", "Alle drei Modi."],
                ["Form neben der Vorschau", "Wechselt die Rahmenmaske: keine, dann dieselben Formen wie bei der Aufnahme. Kein Dreieck.", "Basic oder höher."],
                ["Ausrichtung neben der Vorschau", "Auto, Hochformat, Querformat, Quadrat.", "Alle drei Modi. Quadrat wechselt nur zwischen Außen und Innen."],
                ["Rahmen neben der Vorschau", "Außen, Zentriert, Innen, Eigen.", "Ausgeblendet, solange die Ausrichtung Auto ist."],
                ["Verkleinern, Vergrößern, Einpassen", "Unter der Vorschau in Anzeige einrichten. Die drei Tasten sind in Session ausgeblendet.", "Anzeige einrichten."],
                ["Menü", "Am kleinsten Rahmen ausrichten und die Anzeige auf jedes Video anwenden.", "Anzeige einrichten."],
            ],
            "Mosaik-Ton ist der Master. Cuts-Ton ist die oberste Spur, die noch aktiv ist.",
        ),
    )


def es():
    h = ["Icono", "Qué hace", "Cuándo"]
    return pack(
        page(
            "Iconos de captura",
            "Estos controles están en el visor. Son los mismos en iPhone y en Android. Una cámara que se une no tiene el botón de grabación.",
            "10_capture_icons.png",
            "Controles de captura en el visor",
            "La misma fila en iPhone y Android. El botón rojo es la grabación Classic del Master.",
            h,
            [
                ["EXPO", "Compensación de exposición.", "Classic e Instant."],
                ["FILTRO", "Un aspecto sobre la imagen grabada.", "Solo Classic. Oculto en Instant."],
                ["NOCHE", "Exposición nocturna.", "Basic o superior. Ambos modos."],
                ["Rejilla", "Rejilla y nivel del horizonte.", "Ambos modos."],
                ["Formas", "Pasa por Ninguna, círculo, óvalo, cuadrado, hexágono, estrella, corazón. No hay triángulo.", "Basic o superior. Oculto en Free."],
                ["Estabilización", "Estabiliza la imagen grabada. Apagada hasta que la active. Gris si el teléfono no puede.", "Basic o superior, y solo si el teléfono lo permite."],
                ["Cambiar cámara", "Pasa de trasera a frontal.", "Desactivado en Instant y durante una toma Classic."],
                ["1x / 2x", "Pasos de zoom óptico. Un toque abre una rueda hasta el máximo del teléfono.", "Ambos modos."],
                ["Botón rojo", "Grabar y luego parar.", "Solo el Master, modo Classic."],
                ["Marca Instant", "Sustituye al botón rojo. Marca un momento; las cámaras ya están grabando.", "Solo el Master, modo Instant."],
                ["Biblioteca", "Abre las tomas.", "Ambos modos."],
                ["Atrás", "Vuelve a la sala de espera.", "Ambos modos."],
                ["Vídeo / Instant y el número de cámaras", "El modo y cuántos teléfonos hay en la sesión.", "Arriba del visor."],
            ],
            "Una cámara que se une ve las herramientas, pero ni botón rojo ni marca Instant. Solo el Master graba o marca.",
        ),
        page(
            "Iconos de montaje",
            "Estos controles están en la pantalla de montaje. Son los mismos en iPhone y en Android.",
            "07_mosaic.png",
            "Montaje con Mosaico, Session y Cuts",
            "Botones de modo, fila de herramientas y los tres iconos junto a la vista previa. Igual en iPhone y Android.",
            h,
            [
                ["Mosaico", "Todas las cámaras juntas. El sonido sale del Master.", "Cualquier licencia."],
                ["Session", "Una cámara por toma, tomas en orden. Mantenga pulsada una toma para dejarla fuera.", "Cualquier licencia."],
                ["Cuts", "Una pista por cámara. El sonido sale de la pista de arriba que sigue activa.", "Basic o superior."],
                ["Tijeras", "Corta la película en el cabezal, en segmentos.", "Cuts."],
                ["Chevron", "Pliega o abre la indicación bajo los botones de modo.", "Los tres modos."],
                ["Ajuste de pantalla", "Abre el encuadre de la vista previa.", "Los tres modos."],
                ["Sync", "Desplaza cada ángulo hasta 2 segundos. El desplazamiento es común a Mosaico, Session y Cuts.", "Los tres modos."],
                ["Filtro", "Un aspecto por vídeo.", "Los tres modos."],
                ["Formas", "Una máscara de forma en un vídeo. Con un solo vídeo sigue la máscara del marco.", "Basic o superior."],
                ["Opciones", "Opciones de exportación.", "Los tres modos."],
                ["Exportar", "Escribe la película.", "Los tres modos."],
                ["Forma, junto a la vista previa", "Recorre la máscara del marco: ninguna y luego las mismas formas que en la captura. Sin triángulo.", "Basic o superior."],
                ["Orientación, junto a la vista previa", "Auto, Vertical, Horizontal, Cuadrado.", "Los tres modos. Cuadrado solo alterna Exterior e Interior."],
                ["Marco, junto a la vista previa", "Exterior, Centrado, Interior, Personalizado.", "Oculto mientras la orientación es Auto."],
                ["Reducir, Ampliar, Ajustar", "Bajo la vista previa en Ajuste de pantalla. Los tres botones están ocultos en Session.", "Ajuste de pantalla."],
                ["Menú", "Alinear al marco más pequeño y aplicar el ajuste de pantalla a cada vídeo.", "Ajuste de pantalla."],
            ],
            "El sonido del Mosaico es el del Master. El sonido de Cuts es la pista más alta que sigue activa.",
        ),
    )


def it():
    h = ["Icona", "Cosa fa", "Quando"]
    return pack(
        page(
            "Icone di ripresa",
            "Questi comandi stanno sul mirino. Sono gli stessi su iPhone e Android. Una camera che si unisce non ha il pulsante di registrazione.",
            "10_capture_icons.png",
            "Comandi di ripresa sul mirino",
            "La stessa riga su iPhone e Android. Il pulsante rosso è la registrazione Classic del Master.",
            h,
            [
                ["EXPO", "Compensazione dell’esposizione.", "Classic e Instant."],
                ["FILTRO", "Un look sull’immagine registrata.", "Solo Classic. Nascosto in Instant."],
                ["NOTTE", "Esposizione notturna.", "Basic o superiore. Entrambi i modi."],
                ["Griglia", "Griglia e livello dell’orizzonte.", "Entrambi i modi."],
                ["Forme", "Scorre Nessuna, cerchio, ovale, quadrato, esagono, stella, cuore. Nessun triangolo.", "Basic o superiore. Nascosto in Free."],
                ["Stabilizzazione", "Stabilizza l’immagine registrata. Spenta finché non la attivi. Grigia se il telefono non può.", "Basic o superiore, e solo se il telefono lo permette."],
                ["Cambia camera", "Passa da posteriore ad anteriore.", "Disattivata in Instant e durante una ripresa Classic."],
                ["1x / 2x", "Stop dello zoom ottico. Un tocco apre una rotella fino al massimo del telefono.", "Entrambi i modi."],
                ["Pulsante rosso", "Registra, poi ferma.", "Solo il Master, modo Classic."],
                ["Segno Instant", "Sostituisce il pulsante rosso. Segna un momento; le camere stanno già registrando.", "Solo il Master, modo Instant."],
                ["Libreria", "Apre le riprese.", "Entrambi i modi."],
                ["Indietro", "Torna alla sala d’attesa.", "Entrambi i modi."],
                ["Video / Instant e il numero di camere", "Il modo e quanti telefoni sono nella sessione.", "In alto nel mirino."],
            ],
            "Una camera che si unisce vede gli strumenti, ma né il pulsante rosso né il segno Instant. Solo il Master registra o segna.",
        ),
        page(
            "Icone di montaggio",
            "Questi comandi stanno sulla schermata di montaggio. Sono gli stessi su iPhone e Android.",
            "07_mosaic.png",
            "Montaggio con Mosaico, Session e Cuts",
            "Pulsanti di modo, riga degli strumenti e le tre icone accanto all’anteprima. Uguale su iPhone e Android.",
            h,
            [
                ["Mosaico", "Tutte le camere insieme. L’audio viene dal Master.", "Ogni licenza."],
                ["Session", "Una camera per ripresa, riprese in ordine. Pressione lunga per escluderne una.", "Ogni licenza."],
                ["Cuts", "Una traccia per camera. L’audio viene dalla traccia in alto ancora attiva.", "Basic o superiore."],
                ["Forbici", "Taglia il film alla testina, in segmenti.", "Cuts."],
                ["Chevron", "Chiude o apre l’indicazione sotto i pulsanti di modo.", "Tutti e tre i modi."],
                ["Impostazione schermo", "Apre l’inquadratura dell’anteprima.", "Tutti e tre i modi."],
                ["Sync", "Sposta ogni angolo fino a 2 secondi. Lo scarto vale per Mosaico, Session e Cuts.", "Tutti e tre i modi."],
                ["Filtro", "Un look per video.", "Tutti e tre i modi."],
                ["Forme", "Una maschera di forma su un video. Con un solo video segue la maschera del riquadro.", "Basic o superiore."],
                ["Opzioni", "Opzioni di esportazione.", "Tutti e tre i modi."],
                ["Esporta", "Scrive il film.", "Tutti e tre i modi."],
                ["Forma, accanto all’anteprima", "Scorre la maschera del riquadro: nessuna, poi le stesse forme della ripresa. Nessun triangolo.", "Basic o superiore."],
                ["Orientamento, accanto all’anteprima", "Auto, Verticale, Orizzontale, Quadrato.", "Tutti e tre i modi. Quadrato alterna solo Esterno e Interno."],
                ["Riquadro, accanto all’anteprima", "Esterno, Centrato, Interno, Personalizzato.", "Nascosto finché l’orientamento è Auto."],
                ["Riduci, Ingrandisci, Adatta", "Sotto l’anteprima in Impostazione schermo. I tre pulsanti sono nascosti in Session.", "Impostazione schermo."],
                ["Menu", "Allinea al riquadro più piccolo e applica l’impostazione schermo a ogni video.", "Impostazione schermo."],
            ],
            "L’audio del Mosaico è quello del Master. L’audio di Cuts è la traccia più alta ancora attiva.",
        ),
    )


def pt(br=False):
    h = ["Ícone", "O que faz", "Quando"]
    you = "você" if br else "si"
    liga = "ativar" if br else "a ligar"
    return pack(
        page(
            "Ícones de captura",
            "Estes controlos estão no visor. São os mesmos no iPhone e no Android. Uma câmara que entra não tem o botão de gravação.",
            "10_capture_icons.png",
            "Controlos de captura no visor",
            "A mesma fila no iPhone e no Android. O botão vermelho é a gravação Classic do Master.",
            h,
            [
                ["EXPO", "Compensação de exposição.", "Classic e Instant."],
                ["FILTRO", "Um aspeto na imagem gravada." if not br else "Um visual na imagem gravada.", "Só Classic. Oculto em Instant."],
                ["NOITE", "Exposição noturna.", "Basic ou superior. Os dois modos."],
                ["Grelha", "Grelha e nível do horizonte.", "Os dois modos."],
                ["Formas", "Percorre Nenhuma, círculo, oval, quadrado, hexágono, estrela, coração. Não há triângulo.", "Basic ou superior. Oculto no Free."],
                ["Estabilização", f"Estabiliza a imagem gravada. Desligada até {liga}. Cinza se o telefone não puder.", "Basic ou superior, e só se o telefone permitir."],
                ["Virar câmara", "Passa da traseira para a frontal.", "Desativado em Instant e durante uma toma Classic."],
                ["1x / 2x", "Patamares de zoom ótico. Um toque abre uma roda até ao máximo do telefone.", "Os dois modos."],
                ["Botão vermelho", "Gravar e depois parar.", "Só o Master, modo Classic."],
                ["Marca Instant", "Substitui o botão vermelho. Marca um momento; as câmaras já estão a gravar.", "Só o Master, modo Instant."],
                ["Biblioteca", "Abre as tomas.", "Os dois modos."],
                ["Voltar", "Volta à sala de espera.", "Os dois modos."],
                ["Vídeo / Instant e o número de câmaras", "O modo e quantos telefones estão na sessão.", "No topo do visor."],
            ],
            "Uma câmara que entra vê as ferramentas, mas nem botão vermelho nem marca Instant. Só o Master grava ou marca.",
        ),
        page(
            "Ícones de montagem",
            "Estes controlos estão no ecrã de montagem. São os mesmos no iPhone e no Android.",
            "07_mosaic.png",
            "Montagem com Mosaico, Session e Cuts",
            "Botões de modo, fila de ferramentas e os três ícones ao lado da pré-visualização. Igual no iPhone e no Android.",
            h,
            [
                ["Mosaico", "Todas as câmaras juntas. O som vem do Master.", "Qualquer licença."],
                ["Session", "Uma câmara por toma, tomas em sequência. Toque longo para deixar uma de fora.", "Qualquer licença."],
                ["Cuts", "Uma faixa por câmara. O som vem da faixa de cima que ainda está ativa.", "Basic ou superior."],
                ["Tesoura", "Corta o filme na cabeça de leitura, em segmentos.", "Cuts."],
                ["Chevron", "Fecha ou abre a indicação sob os botões de modo.", "Os três modos."],
                ["Ajuste de ecrã", "Abre o enquadramento da pré-visualização.", "Os três modos."],
                ["Sync", "Desloca cada ângulo até 2 segundos. O desvio é comum a Mosaico, Session e Cuts.", "Os três modos."],
                ["Filtro", "Um aspeto por vídeo." if not br else "Um visual por vídeo.", "Os três modos."],
                ["Formas", "Uma máscara de forma num vídeo. Com um só vídeo segue a máscara do quadro.", "Basic ou superior."],
                ["Opções", "Opções de exportação.", "Os três modos."],
                ["Exportar", "Escreve o filme.", "Os três modos."],
                ["Forma, ao lado da pré-visualização", "Percorre a máscara do quadro: nenhuma e depois as mesmas formas da captura. Sem triângulo.", "Basic ou superior."],
                ["Orientação, ao lado da pré-visualização", "Auto, Vertical, Horizontal, Quadrado.", "Os três modos. Quadrado só alterna Exterior e Interior."],
                ["Quadro, ao lado da pré-visualização", "Exterior, Centrado, Interior, Personalizado.", "Oculto enquanto a orientação é Auto."],
                ["Reduzir, Ampliar, Ajustar", "Sob a pré-visualização em Ajuste de ecrã. Os três botões ficam ocultos em Session.", "Ajuste de ecrã."],
                ["Menu", "Alinhar ao quadro mais pequeno e aplicar o ajuste de ecrã a cada vídeo.", "Ajuste de ecrã."],
            ],
            "O som do Mosaico é o do Master. O som de Cuts é a faixa mais alta que ainda está ativa.",
        ),
    )


def nl():
    h = ["Pictogram", "Wat het doet", "Wanneer"]
    return pack(
        page(
            "Opnamepictogrammen",
            "Deze knoppen staan op de zoeker. Ze zijn hetzelfde op iPhone en Android. Een camera die meedoet heeft geen opnameknop.",
            "10_capture_icons.png",
            "Opnameknoppen op de zoeker",
            "Dezelfde rij op iPhone en Android. De rode knop is de Classic-opname van de Master.",
            h,
            [
                ["EXPO", "Belichtingscorrectie.", "Classic en Instant."],
                ["FILTER", "Een look op het opgenomen beeld.", "Alleen Classic. Verborgen in Instant."],
                ["NACHT", "Nachtbelichting.", "Basic of hoger. Beide modi."],
                ["Raster", "Raster en horizon.", "Beide modi."],
                ["Vormen", "Wisselt Geen, cirkel, ovaal, vierkant, zeshoek, ster, hart. Geen driehoek.", "Basic of hoger. Verborgen in Free."],
                ["Stabilisatie", "Stabiliseert het opgenomen beeld. Uit tot u hem aanzet. Grijs als de telefoon het niet kan.", "Basic of hoger, en alleen als de telefoon het kan."],
                ["Camera wisselen", "Van achter naar voor.", "Uitgeschakeld in Instant en tijdens een Classic-opname."],
                ["1x / 2x", "Optische zoomstappen. Tikken opent een wiel tot het maximum van de telefoon.", "Beide modi."],
                ["Rode knop", "Opnemen en daarna stoppen.", "Alleen de Master, Classic."],
                ["Instant-markering", "Vervangt de rode knop. Zet een markering; de camera’s nemen al op.", "Alleen de Master, Instant."],
                ["Bibliotheek", "Opent de opnames.", "Beide modi."],
                ["Terug", "Terug naar de wachtruimte.", "Beide modi."],
                ["Video / Instant en het aantal camera’s", "De modus en hoeveel telefoons in de sessie zitten.", "Boven in de zoeker."],
            ],
            "Een camera die meedoet ziet de tools, maar geen rode knop en geen Instant-markering. Alleen de Master neemt op of markeert.",
        ),
        page(
            "Montagepictogrammen",
            "Deze knoppen staan op het montagescherm. Ze zijn hetzelfde op iPhone en Android.",
            "07_mosaic.png",
            "Montage met Mozaïek, Session en Cuts",
            "Modusknoppen, toolrij en de drie pictogrammen naast het voorbeeld. Hetzelfde op iPhone en Android.",
            h,
            [
                ["Mozaïek", "Alle camera’s samen. Geluid van de Master.", "Elke licentie."],
                ["Session", "Eén camera per opname, opnames na elkaar. Lang indrukken om er een weg te laten.", "Elke licentie."],
                ["Cuts", "Eén spoor per camera. Geluid van het bovenste spoor dat nog aan staat.", "Basic of hoger."],
                ["Schaar", "Knip de film op de afspeelkop in stukken.", "Cuts."],
                ["Chevron", "Vouwt de korte aanwijzing onder de modusknoppen open of dicht.", "Alle drie de modi."],
                ["Weergave instellen", "Opent de kadrering van het voorbeeld.", "Alle drie de modi."],
                ["Sync", "Schuift elke hoek tot 2 seconden. De verschuiving geldt voor Mozaïek, Session en Cuts.", "Alle drie de modi."],
                ["Filter", "Eén look per video.", "Alle drie de modi."],
                ["Vormen", "Een vormmasker op één video. Met één video volgt het het kadermasker.", "Basic of hoger."],
                ["Opties", "Exportopties.", "Alle drie de modi."],
                ["Export", "Schrijft de film.", "Alle drie de modi."],
                ["Vorm naast het voorbeeld", "Loopt het kadermasker langs: geen, daarna dezelfde vormen als bij de opname. Geen driehoek.", "Basic of hoger."],
                ["Oriëntatie naast het voorbeeld", "Auto, Staand, Liggend, Vierkant.", "Alle drie de modi. Vierkant wisselt alleen Buiten en Binnen."],
                ["Kader naast het voorbeeld", "Buiten, Gecentreerd, Binnen, Eigen.", "Verborgen zolang de oriëntatie Auto is."],
                ["Kleiner, Groter, Passen", "Onder het voorbeeld in Weergave instellen. De drie knoppen zijn verborgen in Session.", "Weergave instellen."],
                ["Menu", "Uitlijnen op het kleinste kader en de weergave op elke video toepassen.", "Weergave instellen."],
            ],
            "Mozaïekgeluid is de Master. Cuts-geluid is het hoogste spoor dat nog actief is.",
        ),
    )


def pl():
    h = ["Ikona", "Co robi", "Kiedy"]
    return pack(
        page(
            "Ikony ujęcia",
            "Te przyciski są na wizjerze. Są takie same na iPhonie i na Androidzie. Dołączająca kamera nie ma przycisku nagrywania.",
            "10_capture_icons.png",
            "Sterowanie ujęciem na wizjerze",
            "Ten sam rząd na iPhonie i Androidzie. Czerwony przycisk to nagranie Classic Mastera.",
            h,
            [
                ["EXPO", "Korekta ekspozycji.", "Classic i Instant."],
                ["FILTR", "Wygląd na nagrywanym obrazie.", "Tylko Classic. Ukryty w Instant."],
                ["NOC", "Ekspozycja nocna.", "Basic lub wyżej. Oba tryby."],
                ["Siatka", "Siatka i poziom horyzontu.", "Oba tryby."],
                ["Kształty", "Przełącza Brak, koło, owal, kwadrat, sześciokąt, gwiazdę, serce. Bez trójkąta.", "Basic lub wyżej. Ukryte w Free."],
                ["Stabilizacja", "Stabilizuje nagrany obraz. Wyłączona, dopóki jej nie włączysz. Szara, gdy telefon nie potrafi.", "Basic lub wyżej, i tylko gdy telefon to potrafi."],
                ["Odwróć kamerę", "Z tylnej na przednią.", "Wyłączone w Instant i w trakcie nagrania Classic."],
                ["1x / 2x", "Stopnie zoomu optycznego. Dotknięcie otwiera pokrętło do maksimum telefonu.", "Oba tryby."],
                ["Czerwony przycisk", "Nagraj, potem zatrzymaj.", "Tylko Master, tryb Classic."],
                ["Znacznik Instant", "Zastępuje czerwony przycisk. Stawia znacznik; kamery już nagrywają.", "Tylko Master, tryb Instant."],
                ["Biblioteka", "Otwiera ujęcia.", "Oba tryby."],
                ["Wstecz", "Wraca do poczekalni.", "Oba tryby."],
                ["Wideo / Instant i liczba kamer", "Tryb i ile telefonów jest w sesji.", "U góry wizjera."],
            ],
            "Dołączająca kamera widzi narzędzia, ale bez czerwonego przycisku i bez znacznika Instant. Tylko Master nagrywa albo znaczy.",
        ),
        page(
            "Ikony montażu",
            "Te przyciski są na ekranie montażu. Są takie same na iPhonie i na Androidzie.",
            "07_mosaic.png",
            "Montaż z Mozaiką, Session i Cuts",
            "Przyciski trybu, rząd narzędzi i trzy ikony obok podglądu. Tak samo na iPhonie i Androidzie.",
            h,
            [
                ["Mozaika", "Wszystkie kamery razem. Dźwięk z Mastera.", "Każda licencja."],
                ["Session", "Jedna kamera na ujęcie, ujęcia po kolei. Długie naciśnięcie wyłącza ujęcie.", "Każda licencja."],
                ["Cuts", "Jedna ścieżka na kamerę. Dźwięk z najwyższej ścieżki, która nadal jest włączona.", "Basic lub wyżej."],
                ["Nożyczki", "Tnie film w głowicy na odcinki.", "Cuts."],
                ["Szewron", "Zwija albo rozwija krótką podpowiedź pod przyciskami trybu.", "Wszystkie trzy tryby."],
                ["Ustawienie obrazu", "Otwiera kadrowanie podglądu.", "Wszystkie trzy tryby."],
                ["Sync", "Przesuwa każdy kąt do 2 sekund. Przesunięcie jest wspólne dla Mozaiki, Session i Cuts.", "Wszystkie trzy tryby."],
                ["Filtr", "Jeden wygląd na wideo.", "Wszystkie trzy tryby."],
                ["Kształty", "Maska kształtu na jednym wideo. Przy jednym wideo podąża za maską kadru.", "Basic lub wyżej."],
                ["Opcje", "Opcje eksportu.", "Wszystkie trzy tryby."],
                ["Eksport", "Zapisuje film.", "Wszystkie trzy tryby."],
                ["Kształt obok podglądu", "Przełącza maskę kadru: brak, potem te same kształty co przy ujęciu. Bez trójkąta.", "Basic lub wyżej."],
                ["Orientacja obok podglądu", "Auto, Pion, Poziom, Kwadrat.", "Wszystkie trzy tryby. Kwadrat przełącza tylko Zewnątrz i Wewnątrz."],
                ["Kadr obok podglądu", "Zewnątrz, Wyśrodkowany, Wewnątrz, Własny.", "Ukryty, gdy orientacja to Auto."],
                ["Zmniejsz, Powiększ, Dopasuj", "Pod podglądem w Ustawieniu obrazu. Trzy przyciski są ukryte w Session.", "Ustawienie obrazu."],
                ["Menu", "Wyrównaj do najmniejszego kadru i zastosuj ustawienie obrazu do każdego wideo.", "Ustawienie obrazu."],
            ],
            "Dźwięk Mozaiki to Master. Dźwięk Cuts to najwyższa ścieżka, która nadal jest aktywna.",
        ),
    )


def el():
    h = ["Εικονίδιο", "Τι κάνει", "Πότε"]
    return pack(
        page(
            "Εικονίδια λήψης",
            "Αυτά τα χειριστήρια είναι στο σκόπευτρο. Είναι τα ίδια σε iPhone και Android. Μια κάμερα που μπαίνει δεν έχει κουμπί εγγραφής.",
            "10_capture_icons.png",
            "Χειριστήρια λήψης στο σκόπευτρο",
            "Η ίδια σειρά σε iPhone και Android. Το κόκκινο κουμπί είναι η εγγραφή Classic του Master.",
            h,
            [
                ["EXPO", "Διόρθωση έκθεσης.", "Classic και Instant."],
                ["ΦΙΛΤΡΟ", "Μια όψη στην εγγεγραμμένη εικόνα.", "Μόνο Classic. Κρυφό στο Instant."],
                ["ΝΥΧΤΑ", "Νυχτερινή έκθεση.", "Basic ή πάνω. Και οι δύο λειτουργίες."],
                ["Πλέγμα", "Πλέγμα και ορίζοντας.", "Και οι δύο λειτουργίες."],
                ["Σχήματα", "Κυκλώνει Κανένα, κύκλο, οβάλ, τετράγωνο, εξάγωνο, αστέρι, καρδιά. Χωρίς τρίγωνο.", "Basic ή πάνω. Κρυφό στο Free."],
                ["Σταθεροποίηση", "Σταθεροποιεί την εγγεγραμμένη εικόνα. Σβηστή ώσπου να την ανάψετε. Γκρίζα αν το τηλέφωνο δεν μπορεί.", "Basic ή πάνω, και μόνο αν το τηλέφωνο μπορεί."],
                ["Αλλαγή κάμερας", "Από πίσω σε μπροστά.", "Ανενεργό στο Instant και κατά την εγγραφή Classic."],
                ["1x / 2x", "Στάσεις οπτικού ζουμ. Ένα άγγιγμα ανοίγει τροχό μέχρι το μέγιστο του τηλεφώνου.", "Και οι δύο λειτουργίες."],
                ["Κόκκινο κουμπί", "Εγγραφή και μετά στοπ.", "Μόνο ο Master, λειτουργία Classic."],
                ["Σήμα Instant", "Αντικαθιστά το κόκκινο κουμπί. Βάζει σήμα· οι κάμερες γράφουν ήδη.", "Μόνο ο Master, λειτουργία Instant."],
                ["Βιβλιοθήκη", "Ανοίγει τις λήψεις.", "Και οι δύο λειτουργίες."],
                ["Πίσω", "Επιστροφή στην αίθουσα αναμονής.", "Και οι δύο λειτουργίες."],
                ["Video / Instant και ο αριθμός καμερών", "Η λειτουργία και πόσα τηλέφωνα είναι στη συνεδρία.", "Πάνω στο σκόπευτρο."],
            ],
            "Μια κάμερα που μπαίνει βλέπει τα εργαλεία, αλλά ούτε κόκκινο κουμπί ούτε σήμα Instant. Μόνο ο Master γράφει ή σημαδεύει.",
        ),
        page(
            "Εικονίδια μοντάζ",
            "Αυτά τα χειριστήρια είναι στην οθόνη μοντάζ. Είναι τα ίδια σε iPhone και Android.",
            "07_mosaic.png",
            "Μοντάζ με Μωσαϊκό, Session και Cuts",
            "Κουμπιά λειτουργίας, σειρά εργαλείων και τα τρία εικονίδια δίπλα στην προεπισκόπηση. Ίδια σε iPhone και Android.",
            h,
            [
                ["Μωσαϊκό", "Όλες οι κάμερες μαζί. Ο ήχος από τον Master.", "Κάθε άδεια."],
                ["Session", "Μία κάμερα ανά λήψη, λήψεις στη σειρά. Παρατεταμένο πάτημα για να μείνει μία έξω.", "Κάθε άδεια."],
                ["Cuts", "Ένα κανάλι ανά κάμερα. Ο ήχος από το πάνω κανάλι που είναι ακόμα ανοιχτό.", "Basic ή πάνω."],
                ["Ψαλίδι", "Κόβει την ταινία στην κεφαλή, σε τμήματα.", "Cuts."],
                ["Chevron", "Κλείνει ή ανοίγει τη σύντομη ένδειξη κάτω από τα κουμπιά λειτουργίας.", "Και οι τρεις λειτουργίες."],
                ["Ρύθμιση προβολής", "Ανοίγει το κάδρο της προεπισκόπησης.", "Και οι τρεις λειτουργίες."],
                ["Sync", "Μετατοπίζει κάθε γωνία έως 2 δευτερόλεπτα. Η μετατόπιση είναι κοινή σε Μωσαϊκό, Session και Cuts.", "Και οι τρεις λειτουργίες."],
                ["Φίλτρο", "Μία όψη ανά βίντεο.", "Και οι τρεις λειτουργίες."],
                ["Σχήματα", "Μάσκα σχήματος σε ένα βίντεο. Με ένα βίντεο ακολουθεί τη μάσκα του κάδρου.", "Basic ή πάνω."],
                ["Επιλογές", "Επιλογές εξαγωγής.", "Και οι τρεις λειτουργίες."],
                ["Εξαγωγή", "Γράφει την ταινία.", "Και οι τρεις λειτουργίες."],
                ["Σχήμα δίπλα στην προεπισκόπηση", "Κυκλώνει τη μάσκα του κάδρου: καμία και μετά τα ίδια σχήματα με τη λήψη. Χωρίς τρίγωνο.", "Basic ή πάνω."],
                ["Προσανατολισμός δίπλα στην προεπισκόπηση", "Auto, Κατακόρυφο, Οριζόντιο, Τετράγωνο.", "Και οι τρεις λειτουργίες. Το Τετράγωνο αλλάζει μόνο Εξωτερικό και Εσωτερικό."],
                ["Κάδρο δίπλα στην προεπισκόπηση", "Εξωτερικό, Κεντραρισμένο, Εσωτερικό, Προσαρμοσμένο.", "Κρυφό όσο ο προσανατολισμός είναι Auto."],
                ["Σμίκρυνση, Μεγέθυνση, Προσαρμογή", "Κάτω από την προεπισκόπηση στη Ρύθμιση προβολής. Τα τρία κουμπιά κρύβονται στο Session.", "Ρύθμιση προβολής."],
                ["Μενού", "Στοίχιση στο μικρότερο κάδρο και εφαρμογή της ρύθμισης σε κάθε βίντεο.", "Ρύθμιση προβολής."],
            ],
            "Ο ήχος του Μωσαϊκού είναι ο Master. Ο ήχος των Cuts είναι το ψηλότερο κανάλι που είναι ακόμα ενεργό.",
        ),
    )


def tr():
    h = ["Simge", "Ne yapar", "Ne zaman"]
    return pack(
        page(
            "Çekim simgeleri",
            "Bu düğmeler vizördedir. iPhone ve Android’de aynıdır. Katılan bir kameranın kayıt düğmesi yoktur.",
            "10_capture_icons.png",
            "Vizördeki çekim düğmeleri",
            "iPhone ve Android’de aynı sıra. Kırmızı düğme Master’ın Classic kaydıdır.",
            h,
            [
                ["EXPO", "Poz telafisi.", "Classic ve Instant."],
                ["FİLTRE", "Kaydedilen görüntüye bir görünüm.", "Yalnız Classic. Instant’ta gizli."],
                ["GECE", "Gece pozlaması.", "Basic veya üstü. İki mod."],
                ["Izgara", "Izgara ve ufuk.", "İki mod."],
                ["Şekiller", "Yok, daire, oval, kare, altıgen, yıldız, kalp arasında döner. Üçgen yok.", "Basic veya üstü. Free’de gizli."],
                ["Sabitleme", "Kaydedilen görüntüyü sabitler. Siz açana kadar kapalı. Telefon yapamazsa gri.", "Basic veya üstü, ve yalnız telefon destekliyorsa."],
                ["Kamerayı çevir", "Arka ve ön kamera arasında geçer.", "Instant’ta ve bir Classic kayıt sürerken kapalı."],
                ["1x / 2x", "Optik zoom durakları. Dokununca telefonun azami değerine kadar bir tekerlek açılır.", "İki mod."],
                ["Kırmızı düğme", "Kaydet, sonra durdur.", "Yalnız Master, Classic."],
                ["Instant işareti", "Kırmızı düğmenin yerine geçer. Bir anı işaretler; kameralar zaten kaydediyor.", "Yalnız Master, Instant."],
                ["Kitaplık", "Çekimleri açar.", "İki mod."],
                ["Geri", "Bekleme odasına döner.", "İki mod."],
                ["Video / Instant ve kamera sayısı", "Mod ve oturumdaki telefon sayısı.", "Vizörün üstü."],
            ],
            "Katılan kamera araçları görür, ama kırmızı düğme ve Instant işareti yoktur. Yalnız Master kaydeder veya işaretler.",
        ),
        page(
            "Kurgu simgeleri",
            "Bu düğmeler kurgu ekranındadır. iPhone ve Android’de aynıdır.",
            "07_mosaic.png",
            "Mozaik, Session ve Cuts ile kurgu",
            "Mod düğmeleri, araç sırası ve önizlemenin yanındaki üç simge. iPhone ve Android’de aynı.",
            h,
            [
                ["Mozaik", "Tüm kameralar birlikte. Ses Master’dan gelir.", "Her lisans."],
                ["Session", "Çekim başına bir kamera, çekimler sırayla. Birini dışarıda bırakmak için uzun basın.", "Her lisans."],
                ["Cuts", "Kamera başına bir iz. Ses, hâlâ açık olan en üst izden gelir.", "Basic veya üstü."],
                ["Makas", "Filmi oynatma kafasında parçalara böler.", "Cuts."],
                ["Şerit", "Mod düğmelerinin altındaki kısa ipucunu katlar veya açar.", "Üç mod."],
                ["Görüntü ayarı", "Önizlemenin kadrajını açar.", "Üç mod."],
                ["Sync", "Her açıyı 2 saniyeye kadar kaydırır. Kayma Mozaik, Session ve Cuts için ortaktır.", "Üç mod."],
                ["Filtre", "Video başına bir görünüm.", "Üç mod."],
                ["Şekiller", "Bir videoda şekil maskesi. Tek videoda çerçeve maskesini izler.", "Basic veya üstü."],
                ["Seçenekler", "Dışa aktarma seçenekleri.", "Üç mod."],
                ["Dışa aktar", "Filmi yazar.", "Üç mod."],
                ["Önizleme yanındaki şekil", "Çerçeve maskesini dolaşır: yok, sonra çekimdeki aynı şekiller. Üçgen yok.", "Basic veya üstü."],
                ["Önizleme yanındaki yön", "Otomatik, Dikey, Yatay, Kare.", "Üç mod. Kare yalnız Dış ve İç arasında değişir."],
                ["Önizleme yanındaki çerçeve", "Dış, Ortalı, İç, Özel.", "Yön Otomatikken gizli."],
                ["Küçült, Büyüt, Sığdır", "Görüntü ayarında önizlemenin altında. Üç düğme Session’da gizlidir.", "Görüntü ayarı."],
                ["Menü", "En küçük çerçeveye hizala ve görüntü ayarını her videoya uygula.", "Görüntü ayarı."],
            ],
            "Mozaik sesi Master’dır. Cuts sesi hâlâ etkin olan en yüksek izdir.",
        ),
    )


def ja():
    h = ["アイコン", "はたらき", "いつ"]
    return pack(
        page(
            "撮影のアイコン",
            "これらの操作はファインダーにあります。iPhone と Android で同じです。参加するカメラに録画ボタンはありません。",
            "10_capture_icons.png",
            "ファインダーの撮影操作",
            "iPhone と Android で同じ並びです。赤いボタンは Master の Classic 録画です。",
            h,
            [
                ["EXPO", "露出補正。", "Classic と Instant。"],
                ["フィルター", "録画映像のルック。", "Classic のみ。Instant では隠れます。"],
                ["ナイト", "夜の露出。", "Basic 以上。両方のモード。"],
                ["グリッド", "グリッドと水平器。", "両方のモード。"],
                ["かたち", "なし、円、楕円、四角、六角形、星、ハートを順に切り替えます。三角はありません。", "Basic 以上。Free では隠れます。"],
                ["手ぶれ補正", "録画映像を安定させます。入れるまでオフです。端末が非対応なら灰色です。", "Basic 以上で、端末が対応しているときだけ。"],
                ["カメラ切替", "背面と前面を切り替えます。", "Instant 中と Classic の録画中は使えません。"],
                ["1x / 2x", "光学ズームの段。タップすると端末の最大までのホイールが出ます。", "両方のモード。"],
                ["赤いボタン", "録画して、止める。", "Master のみ、Classic。"],
                ["Instant の印", "赤いボタンの代わりです。瞬間を印します。カメラはすでに回っています。", "Master のみ、Instant。"],
                ["ライブラリ", "テイクを開きます。", "両方のモード。"],
                ["戻る", "待合室に戻ります。", "両方のモード。"],
                ["Video / Instant とカメラ数", "モードと、セッション内の端末数。", "ファインダー上部。"],
            ],
            "参加するカメラは道具を見ますが、赤いボタンも Instant の印もありません。録画または印を付けるのは Master だけです。",
        ),
        page(
            "編集のアイコン",
            "これらの操作は編集画面にあります。iPhone と Android で同じです。",
            "07_mosaic.png",
            "モザイク、Session、Cuts の編集画面",
            "モードボタン、道具の列、プレビュー横の三つのアイコン。iPhone と Android で同じです。",
            h,
            [
                ["モザイク", "すべてのカメラを同時に。音は Master から。", "どのライセンスでも。"],
                ["Session", "テイクごとに一台。テイクは順に再生。長押しで一つ外します。", "どのライセンスでも。"],
                ["Cuts", "カメラごとに一本のトラック。音はまだオンのいちばん上のトラックから。", "Basic 以上。"],
                ["はさみ", "再生位置でフィルムを区間に切ります。", "Cuts。"],
                ["山形", "モードボタンの下の短い説明を畳む、または開く。", "三つのモード。"],
                ["表示設定", "プレビューのフレーミングを開きます。", "三つのモード。"],
                ["Sync", "各アングルを最大 2 秒ずらします。ずれはモザイク、Session、Cuts で共通です。", "三つのモード。"],
                ["フィルター", "動画ごとに一つのルック。", "三つのモード。"],
                ["かたち", "一本の動画に形のマスク。動画が一本のときはフレームのマスクに従います。", "Basic 以上。"],
                ["オプション", "書き出しの設定。", "三つのモード。"],
                ["書き出し", "フィルムを書き出します。", "三つのモード。"],
                ["プレビュー横のかたち", "フレームのマスクを順に切り替えます。なしのあと、撮影と同じ形。三角はありません。", "Basic 以上。"],
                ["プレビュー横の向き", "自動、縦、横、正方形。", "三つのモード。正方形は外側と内側だけを切り替えます。"],
                ["プレビュー横のフレーム", "外側、中央、内側、カスタム。", "向きが自動のあいだは隠れます。"],
                ["縮小、拡大、合わせる", "表示設定でプレビューの下。三つのボタンは Session では隠れます。", "表示設定。"],
                ["メニュー", "いちばん小さいフレームに揃え、表示設定をすべての動画に適用します。", "表示設定。"],
            ],
            "モザイクの音は Master です。Cuts の音は、まだ有効ないちばん上のトラックです。",
        ),
    )


def ko():
    h = ["아이콘", "하는 일", "언제"]
    return pack(
        page(
            "촬영 아이콘",
            "이 조작은 뷰파인더에 있습니다. iPhone과 Android에서 같습니다. 합류하는 카메라에는 녹화 버튼이 없습니다.",
            "10_capture_icons.png",
            "뷰파인더의 촬영 조작",
            "iPhone과 Android에서 같은 줄입니다. 빨간 버튼은 Master의 Classic 녹화입니다.",
            h,
            [
                ["EXPO", "노출 보정.", "Classic과 Instant."],
                ["필터", "녹화 영상의 룩.", "Classic만. Instant에서는 숨습니다."],
                ["야간", "야간 노출.", "Basic 이상. 두 모드."],
                ["격자", "격자와 수평.", "두 모드."],
                ["모양", "없음, 원, 타원, 정사각, 육각, 별, 하트를 돌립니다. 삼각형은 없습니다.", "Basic 이상. Free에서는 숨습니다."],
                ["흔들림 보정", "녹화 영상을 안정시킵니다. 켜기 전에는 꺼져 있습니다. 기기가 못 하면 회색입니다.", "Basic 이상이고, 기기가 지원할 때만."],
                ["카메라 전환", "뒤와 앞을 바꿉니다.", "Instant와 Classic 녹화 중에는 꺼집니다."],
                ["1x / 2x", "광학 줌 단계. 누르면 기기 최대까지 휠이 열립니다.", "두 모드."],
                ["빨간 버튼", "녹화하고 멈춥니다.", "Master만, Classic."],
                ["Instant 표시", "빨간 버튼을 대신합니다. 한 순간을 표시합니다. 카메라는 이미 돌고 있습니다.", "Master만, Instant."],
                ["라이브러리", "테이크를 엽니다.", "두 모드."],
                ["뒤로", "대기실로 돌아갑니다.", "두 모드."],
                ["Video / Instant와 카메라 수", "모드와 세션 안의 기기 수.", "뷰파인더 위."],
            ],
            "합류하는 카메라는 도구는 보지만 빨간 버튼과 Instant 표시는 없습니다. 녹화하거나 표시하는 것은 Master뿐입니다.",
        ),
        page(
            "편집 아이콘",
            "이 조작은 편집 화면에 있습니다. iPhone과 Android에서 같습니다.",
            "07_mosaic.png",
            "모자이크, Session, Cuts 편집 화면",
            "모드 버튼, 도구 줄, 미리보기 옆의 세 아이콘. iPhone과 Android에서 같습니다.",
            h,
            [
                ["모자이크", "모든 카메라를 함께. 소리는 Master에서.", "모든 라이선스."],
                ["Session", "테이크마다 카메라 하나, 테이크는 순서대로. 길게 눌러 하나를 뺍니다.", "모든 라이선스."],
                ["Cuts", "카메라마다 트랙 하나. 소리는 아직 켜진 맨 위 트랙에서.", "Basic 이상."],
                ["가위", "재생 머리에서 필름을 구간으로 자릅니다.", "Cuts."],
                ["펼침", "모드 버튼 아래의 짧은 안내를 접거나 엽니다.", "세 모드."],
                ["화면 설정", "미리보기의 프레이밍을 엽니다.", "세 모드."],
                ["Sync", "각 앵글을 최대 2초 밉니다. 오프셋은 모자이크, Session, Cuts가 함께 씁니다.", "세 모드."],
                ["필터", "영상마다 하나의 룩.", "세 모드."],
                ["모양", "한 영상에 모양 마스크. 영상이 하나면 프레임 마스크를 따릅니다.", "Basic 이상."],
                ["옵션", "내보내기 옵션.", "세 모드."],
                ["내보내기", "필름을 씁니다.", "세 모드."],
                ["미리보기 옆 모양", "프레임 마스크를 돌립니다. 없음 다음, 촬영과 같은 모양. 삼각형은 없습니다.", "Basic 이상."],
                ["미리보기 옆 방향", "자동, 세로, 가로, 정사각.", "세 모드. 정사각은 바깥과 안만 바꿉니다."],
                ["미리보기 옆 프레임", "바깥, 가운데, 안, 사용자.", "방향이 자동인 동안 숨습니다."],
                ["축소, 확대, 맞추기", "화면 설정에서 미리보기 아래. 세 버튼은 Session에서 숨습니다.", "화면 설정."],
                ["메뉴", "가장 작은 프레임에 맞추고 화면 설정을 모든 영상에 적용합니다.", "화면 설정."],
            ],
            "모자이크 소리는 Master입니다. Cuts 소리는 아직 켜진 가장 위 트랙입니다.",
        ),
    )


def zh(tw=False):
    h = ["圖示", "作用", "何時"] if tw else ["图标", "作用", "何时"]
    if tw:
        return pack(
            page(
                "拍攝圖示",
                "這些操作在取景器上。iPhone 與 Android 相同。加入的相機沒有錄製按鈕。",
                "10_capture_icons.png",
                "取景器上的拍攝操作",
                "iPhone 與 Android 同一列。紅色按鈕是 Master 的 Classic 錄製。",
                h,
                [
                    ["EXPO", "曝光補償。", "Classic 與 Instant。"],
                    ["濾鏡", "錄製畫面的樣子。", "僅 Classic。Instant 中隱藏。"],
                    ["夜景", "夜間曝光。", "Basic 或以上。兩種模式。"],
                    ["格線", "格線與水平。", "兩種模式。"],
                    ["形狀", "依序切換無、圓、橢圓、方、六角、星、心。沒有三角形。", "Basic 或以上。Free 中隱藏。"],
                    ["防手震", "穩定錄製的畫面。打開之前是關的。手機不支援時呈灰色。", "Basic 或以上，且手機支援時。"],
                    ["翻轉相機", "在後鏡頭與前鏡頭之間切換。", "Instant 中，以及 Classic 錄製進行時停用。"],
                    ["1x / 2x", "光學變焦檔。點一下會開出轉輪，直到這支手機的最大倍率。", "兩種模式。"],
                    ["紅色按鈕", "錄製，然後停止。", "僅 Master，Classic。"],
                    ["Instant 標記", "取代紅色按鈕。標下一個時刻；相機已經在錄。", "僅 Master，Instant。"],
                    ["資料庫", "打開拍攝片段。", "兩種模式。"],
                    ["返回", "回到等候室。", "兩種模式。"],
                    ["Video / Instant 與相機數", "模式，以及場次裡有幾支手機。", "取景器上方。"],
                ],
                "加入的相機看得到工具，但沒有紅色按鈕，也沒有 Instant 標記。只有 Master 錄製或標記。",
            ),
            page(
                "剪接圖示",
                "這些操作在剪接畫面。iPhone 與 Android 相同。",
                "07_mosaic.png",
                "馬賽克、Session 與 Cuts 的剪接畫面",
                "模式按鈕、工具列，以及預覽旁的三個圖示。iPhone 與 Android 相同。",
                h,
                [
                    ["馬賽克", "所有相機一起。聲音來自 Master。", "任何授權。"],
                    ["Session", "每個片段一台相機，片段依序播放。長按可排除一個。", "任何授權。"],
                    ["Cuts", "每台相機一條軌。聲音來自仍開著的最上面那條軌。", "Basic 或以上。"],
                    ["剪刀", "在播放頭把影片切成段。", "Cuts。"],
                    ["摺疊", "收起或展開模式按鈕下的短提示。", "三種模式。"],
                    ["顯示設定", "打開預覽的構圖。", "三種模式。"],
                    ["Sync", "每個角度最多挪 2 秒。偏移在馬賽克、Session、Cuts 之間共用。", "三種模式。"],
                    ["濾鏡", "每段影片一個樣子。", "三種模式。"],
                    ["形狀", "在一段影片上套形狀遮罩。只有一段時，它跟著畫框遮罩。", "Basic 或以上。"],
                    ["選項", "輸出選項。", "三種模式。"],
                    ["輸出", "寫出影片。", "三種模式。"],
                    ["預覽旁的形狀", "輪流切換畫框遮罩：無，然後與拍攝相同的形狀。沒有三角形。", "Basic 或以上。"],
                    ["預覽旁的方向", "自動、直向、橫向、正方形。", "三種模式。正方形只在外框與內框之間切換。"],
                    ["預覽旁的畫框", "外框、置中、內框、自訂。", "方向為自動時隱藏。"],
                    ["縮小、放大、符合", "在顯示設定裡、預覽下方。三個按鈕在 Session 中隱藏。", "顯示設定。"],
                    ["選單", "對齊最小的畫框，並把顯示設定套到每一段影片。", "顯示設定。"],
                ],
                "馬賽克的聲音是 Master。Cuts 的聲音是仍啟用的最上面那條軌。",
            ),
        )
    return pack(
        page(
            "拍摄图标",
            "这些操作在取景器上。iPhone 和 Android 相同。加入的相机没有录制按钮。",
            "10_capture_icons.png",
            "取景器上的拍摄操作",
            "iPhone 和 Android 同一排。红色按钮是 Master 的 Classic 录制。",
            h,
            [
                ["EXPO", "曝光补偿。", "Classic 和 Instant。"],
                ["滤镜", "录制画面的样子。", "仅 Classic。Instant 中隐藏。"],
                ["夜景", "夜间曝光。", "Basic 或以上。两种模式。"],
                ["网格", "网格和水平仪。", "两种模式。"],
                ["形状", "依次切换无、圆、椭圆、方、六边形、星、心。没有三角形。", "Basic 或以上。Free 中隐藏。"],
                ["防抖", "稳定录制的画面。打开之前是关的。手机不支持时是灰色。", "Basic 或以上，且手机支持时。"],
                ["翻转相机", "在后摄和前摄之间切换。", "Instant 中，以及 Classic 录制进行时不可用。"],
                ["1x / 2x", "光学变焦档。点一下会打开滚轮，直到这台手机的最大倍数。", "两种模式。"],
                ["红色按钮", "录制，然后停止。", "仅 Master，Classic。"],
                ["Instant 标记", "代替红色按钮。标下一个时刻；相机已经在录。", "仅 Master，Instant。"],
                ["资料库", "打开拍摄片段。", "两种模式。"],
                ["返回", "回到等候室。", "两种模式。"],
                ["Video / Instant 和相机数", "模式，以及场次里有几台手机。", "取景器上方。"],
            ],
            "加入的相机看得到工具，但没有红色按钮，也没有 Instant 标记。只有 Master 录制或标记。",
        ),
        page(
            "剪辑图标",
            "这些操作在剪辑画面。iPhone 和 Android 相同。",
            "07_mosaic.png",
            "马赛克、Session 和 Cuts 的剪辑画面",
            "模式按钮、工具行，以及预览旁的三个图标。iPhone 和 Android 相同。",
            h,
            [
                ["马赛克", "所有相机一起。声音来自 Master。", "任何许可。"],
                ["Session", "每个片段一台相机，片段按顺序播放。长按可排除一个。", "任何许可。"],
                ["Cuts", "每台相机一条轨道。声音来自仍开着的最上面那条轨道。", "Basic 或以上。"],
                ["剪刀", "在播放头把影片切成段。", "Cuts。"],
                ["折叠", "收起或展开模式按钮下的短提示。", "三种模式。"],
                ["显示设置", "打开预览的构图。", "三种模式。"],
                ["Sync", "每个角度最多挪 2 秒。偏移在马赛克、Session、Cuts 之间共用。", "三种模式。"],
                ["滤镜", "每段视频一个样子。", "三种模式。"],
                ["形状", "在一段视频上套形状遮罩。只有一段时，它跟着画框遮罩。", "Basic 或以上。"],
                ["选项", "导出选项。", "三种模式。"],
                ["导出", "写出影片。", "三种模式。"],
                ["预览旁的形状", "轮流切换画框遮罩：无，然后与拍摄相同的形状。没有三角形。", "Basic 或以上。"],
                ["预览旁的方向", "自动、竖向、横向、正方形。", "三种模式。正方形只在外框和内框之间切换。"],
                ["预览旁的画框", "外框、居中、内框、自定义。", "方向为自动时隐藏。"],
                ["缩小、放大、适应", "在显示设置里、预览下方。三个按钮在 Session 中隐藏。", "显示设置。"],
                ["菜单", "对齐最小的画框，并把显示设置套到每一段视频。", "显示设置。"],
            ],
            "马赛克的声音是 Master。Cuts 的声音是仍启用的最上面那条轨道。",
        ),
    )


def th():
    h = ["ไอคอน", "ทำอะไร", "เมื่อไร"]
    return pack(
        page(
            "ไอคอนถ่าย",
            "ปุ่มเหล่านี้อยู่บนช่องมองภาพ เหมือนกันบน iPhone และ Android กล้องที่เข้าร่วมไม่มีปุ่มบันทึก",
            "10_capture_icons.png",
            "ปุ่มถ่ายบนช่องมองภาพ",
            "แถวเดียวกันบน iPhone และ Android ปุ่มแดงคือการบันทึก Classic ของ Master",
            h,
            [
                ["EXPO", "ชดเชยแสง", "Classic และ Instant"],
                ["ฟิลเตอร์", "ลุคบนภาพที่บันทึก", "เฉพาะ Classic ซ่อนใน Instant"],
                ["กลางคืน", "แสงกลางคืน", "Basic ขึ้นไป ทั้งสองโหมด"],
                ["ตาราง", "ตารางและระดับขอบฟ้า", "ทั้งสองโหมด"],
                ["รูปทรง", "วน ไม่มี วงกลม วงรี สี่เหลี่ยม หกเหลี่ยม ดาว หัวใจ ไม่มีสามเหลี่ยม", "Basic ขึ้นไป ซ่อนใน Free"],
                ["กันสั่น", "ทำภาพที่บันทึกให้นิ่ง ปิดจนกว่าจะเปิด ถ้าเครื่องทำไม่ได้จะเป็นสีเทา", "Basic ขึ้นไป และเมื่อเครื่องรองรับ"],
                ["สลับกล้อง", "สลับหลังกับหน้า", "ใช้ไม่ได้ใน Instant และระหว่างบันทึก Classic"],
                ["1x / 2x", "ขั้นซูมออปติคัล แตะแล้ววงล้อไปถึงค่าสูงสุดของเครื่อง", "ทั้งสองโหมด"],
                ["ปุ่มแดง", "บันทึก แล้วหยุด", "เฉพาะ Master โหมด Classic"],
                ["เครื่องหมาย Instant", "แทนปุ่มแดง ทำเครื่องหมายช่วงเวลา กล้องกำลังบันทึกอยู่แล้ว", "เฉพาะ Master โหมด Instant"],
                ["คลัง", "เปิดเทค", "ทั้งสองโหมด"],
                ["กลับ", "กลับไปห้องรอ", "ทั้งสองโหมด"],
                ["Video / Instant และจำนวนกล้อง", "โหมด และมีกี่เครื่องในเซสชัน", "ด้านบนของช่องมองภาพ"],
            ],
            "กล้องที่เข้าร่วมเห็นเครื่องมือ แต่ไม่มีปุ่มแดงและไม่มีเครื่องหมาย Instant มีเพียง Master ที่บันทึกหรือทำเครื่องหมาย",
        ),
        page(
            "ไอคอนตัดต่อ",
            "ปุ่มเหล่านี้อยู่บนหน้าตัดต่อ เหมือนกันบน iPhone และ Android",
            "07_mosaic.png",
            "หน้าตัดต่อพร้อมโมเสก Session และ Cuts",
            "ปุ่มโหมด แถวเครื่องมือ และไอคอนสามอันข้างตัวอย่าง เหมือนกันบน iPhone และ Android",
            h,
            [
                ["โมเสก", "กล้องทั้งหมดพร้อมกัน เสียงมาจาก Master", "ทุกใบอนุญาต"],
                ["Session", "กล้องหนึ่งตัวต่อเทค เทคเรียงกัน กดค้างเพื่อตัดเทคออก", "ทุกใบอนุญาต"],
                ["Cuts", "แทร็กหนึ่งต่อกล้อง เสียงมาจากแทร็กบนสุดที่ยังเปิด", "Basic ขึ้นไป"],
                ["กรรไกร", "ตัดฟิล์มที่หัวเล่นเป็นช่วง", "Cuts"],
                ["บั้ง", "พับหรือเปิดคำใบ้สั้นใต้ปุ่มโหมด", "ทั้งสามโหมด"],
                ["ตั้งค่าการแสดง", "เปิดการจัดเฟรมของตัวอย่าง", "ทั้งสามโหมด"],
                ["Sync", "เลื่อนแต่ละมุมได้ถึง 2 วินาที ค่าเลื่อนใช้ร่วมกันในโมเสก Session และ Cuts", "ทั้งสามโหมด"],
                ["ฟิลเตอร์", "ลุคหนึ่งต่อวิดีโอ", "ทั้งสามโหมด"],
                ["รูปทรง", "มาสก์รูปทรงบนวิดีโอหนึ่ง เมื่อมีวิดีโอเดียว จะตามมาสก์ของเฟรม", "Basic ขึ้นไป"],
                ["ตัวเลือก", "ตัวเลือกการส่งออก", "ทั้งสามโหมด"],
                ["ส่งออก", "เขียนฟิล์ม", "ทั้งสามโหมด"],
                ["รูปทรงข้างตัวอย่าง", "วนมาสก์ของเฟรม: ไม่มี แล้วรูปทรงเดียวกับตอนถ่าย ไม่มีสามเหลี่ยม", "Basic ขึ้นไป"],
                ["แนวข้างตัวอย่าง", "อัตโนมัติ แนวตั้ง แนวนอน สี่เหลี่ยมจัตุรัส", "ทั้งสามโหมด สี่เหลี่ยมจัตุรัสสลับเฉพาะด้านนอกกับด้านใน"],
                ["เฟรมข้างตัวอย่าง", "ด้านนอก กึ่งกลาง ด้านใน กำหนดเอง", "ซ่อนเมื่อแนวเป็นอัตโนมัติ"],
                ["ย่อ ขยาย พอดี", "ใต้ตัวอย่างในตั้งค่าการแสดง ปุ่มทั้งสามซ่อนใน Session", "ตั้งค่าการแสดง"],
                ["เมนู", "จัดให้เท่าเฟรมที่เล็กที่สุด และใช้การตั้งค่าการแสดงกับทุกวิดีโอ", "ตั้งค่าการแสดง"],
            ],
            "เสียงของโมเสกคือ Master เสียงของ Cuts คือแทร็กบนสุดที่ยังทำงาน",
        ),
    )


LOCALES["de"] = de()
LOCALES["es"] = es()
LOCALES["it"] = it()
LOCALES["pt"] = pt(False)
LOCALES["pt_BR"] = pt(True)
LOCALES["nl"] = nl()
LOCALES["pl"] = pl()
LOCALES["el"] = el()
LOCALES["tr"] = tr()
LOCALES["ja"] = ja()
LOCALES["ko"] = ko()
LOCALES["zh"] = zh(False)
LOCALES["zh_TW"] = zh(True)
LOCALES["th"] = th()

# pt_BR wording tweaks that the shared function left in European Portuguese.
br = LOCALES["pt_BR"]
br["capture"]["lead"] = "Estes controles ficam no visor. São os mesmos no iPhone e no Android. Uma câmera que entra não tem o botão de gravação."
br["capture"]["shot_alt"] = "Controles de captura no visor"
br["capture"]["shot_cap"] = "A mesma fileira no iPhone e no Android. O botão vermelho é a gravação Classic do Master."
br["capture"]["rows"][6][0] = "Virar câmera"
br["capture"]["rows"][6][1] = "Passa da traseira para a frontal."
br["capture"]["rows"][7][1] = "Degraus de zoom óptico. Um toque abre uma roda até o máximo do telefone."
br["capture"]["rows"][9][1] = "Substitui o botão vermelho. Marca um momento; as câmeras já estão gravando."
br["capture"]["rows"][10][1] = "Abre as tomadas."
br["capture"]["rows"][12][0] = "Vídeo / Instant e o número de câmeras"
br["capture"]["rows"][12][1] = "O modo e quantos telefones estão na sessão."
br["capture"]["callout"] = "Uma câmera que entra vê as ferramentas, mas nem botão vermelho nem marca Instant. Só o Master grava ou marca."
br["edit"]["lead"] = "Estes controles ficam na tela de montagem. São os mesmos no iPhone e no Android."
br["edit"]["shot_cap"] = "Botões de modo, fileira de ferramentas e os três ícones ao lado da pré-visualização. Igual no iPhone e no Android."
br["edit"]["rows"][0][1] = "Todas as câmeras juntas. O som vem do Master."
br["edit"]["rows"][1][1] = "Uma câmera por tomada, tomadas em sequência. Toque longo para deixar uma de fora."
br["edit"]["rows"][2][1] = "Uma faixa por câmera. O som vem da faixa de cima que ainda está ativa."
br["edit"]["rows"][5][0] = "Ajuste de tela"
br["edit"]["rows"][5][1] = "Abre o enquadramento da pré-visualização."
br["edit"]["rows"][5][2] = "Os três modos."
br["edit"]["rows"][14][1] = "Sob a pré-visualização em Ajuste de tela. Os três botões ficam ocultos em Session."
br["edit"]["rows"][14][2] = "Ajuste de tela."
br["edit"]["rows"][15][1] = "Alinhar ao quadro menor e aplicar o ajuste de tela a cada vídeo."
br["edit"]["rows"][15][2] = "Ajuste de tela."

body = json.dumps(LOCALES, ensure_ascii=False, indent=2)
OUT.write_text(
    "/* Generated by _gen_icon_i18n.py. Do not edit. */\n"
    "window.VW_ICON_I18N = " + body + ";\n",
    encoding="utf-8",
)
print(OUT, OUT.stat().st_size)
