# Beer Pong – ML4PD Prüfungsprojekt (WiSe 2026/27)

Mit zwei synchronen Kameras die 3D-Flugbahn eines Tischtennisballs bestimmen und den Landepunkt vorhersagen.
Dieser Ordner ist der Inhalt des Abgabe-Zips (Abgabe 20.01.2027 auf Moodle).

Team: Stephan Baumgartner, Annika Baur, Aida Strüber, Stefan Seitz

## Was liegt wo

| Ordner | Inhalt | Aufgabenblatt |
| --- | --- | --- |
| `report/` | Bericht als PDF, höchstens 20 Seiten | Additional information |
| `presentation/` | Folien der Präsentation | Additional information |
| `src/` | Code, ein Unterordner je Aufgabe | Aufgaben 2 bis 8 |
| `data/` | Datensatz: Videos, Frames, Labels, gemessene Landepunkte, Testsets | Aufgaben 2, 3a, 4a, 8 |
| `models/` | Trainierte Modelle | Aufgaben 3b, 7b, 8d |
| `results/` | Abbildungen, Zwischenergebnisse und Stichpunkte je Aufgabe | Aufgaben 1 bis 8 |
| `predictions_task8/` | Die CSV-Dateien aus 8b, 8c und 8d | Aufgabe 8 |

Jeder Ordner hat eine eigene `README.md` mit den Details.

## Regeln

1. Gleiche Nummer, gleicher Ort: Code zu Aufgabe N liegt in `src/taskN_…/`, seine Ausgaben in `results/taskN/`.
2. `data/` ist der Datensatz. Dort liegt nur, was aufgenommen, gemessen, gelabelt oder vorgegeben wurde.
3. `predictions_task8/` enthält nur die Abgabedateien aus Aufgabe 8, mit den Dateinamen aus dem Aufgabenblatt.
4. Pfade kommen aus `src/common/paths.py`. Kein Skript enthält feste Pfade eines eigenen Rechners.
5. Dateinamen: klein, mit Unterstrich, ohne Leerzeichen und Umlaute, Nummern mit führenden Nullen.

## Code ausführen

```bash
cd project_beer_pong
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python -m src.common.paths       # prüft, ob alle Ordner gefunden werden
```

Skripte werden aus `project_beer_pong/` als Modul gestartet, zum Beispiel
`python -m src.task2_data_acquisition.task2c_extract_frames`.

Reihenfolge der Skripte: (noch offen, wird ergänzt, sobald die Skripte stehen)

## Git und große Dateien

In Git liegen Code, Labels, gemessene Landepunkte, Ergebnisse, Bericht und Folien.
Nicht in Git liegen `data/videos_raw/`, `data/videos/`, `data/frames/`, `data/calibration/`,
`data/task8_testsets/` und `models/`. Diese Dateien liegen lokal im selben Ordner und kommen von der
gemeinsamen Ablage: (noch offen)

## Abgabe

Das Zip wird aus diesem Ordner auf der Festplatte gepackt, nicht aus Git, weil die großen Dateien nur lokal liegen.
Vor dem Packen `.venv/`, `__pycache__/` und `.gitkeep`-Dateien entfernen.
