Konstruiere einen funktionalen, ästhetisch außergewöhnlichen Würfel und liefere unmittelbar druckbare Dateien.

## Konstruktion

- Außenmaße exakt 120 × 120 × 120 mm.
- Hohl, mit 10 mm Wandstärke.
- Material: PLA.
- Exakt zwei wiederholt trennbare Bauteile.
- Bündiger, verdeckter Steckverschluss mit überlappenden, auf ca. 5 mm verjüngten Wandabschnitten.
- Überlappung von ca. 10–15 mm.
- Sicherer Zusammenhalt, aber einfach von Hand zu öffnen.
- Keine zusätzlichen Verbindungselemente.
- Glatte Außenflächen und rechtwinklige Kanten.

## Design

Der Würfel wird später vollständig mit 5 × 5 mm großen Spiegelplättchen beklebt. Die äußere Trennlinie muss deshalb exakt entlang des 5-mm-Rasters verlaufen.

Gestalte die Trennlinie über alle vier Seiten asymmetrisch, treppenartig und skulptural. Die geöffneten Hälften sollen außergewöhnlich aussehen, während der geschlossene Würfel optisch eine Einheit bildet.

Berücksichtige realistische Drucktoleranzen, Druckbarkeit und kollisionsfreies Öffnen, auch nach der Spiegelbeklebung.

## Drucker und Slicing

Druckermodell: Prusa CORE One L+ INDX 8-Tool.

https://www.prusa3d.com/en/product/prusa-core-one-l-indx-8-tool/

Übernimm das vollständige Slicing mit PrusaSlicer und dem offiziellen, exakt passenden Druckerprofil.

- Material: PLA.
- Bevorzugte Düsengröße: 0,4 mm.
- Bevorzugte Schichthöhe: 0,2 mm.
- Fülldichte: ca. 20 %.
- Einfarbiger Druck mit einem Werkzeug.
- Optimale Druckausrichtung.
- Möglichst wenig Stützmaterial.
- Hohe Oberflächenqualität und zuverlässige Passgenauigkeit.

Überprüfe die tatsächliche Druckerkonfiguration, insbesondere Düsengröße, Werkzeugzuordnung und Firmware-Kompatibilität. Frage nach, falls diese Informationen nicht ermittelt werden können.

Erzeuge den G-Code ausschließlich mit dem passenden Slicer-Profil und überprüfe das Slicing-Ergebnis.

## Technische Umsetzung

Du arbeitest mit Codex unter NixOS. Wähle selbst geeignete CAD-Werkzeuge und richte sämtliche benötigten Abhängigkeiten einschließlich PrusaSlicer lokal ein. Keine Änderungen an der globalen Systemkonfiguration.

## Ergebnis

Liefere folgende tatsächlich erzeugte Dateien:

- Spiegelwuerfel_komplett.gcode – beide Würfelhälften auf einer Druckplatte.
- Spiegelwuerfel_Teil_A.gcode
- Spiegelwuerfel_Teil_B.gcode
- Passungstest.gcode
- STL-Dateien beider Hälften.
- Geslictes bzw. vollständig konfiguriertes 3MF-Projekt.
- STEP-Datei.
- Parametrischer Konstruktionscode.
- Vorschaubilder des geöffneten und geschlossenen Modells.

Verwende alternativ BGCODE, sofern dies für den Drucker und das Herstellerprofil vorgesehen ist.

Überprüfe die Geometrie, Abmessungen, Steckpassung und Druckbarkeit. Gib Materialverbrauch und voraussichtliche Druckdauer an.

Stelle sämtliche Dateien gesammelt als ZIP bereit.

Arbeite eigenständig, kreativ und pragmatisch. Vermeide Overengineering und unnötige Komplexität.

Mein Ziel ist, die fertige Druckdatei lediglich auf den Drucker übertragen und auf „Print“ klicken zu müssen. Ich möchte weder selbst konstruieren noch slicen müssen.
