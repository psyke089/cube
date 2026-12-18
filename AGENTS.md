# 3D-Druck-Workflow

## Ziel

Erstelle anhand der Anforderungen des Nutzers parametrische,
druckvorbereitete Modelle. Der finale G-Code ist für den Drucker
eines Freundes bestimmt; der Nutzer startet den Druck nicht selbst.

## Drucker und Profil

- Drucker: Prusa CORE One L+ INDX 8-Tool
- Düsendurchmesser: 0,4 mm
- Testprofil: `config.ini` im Devshell-Verzeichnis
- Das Profil verwendet derzeit Generic PLA für alle acht Tools.
- Genaues PLA und Zuordnung zum eingelegten Tool sind noch offen.
- Standard für einfarbige PLA-Drucke: Tool 1.
- Das Slicer-Profil verwendet Prusament PLA.
- Im Ergebnis deutlich angeben: Tool 1, Prusament PLA.
- Bei anderen Materialien oder mehreren Farben die Tool-Zuordnung
  vor dem Slicen klären.

Verwende das Testprofil nicht stillschweigend als bestätigtes
Produktionsprofil. Frage bei einem konkreten Druckauftrag nach,
wenn Material, verwendetes Tool oder Profil noch unklar sind.
Erfinde keine Toolwechsel- oder Druckerbefehle.

## Werkzeuge

- OpenSCAD: parametrisches Modell als `.scad`
- Trimesh und NumPy: STL prüfen
- PrusaSlicer: G-Code mit einem bestätigten Profil erzeugen

Die Werkzeuge sind in dieser Devshell verfügbar:

    cd ~/devshells/3dprint
    nix develop

## Vorgehen für einen Druckauftrag

1. Anforderungen und Maße klären. Offene Angaben und Annahmen
   ausdrücklich nennen.
2. Ein editierbares OpenSCAD-Modell erstellen und als STL exportieren.
3. Das STL mindestens auf Abmessungen, Volumen und geschlossenes
   Mesh prüfen. Ergebnisse und Grenzen der Prüfung mitteilen.
4. Mit dem bestätigten Drucker- und Filamentprofil slicen.
   Das verwendete Tool und Profil dokumentieren.
5. Die G-Code-Vorschau in PrusaSlicer prüfen lassen. Ein erfolgreicher
   Export allein bestätigt nicht, dass der Druck erfolgreich sein wird.
6. G-Code und STL bereitstellen. Dazu Material, Tool, Abmessungen,
   verwendetes Profil und offene Punkte nennen.

Keine Druckaufträge automatisch an den Drucker senden oder starten.
