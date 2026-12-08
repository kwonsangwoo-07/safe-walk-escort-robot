"""Check the Day 6 wheeled model's local turning envelope in MuJoCo.

This is a geometry/kinematics check. It does not command the wheels or prove
collision avoidance, pedestrian clearance, or real-world drivability.
"""

from __future__ import annotations

import argparse
import json
import math
import struct
import zlib
from pathlib import Path

import mujoco

ROOT = Path(__file__).resolve().parents[1]
MODEL_PATH = ROOT / "models" / "escort_wheeled_v1.xml"
IMAGE_DIR = ROOT / "docs" / "images"
ROBOT_GEOMS = (
    "chassis", "top_panel", "beacon", "wheel_left", "wheel_right", "support_front", "support_rear"
)
REQUIRED_PATH_WIDTH_M = 3.0
LANE_CENTERS_Y_M = (-0.65, 0.0, 0.65)
MIN_DESIGN_MARGIN_M = 0.20  # Team assumption for this local geometry check.


def geom_xy_extent(model: mujoco.MjModel, data: mujoco.MjData, geom_id: int) -> tuple[float, float]:
    """Axis-aligned half extent of a box, sphere or cylinder after mj_forward."""
    rotation = data.geom_xmat[geom_id].reshape(3, 3)
    size = model.geom_size[geom_id]
    geom_type = model.geom_type[geom_id]
    if geom_type == mujoco.mjtGeom.mjGEOM_BOX:
        return tuple(float(sum(abs(rotation[axis, dim]) * size[dim] for dim in range(3))) for axis in (0, 1))
    if geom_type == mujoco.mjtGeom.mjGEOM_SPHERE:
        return float(size[0]), float(size[0])
    if geom_type == mujoco.mjtGeom.mjGEOM_CYLINDER:
        return tuple(
            float(size[0] * math.hypot(rotation[axis, 0], rotation[axis, 1]) + size[1] * abs(rotation[axis, 2]))
            for axis in (0, 1)
        )
    raise ValueError(f"Unsupported robot geom type: {geom_type}")


def robot_bounds(model: mujoco.MjModel, data: mujoco.MjData) -> tuple[float, float, float, float]:
    xmin, xmax, ymin, ymax = math.inf, -math.inf, math.inf, -math.inf
    for name in ROBOT_GEOMS:
        geom_id = model.geom(name).id
        x, y = data.geom_xpos[geom_id][:2]
        hx, hy = geom_xy_extent(model, data, geom_id)
        xmin, xmax = min(xmin, float(x) - hx), max(xmax, float(x) + hx)
        ymin, ymax = min(ymin, float(y) - hy), max(ymax, float(y) + hy)
    return xmin, xmax, ymin, ymax


def set_pose(model: mujoco.MjModel, data: mujoco.MjData, y: float, yaw_rad: float) -> None:
    address = int(model.jnt_qposadr[model.joint("base_pose").id])
    data.qpos[address : address + 3] = (0.0, y, 0.34)
    data.qpos[address + 3 : address + 7] = (math.cos(yaw_rad / 2), 0, 0, math.sin(yaw_rad / 2))
    mujoco.mj_forward(model, data)


