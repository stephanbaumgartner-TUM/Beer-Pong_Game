# src/

Der gesamte Code des Projekts. Ein Unterordner je Aufgabe, dazu `common/` für alles, was mehrere Aufgaben nutzen.

| Ordner | Code für |
| --- | --- |
| `common/` | Pfade und Dateinamen (`paths.py`), gemeinsame Hilfsfunktionen |
| `task2_data_acquisition/` | Videos schneiden, Frames extrahieren und benennen (2c) |
| `task3_object_detection/` | Training, Vergleich, Anwendung, Jitter (3b bis 3e) |
| `task4_calibration_3d/` | Kameraparameter, 3D-Koordinaten, Trajektorien, Landepunkte (4a bis 4d) |
| `task5_uncertainty/` | Unsicherheiten, lineare Regression (5b bis 5e) |
| `task6_physics_prediction/` | Physikbasierte Modelle und Auswertung (6b bis 6d) |
| `task7_ml_prediction/` | ML-Modell und Auswertung (7b bis 7d) |
| `task8_new_datasets/` | Anwendung auf die Testsets, probabilistisches Modell (8a bis 8e) |

Für Aufgabe 1 gibt es keinen Code-Ordner. Die Ergebnisse von Aufgabe 1 liegen in `results/task1/`.

## Dateinamen

`task<Nr><Teilaufgabe>_<was_das_skript_tut>.py`, zum Beispiel `task2c_extract_frames.py` oder
`task4c_ball_position_3d.py`. So führt der Dateiname direkt zur Teilaufgabe im Aufgabenblatt.
Notebooks heißen nach demselben Muster.

## Jede Datei beginnt mit einem Kopfkommentar

Zweck, zugehörige Teilaufgabe, Eingaben (welche Dateien aus `data/` oder `results/`), Ausgaben (wohin).

## Pfade

Immer aus `common/paths.py` importieren, nie fest eintragen:

```python
from src.common.paths import FRAMES, results_dir, frame_path
```

Skripte aus `project_beer_pong/` als Modul starten: `python -m src.task3_object_detection.<skript>`.
