"""Check whether candidate front range-ray heights intersect test obstacles.

MuJoCo ray casting tests geometric visibility only. It does not simulate a
commercial lidar's reflectance, noise, timing, or detection software.
"""

from __future__ import annotations

import argparse
import json
import math
from pathlib import Path

import mujoco
import numpy as np

from check_mechanism import IMAGE_DIR, write_png

ROOT = Path(__file__).resolve().parents[1]
MODEL_PATH = ROOT / "models" / "escort_wheeled_v2.xml"
OBSTACLE_HEIGHTS_M = (0.05, 0.10, 0.20)
HIGH_CANDIDATE_M = 0.16
LOW_CANDIDATE_M = 0.08
MIN_RANGE_M = 0.15
MAX_RANGE_M = 8.0
ANGLES_DEG = range(-90, 91)  # 181 idealized horizontal rays, 1 degree apart.


def scan_obstacle(model: mujoco.MjModel, data: mujoco.MjData, height_m: float) -> int:
    obstacle_id = model.geom("test_obstacle").id
    origin = data.site("lidar_front").xpos.copy()
    origin[2] = height_m
    group = np.array([1, 0, 0, 0, 0, 0], dtype=np.uint8)
    geom_id = np.array([-1], dtype=np.int32)
    normal = np.zeros(3, dtype=np.float64)
    hits = 0
    for angle_deg in ANGLES_DEG:
        angle = math.radians(angle_deg)
        direction = np.array((math.cos(angle), math.sin(angle), 0.0), dtype=np.float64)
        distance = mujoco.mj_ray(model, data, origin, direction, group, True, model.body("escort_base").id, geom_id, normal)
        if int(geom_id[0]) == obstacle_id and MIN_RANGE_M <= distance <= MAX_RANGE_M:
            hits += 1
    return hits


def check_sensors(model_path: Path = MODEL_PATH) -> dict[str, object]:
    model = mujoco.MjModel.from_xml_path(str(model_path))
    data = mujoco.MjData(model)
    obstacle_id = model.geom("test_obstacle").id
    selected_site_height_m = None
    rows = []
    for obstacle_height_m in OBSTACLE_HEIGHTS_M:
        model.geom_size[obstacle_id, 2] = obstacle_height_m / 2
        model.geom_pos[obstacle_id, 2] = obstacle_height_m / 2
        mujoco.mj_forward(model, data)
        selected_site_height_m = float(data.site("lidar_front").xpos[2])
        high_hits = scan_obstacle(model, data, HIGH_CANDIDATE_M)
        low_hits = scan_obstacle(model, data, LOW_CANDIDATE_M)
        rows.append({
            "obstacle_height_m": obstacle_height_m,
            "high_0_16m_hits": high_hits,
            "low_0_08m_hits": low_hits,
        })
    return {
        "model": model_path.name,
        "scan_angle_deg": [-90, 90],
        "ray_count": len(ANGLES_DEG),
        "selected_site_height_m": round(selected_site_height_m, 3),
        "rows": rows,
        "passed_height_design_check": (
            math.isclose(selected_site_height_m, LOW_CANDIDATE_M, abs_tol=1e-6)
            and rows[0]["high_0_16m_hits"] == rows[0]["low_0_08m_hits"] == 0
            and rows[1]["high_0_16m_hits"] == 0 < rows[1]["low_0_08m_hits"]
            and rows[2]["high_0_16m_hits"] > 0 and rows[2]["low_0_08m_hits"] > 0
        ),
    }


def render_obstacle() -> str:
    model = mujoco.MjModel.from_xml_path(str(MODEL_PATH))
    data = mujoco.MjData(model)
    mujoco.mj_forward(model, data)
    with mujoco.Renderer(model, width=960, height=640) as renderer:
        option = mujoco.MjvOption()
        option.geomgroup[5] = 1  # Show illustrative rays; ray tests exclude this geom group.
        renderer.update_scene(data, camera="oblique", scene_option=option)
        pixels = renderer.render()
    if int(pixels.max()) - int(pixels.min()) < 10:
        raise RuntimeError("MuJoCo sensor view is nearly blank")
    destination = IMAGE_DIR / "sensor_height_v2.png"
    write_png(destination, pixels)
    return str(destination)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--render", action="store_true")
    args = parser.parse_args()
    result = check_sensors()
    if args.render:
        result["rendered_image"] = render_obstacle()
    print(json.dumps(result, ensure_ascii=False, indent=2))
    if not result["passed_height_design_check"]:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