def check_mechanism(model_path: Path = MODEL_PATH) -> dict[str, object]:
    model = mujoco.MjModel.from_xml_path(str(model_path))
    data = mujoco.MjData(model)
    path_half_width = float(model.geom("pedestrian_path").size[1])
    set_pose(model, data, 0.0, 0.0)
    xmin, xmax, ymin, ymax = robot_bounds(model, data)
    footprint_length = xmax - xmin
    footprint_width = ymax - ymin

    worst_radius = 0.0
    for degrees in range(360):
        set_pose(model, data, 0.0, math.radians(degrees))
        _, _, low_y, high_y = robot_bounds(model, data)
        worst_radius = max(worst_radius, -low_y, high_y)

    margins = {f"y={y:+.2f}m": path_half_width - abs(y) - worst_radius for y in LANE_CENTERS_Y_M}
    minimum_margin = min(margins.values())
    wheel_separation = abs(float(model.body("drive_left").pos[1] - model.body("drive_right").pos[1]))
    return {
        "model": model_path.name,
        "wheel_hinges": ["wheel_left_hinge", "wheel_right_hinge"],
        "model_mass_kg": round(float(model.body_subtreemass[model.body("escort_base").id]), 2),
        "wheel_radius_m": round(float(model.geom("wheel_left").size[0]), 3),
        "wheel_center_separation_m": round(wheel_separation, 3),
        "path_width_m": round(2 * path_half_width, 3),
        "footprint_length_m": round(footprint_length, 3),
        "footprint_width_m": round(footprint_width, 3),
        "turn_envelope_diameter_m": round(2 * worst_radius, 3),
        "lateral_margin_by_center_m": {name: round(value, 3) for name, value in margins.items()},
        "minimum_design_margin_m": MIN_DESIGN_MARGIN_M,
        "passed_local_geometry_check": math.isclose(2 * path_half_width, REQUIRED_PATH_WIDTH_M) and minimum_margin >= MIN_DESIGN_MARGIN_M,
    }


def write_png(path: Path, pixels: object) -> None:
    """Write MuJoCo's RGB array as PNG using the Python standard library."""
    height, width, channels = pixels.shape
    if channels != 3:
        raise ValueError("Expected RGB image")
    scanlines = b"".join(b"\x00" + pixels[row].tobytes() for row in range(height))

    def chunk(kind: bytes, data: bytes) -> bytes:
        return struct.pack(">I", len(data)) + kind + data + struct.pack(">I", zlib.crc32(kind + data) & 0xFFFFFFFF)

    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(
        b"\x89PNG\r\n\x1a\n"
        + chunk(b"IHDR", struct.pack(">IIBBBBB", width, height, 8, 2, 0, 0, 0))
        + chunk(b"IDAT", zlib.compress(scanlines, level=6))
        + chunk(b"IEND", b"")
    )


def render_views() -> list[str]:
    model = mujoco.MjModel.from_xml_path(str(MODEL_PATH))
    data = mujoco.MjData(model)
    set_pose(model, data, -0.65, 0.0)
    outputs = []
    with mujoco.Renderer(model, width=960, height=640) as renderer:
        for camera, filename in (("oblique", "escort_v1_oblique.png"), ("top", "escort_v1_top.png")):
            renderer.update_scene(data, camera=camera)
            pixels = renderer.render()
            if int(pixels.max()) - int(pixels.min()) < 10:
                raise RuntimeError(f"MuJoCo render for {camera} is nearly blank")
            destination = IMAGE_DIR / filename
            write_png(destination, pixels)
            outputs.append(str(destination))
    old_model = mujoco.MjModel.from_xml_path(str(ROOT / "scenes" / "safe_walk_500m.xml"))
    old_data = mujoco.MjData(old_model)
    mujoco.mj_forward(old_model, old_data)
    with mujoco.Renderer(old_model, width=800, height=480) as renderer:
        presentation_camera = mujoco.MjvCamera()
        presentation_camera.type = mujoco.mjtCamera.mjCAMERA_FREE
        presentation_camera.lookat[:] = (7.5, 0.0, 0.0)
        presentation_camera.distance = 13.0
        presentation_camera.azimuth = 90.0
        presentation_camera.elevation = -72.0
        renderer.update_scene(old_data, camera=presentation_camera)
        pixels = renderer.render()
        if int(pixels.max()) - int(pixels.min()) < 10:
            raise RuntimeError("MuJoCo v0 scene render is nearly blank")
        destination = IMAGE_DIR / "scene_v0_500m.png"
        write_png(destination, pixels)
        outputs.append(str(destination))
    return outputs


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--render", action="store_true", help="Save actual MuJoCo camera views as PNGs")
    args = parser.parse_args()
    result = check_mechanism()
    if args.render:
        result["rendered_images"] = render_views()
    print(json.dumps(result, ensure_ascii=False, indent=2))
    if not result["passed_local_geometry_check"]:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
