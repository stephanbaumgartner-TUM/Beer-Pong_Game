# data/

Der Datensatz: alles, was aufgenommen, gemessen, gelabelt oder vorgegeben wurde.
Code schreibt hier nur beim Schneiden der Videos und beim Extrahieren der Frames (Aufgabe 2c).
Alles andere, was Code erzeugt, gehört nach `results/`.

## Ordner und Dateien

| Pfad | Inhalt | Teilaufgabe | In Git |
| --- | --- | --- | --- |
| `landing_positions.csv` | Gemessene Landepunkte, eine Zeile je Wurf | 2b | ja |
| `reference_points.csv` | Gemessene Weltkoordinaten der Referenzpunkte für die Kalibrierung (anlegen, sobald gemessen) | 4a | ja |
| `videos_raw/cam1/`, `videos_raw/cam2/` | Ungeschnittene Aufnahmen | 2b | nein |
| `videos/cam1/`, `videos/cam2/` | Geschnittene Videos | 2c | nein |
| `frames/trajNNN/camK/` | Einzelbilder | 2c | nein |
| `labels/trajNNN/camK/` | Label-Textdateien, gleicher Name wie das Bild | 3a | ja |
| `calibration/cam1/`, `calibration/cam2/` | Kalibrieraufnahmen aus der Aufnahme-Session | 4a | nein |
| `task8_testsets/` | Gegebene Testsets (Set 1 bis 3) und Kameraparameter, unverändert | 8 | nein |

## Dateinamen

- Videos: `traj012_cam1.mp4`
- Frames: `traj012_cam1_frame0045.png` (Trajektoriennummer, Kameranummer, Frame-ID)
- Labels: `traj012_cam1_frame0045.txt`
- Gleiche Frame-ID in beiden Kameras bedeutet gleicher Zeitpunkt.

Die Namen erzeugt `src/common/paths.py`.

## Koordinatensystem (laut Aufgabenblatt)

- Ursprung: Mittelpunkt des Zielblatts (Mitte der Tischbreite, 30 cm vom Tischende)
- y: entlang der langen Tischseite, in Flugrichtung des Balls
- z: nach oben
- x: quer zur Flugrichtung, Vorzeichen: (noch offen)
- Einheit der Landepunkte: cm

## Aufnahme

| Größe | Kamera 1 | Kamera 2 |
| --- | --- | --- |
| Gerät | (noch offen) | (noch offen) |
| Auflösung | (noch offen) | (noch offen) |
| Bilder pro Sekunde | (noch offen) | (noch offen) |
| Verschlusszeit | (noch offen) | (noch offen) |

Aufnahmedatum: (noch offen) · Anzahl Würfe: (noch offen) · Synchronisation: (noch offen)
