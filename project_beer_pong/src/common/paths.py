"""Central paths and file names of the Beer Pong project.

Purpose : one place that defines where data, models, results and the Task 8
          prediction files live, and how frames and labels are named.
Used by : every script in src/ (import from here, never hard-code paths).
Check   : run ``python -m src.common.paths`` from project_beer_pong/.
"""
from pathlib import Path

# project_beer_pong/ (this file lives in project_beer_pong/src/common/)
PROJECT_ROOT = Path(__file__).resolve().parents[2]

# --- data set (recorded, measured, labelled or given) -----------------------
DATA = PROJECT_ROOT / "data"
VIDEOS_RAW = DATA / "videos_raw"                # uncut recordings, per camera
VIDEOS = DATA / "videos"                        # cut videos (task 2c), per camera
FRAMES = DATA / "frames"                        # single frames (task 2c)
LABELS = DATA / "labels"                        # label text files (task 3a)
CALIBRATION = DATA / "calibration"              # calibration recordings (task 4a)
TESTSETS = DATA / "task8_testsets"              # given test sets and camera parameters
LANDING_POSITIONS = DATA / "landing_positions.csv"   # measured landing positions (task 2b)
REFERENCE_POINTS = DATA / "reference_points.csv"     # measured world points for calibration (task 4a)

# --- everything produced by code --------------------------------------------
MODELS = PROJECT_ROOT / "models"
RESULTS = PROJECT_ROOT / "results"
PREDICTIONS_TASK8 = PROJECT_ROOT / "predictions_task8"

CAMERAS = (1, 2)


def results_dir(task: int) -> Path:
    """Folder for figures, intermediate results and notes of one task (1 to 8)."""
    if task not in range(1, 9):
        raise ValueError(f"task must be 1..8, got {task}")
    return RESULTS / f"task{task}"


def _check(trajectory: int, camera: int, frame: int) -> None:
    if camera not in CAMERAS:
        raise ValueError(f"camera must be one of {CAMERAS}, got {camera}")
    if trajectory < 1 or frame < 0:
        raise ValueError("trajectory starts at 1, frame id at 0")


def frame_stem(trajectory: int, camera: int, frame: int) -> str:
    """File name without extension, e.g. traj012_cam1_frame0045."""
    _check(trajectory, camera, frame)
    return f"traj{trajectory:03d}_cam{camera}_frame{frame:04d}"


def frame_path(trajectory: int, camera: int, frame: int, ext: str = "png") -> Path:
    """data/frames/traj012/cam1/traj012_cam1_frame0045.png"""
    stem = frame_stem(trajectory, camera, frame)
    return FRAMES / f"traj{trajectory:03d}" / f"cam{camera}" / f"{stem}.{ext}"


def label_path(trajectory: int, camera: int, frame: int) -> Path:
    """Label file of a frame: same name, extension .txt, same structure under data/labels/."""
    stem = frame_stem(trajectory, camera, frame)
    return LABELS / f"traj{trajectory:03d}" / f"cam{camera}" / f"{stem}.txt"


def video_path(trajectory: int, camera: int, raw: bool = False, ext: str = "mp4") -> Path:
    """data/videos/cam1/traj012_cam1.mp4 (raw=True: data/videos_raw/...)."""
    _check(trajectory, camera, 0)
    base = VIDEOS_RAW if raw else VIDEOS
    return base / f"cam{camera}" / f"traj{trajectory:03d}_cam{camera}.{ext}"


if __name__ == "__main__":
    folders = [DATA, VIDEOS_RAW, VIDEOS, FRAMES, LABELS, CALIBRATION, TESTSETS, MODELS, RESULTS, PREDICTIONS_TASK8]
    folders += [results_dir(t) for t in range(1, 9)]
    for folder in folders:
        status = "ok     " if folder.is_dir() else "MISSING"
        print(f"{status} {folder.relative_to(PROJECT_ROOT)}")
    print("example frame:", frame_path(12, 1, 45).relative_to(PROJECT_ROOT))
    print("example label:", label_path(12, 1, 45).relative_to(PROJECT_ROOT))
