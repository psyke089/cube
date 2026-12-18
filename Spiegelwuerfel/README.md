# Spiegelwürfel · Druck und Montage

**Prusa CORE One L+ INDX 8-Tool · Tool 1 (T0) · Prusament PLA · 0,4 mm High Flow**

## Vor dem Druck

1. Am Drucker Modell, Werkzeug, HF-Düse und eingelegtes Filament abgleichen. Die installierte Firmware ist unbekannt. Das bestätigte Profil nennt 9.0.0 und prüft auf COREONEL-INDX, G-Code-Level 2, Input Shaper und INDX Lock. Die Firmware mit dem [Prusa-Änderungsprotokoll](https://help.prusa3d.com/de/changelog/core-one-l-indx) abgleichen. Bei Kompatibilitätswarnungen abbrechen und die Abweichung klären.
2. Die gewünschte BGCODE-Datei im PrusaSlicer G-Code Viewer öffnen. Erste Schicht, Werkzeug und Rastbereiche mit Druckbahnen.png vergleichen. Diese separate Sichtkontrolle steht noch aus.
3. Zuerst **Passungstest.bgcode** drucken und abkühlen lassen. Die Probe enthält zwei 41 mm lange Ausschnitte der Vorderseite. Das Teil mit der Feder auf der Standfläche lassen. Das Gegenstück um die lange waagerechte Achse um 180° kippen. Glatte Außenseiten bündig halten und die Stufen gerade ineinanderschieben. Die Feder soll leicht einrasten, ohne Kraftspitzen oder Weißbruch. Mehrmals öffnen. Bei Klemmen, Rissen oder fehlendem Halt den Hauptdruck zurückstellen.
4. Bei passender Probe **Spiegelwuerfel_komplett.bgcode** drucken. Beide Hälften stehen mit der geschlossenen Fläche auf dem Bett. Die zwei Einzeldateien sind Alternativen, etwa für einen Nachdruck. Kein erneutes Slicen erforderlich.

| BGCODE-Datei | Schichten | PLA | Länge | Normalmodus |
|---|---:|---:|---:|---:|
| Passungstest | 135 | 8,02 g | 2,69 m | 26 min 53 s |
| Spiegelwuerfel_komplett | 460 | 322,92 g | 108,27 m | 7 h 28 min 58 s |
| Spiegelwuerfel_Teil_A | 460 | 168,82 g | 56,60 m | 3 h 58 min 06 s |
| Spiegelwuerfel_Teil_B | 425 | 154,12 g | 51,67 m | 3 h 35 min 38 s |

PrusaSlicer-Schätzungen. Test und gemeinsame Platte ergeben zusammen **330,94 g und 7 h 55 min 51 s**. Materialreserve einplanen.

## Öffnen und Bekleben

Die Farben in Offen.png und Geschlossen.png unterscheiden die beiden Teile. Gedruckt wird einfarbig. Auf der gemeinsamen Platte steht A links, B rechts. B wie beim Test um die Links-rechts-Achse kippen. Die höchste vordere Stufe von A liegt dann unter der tiefsten passenden Aussparung in B. Alle vier Seiten parallel führen und gerade schließen. Zum Öffnen beide Hälften greifen und ohne Verdrehen entlang der senkrechten Achse auseinanderziehen. Zuerst am unbeklebten Würfel prüfen. Den beklebten Würfel beim Tragen von unten stützen.

**120 × 120 × 120 mm sind das CAD-Außenmaß des PLA-Körpers.** Pro Achse kommen zweimal Spiegel- und Kleberschichtdicke hinzu. Reale Druckmaße hängen unter anderem von Kalibrierung, Abkühlung und Verzug ab.

Spiegelraster.png zeigt die vier Außenansichten der montierten Schalen. Pro Fläche sind 24 × 24 Rasterfelder vorgesehen, insgesamt 3.456, davon 1.695 auf A und 1.761 auf B. Die schwarze Linie markiert die Fugenmitte. Keine Matte, Klebeschicht oder Fliese darf die Fuge überbrücken.

- Das Raster vor dem Kleben trocken auslegen. Tatsächliche Plättchenbreite einschließlich vorhandener Mattenfugen messen. Schon 0,1 mm zusätzlicher Abstand je Zwischenraum summieren sich auf 2,3 mm pro Reihe.
- Bei exakt 5,00 mm breiten Plättchen bleibt im 5-mm-Raster kein Spiel. An den senkrechten Stufen je Seite mindestens 0,16 mm zur Rasterlinie freihalten, entlang der waagerechten Fuge ebenfalls etwas Luft vorsehen. Dafür an der Fuge schmalere oder passend konfektionierte Randplättchen verwenden. Die 0,32 mm breite Bewegungsfuge im Kunststoff darf durch die Spiegel nicht verengt werden.
- Jede Hälfte getrennt bekleben. Kleber von Rastflächen und Trennkanten fernhalten. Zuerst eine Stufe mit den echten Plättchen prüfen. Die zusätzliche Masse der Spiegel und die realen Klebefugen sind im Passungstest nicht enthalten.

## Konstruktion und Prüfung

| Merkmal | Ergebnis |
|---|---|
| A, Drucklage | 120 × 120 × 92 mm, 379,46 cm³ geometrisches Volumen |
| B, Drucklage | 120 × 120 × 85 mm, 342,18 cm³ geometrisches Volumen |
| Grundkörper | 10 mm Wand und Böden, nominell 100 mm Innenkante |
| Steckverbindung | 12 mm Übergriff auf den Plateaus, 4,85 mm je Lippe, 0,30 mm seitliches Spiel pro Wand, 0,20 mm Luft am inneren Anschlag |
| Stufen | 35 bis 80 mm Höhe, 5 oder 10 mm Sprung, innere Stufen um 1,2 mm versetzt |
| Verriegelung | Vier integrierte 1,6-mm-Federn, je 0,55 mm Nockenhöhe, 0,25 mm nominelle Auslenkung |

Die Volumina beschreiben die geschlossenen CAD-Körper vor dem Slicen. Der Slicer füllt die Wandquerschnitte mit 20 % Grid sowie massiven Deckschichten und Konturen.

- OpenSCAD und Trimesh/NumPy bestätigen je ein geschlossenes, konsistent orientiertes Mesh pro Hälfte. Die äußeren Fugenecken beider Netze wurden auf allen vier Seiten mit dem Raster und dem vorgesehenen Spiel verglichen.
- Die STEP-Datei enthält beide Hälften in Montagelage. Open CASCADE hat die ebenen STL-Flächen zusammengeführt und nach STEP-Rückimport zwei gültige Volumenkörper bestätigt. Das gemeinsame Volumen der Ausgangskörper beträgt 0 mm³.
- Nur die vier Rastprofile pro Schale haben oberhalb der Druckplatte nach unten gerichtete Flächen. Ihre Rampen liegen höchstens 36,1° zur Senkrechten. In den vier Rastquerschnitten wurde der axiale Auszug über 12 mm in Schritten von 0,01 mm untersucht. In Ruhelage bleiben an der Nocke 0,25 mm frei. Beim Ausziehen muss jede Feder um bis zu 0,25 mm nach innen nachgeben. Die übrigen Stufen lassen sich axial trennen.
- Alle vier BGCODE-Dateien wurden blockweise per CRC32 geprüft und dekodiert. Kontrolliert wurden Werkzeugwahl, Profilprüfungen, Schichtfolge, Extrusionsendpunkte und Abschluss. Keine Stützbahnen. Auf der gemeinsamen Platte liegen die Teile 14 mm auseinander. Druckbahnen.png zeigt ausgewählte Schichten aus den dekodierten Bewegungen mit angenäherten Linienbreiten.
- Es gab keinen physischen Probedruck und keine Kraft- oder Dauerprüfung. Die kleine Probe prüft eine Rastung. Sie erfasst weder den Verzug über 120 mm noch das Zusammenspiel aller vier Federn. Die grafische PrusaSlicer-Vorschau war ohne Display nicht verfügbar.

## Dateien und Reproduktion

Spiegelwuerfel.scad ist die parametrische Quelle. Die beiden STL-Dateien liegen druckorientiert vor. Spiegelwuerfel.3mf enthält beide Objekte samt Positionen und vollständiger Konfiguration. Profil_20.ini enthält dieselben Einstellungen.

Die bestätigte Datei `~/devshells/3dprint/config.ini` wurde aus PrusaSlicer 2.9.8 exportiert. Verwendet wurden `Prusa CORE One L INDX 8T HF0.4 nozzle` (COREONEL_INDX8T), `0.20mm Balanced ★ @COREONELINDX HF0.4` und `Prusament PLA @COREONEINDX HF0.4`. Die Herkunft des lokalen Exports konnte nicht unabhängig mit dem aktuellen Herstellerpaket verglichen werden. PrusaSlicer 2.9.7 hat sämtliche Einstellungen im strikten Modus übernommen. Geändert wurde nur die Fülldichte von 15 auf 20 %. Die Start-, Werkzeug- und Endsequenzen stammen vollständig aus dem Profil. Nach dem Wiederöffnen der 3MF stimmten alle 377 Einstellungen mit Profil_20.ini überein.

Devshell unter NixOS im entpackten Verzeichnis starten. Für eine erneute Ausgabe in ein separates Verzeichnis genügen folgende Befehle.

```sh
nix develop ~/devshells/3dprint
mkdir -p neu
openscad -D 'teil="A"' -o neu/Spiegelwuerfel_Teil_A.stl Spiegelwuerfel.scad
openscad -D 'teil="B"' -o neu/Spiegelwuerfel_Teil_B.stl Spiegelwuerfel.scad
openscad -D 'teil="Test"' -o neu/Passungstest.stl Spiegelwuerfel.scad
prusa-slicer --config-compatibility disable --dont-arrange --export-gcode -o neu/Spiegelwuerfel_komplett.bgcode Spiegelwuerfel.3mf
prusa-slicer --config-compatibility disable --load Profil_20.ini --center 150,137.5 --export-gcode -o neu/Passungstest.bgcode neu/Passungstest.stl
```

Der 3MF-Befehl verwendet die gespeicherte Geometrie. Nach CAD-Änderungen die Objekte im Projekt durch die neuen STL-Dateien ersetzen und die Prüfungen wiederholen. Wegen des gesperrten Nix-Daemon-Sockets wurden die bereits vorhandenen Devshell-Werkzeuge direkt aus dem Nix-Store aufgerufen. Verwendet wurden OpenSCAD 2021.01, Trimesh 5.2.2, NumPy, PrusaSlicer 2.9.7 sowie für STEP das lokal vorhandene Open CASCADE 7.6.1. Es wurden keine globalen Pakete installiert und keine Druckaufträge übertragen.
