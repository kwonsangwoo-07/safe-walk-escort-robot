"""Scripted MuJoCo example: a person walks beside the marker, then it returns.

The pedestrian pose is provided by this script. This is not human detection,
autonomous following, wheel control, or physical collision avoidance.
"""

from __future__ import annotations

import argparse
import json
import math
import sys
from pathlib import Path

import mujoco

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from navigation import pedestrian_network, plan_route, route_distance  # noqa: E402
from check_mechanism import IMAGE_DIR, write_png  # noqa: E402
from check_sensors import ANGLES_DEG, LOW_CANDIDATE_M, scan_obstacle  # noqa: E402

ROBOT_LANE_Y_M = -0.65
PERSON_LANE_Y_M = 0.65
ROBOT_HALF_WIDTH_M = 0.38
PERSON_RADIUS_M = 0.18
PATH_HALF_WIDTH_M = 1.5
MIN_DEMO_CLEARANCE_M = 0.20  # Demonstration threshold, not a human safety standard.


def _mocap_id(model: mujoco.MjModel, name: str) -> int:
    body_id = model.body(name).id
    mocap_id = int(model.body_mocapid[body_id])
    if mocap_id < 0:
        raise ValueError(f"{name} must be a mocap body in the route scene")
    return mocap_id


def _route_points(positions: dict[str, tuple[float, float]], route: list[str]):
    """Yield positions about 1 m apart, including both route endpoints."""
    yield positions[route[0]]
    for a, b in zip(route, route[1:]):
        start = positions[a]
        end = positions[b]
        steps = max(1, math.ceil(math.hypot(end[0] - start[0], end[1] - start[1])))
        for index in range(1, steps + 1):
            fraction = index / steps
            yield (start[0] + fraction * (end[0] - start[0]), start[1] + fraction * (end[1] - start[1]))


def _set_poses(
    model: mujoco.MjModel,
    data: mujoco.MjData,
    robot_mocap_id: int,
    person_mocap_id: int,
    robot_x_m: float,
    robot_y_m: float,
    person_x_m: float,
    person_y_m: float,
) -> tuple[tuple[float, float], tuple[float, float]]:
    data.mocap_pos[robot_mocap_id] = (robot_x_m, robot_y_m, 0.43)
    data.mocap_pos[person_mocap_id] = (person_x_m, person_y_m, 0.08)
    mujoco.mj_forward(model, data)
    robot = data.body("escort_robot").xpos
    person = data.body("pedestrian").xpos
    return (float(robot[0]), float(robot[1])), (float(person[0]), float(person[1]))


def run_escort_patrol(length_m: int, person_lane_y_m: float = PERSON_LANE_Y_M) -> dict[str, object]:
    """Check scripted side-by-side travel and the marker's return to start."""
    positions, edges = pedestrian_network(length_m)
    outbound = plan_route(positions, edges, "start", "goal")
    returning = plan_route(positions, edges, "goal", "start")
    model = mujoco.MjModel.from_xml_path(str(ROOT / "scenes" / f"safe_walk_{length_m}m.xml"))
    data = mujoco.MjData(model)
    robot_id = _mocap_id(model, "escort_robot")
    person_id = _mocap_id(model, "pedestrian")

    min_clearance_m = math.inf
    max_longitudinal_gap_m = 0.0
    off_path_snapshots = 0
    escort_snapshots = 0
    for robot_x_m, robot_y_m in _route_points(positions, outbound):
        robot, person = _set_poses(
            model, data, robot_id, person_id,
            robot_x_m, robot_y_m, robot_x_m, person_lane_y_m,
        )
        center_distance_m = math.hypot(robot[0] - person[0], robot[1] - person[1])
        min_clearance_m = min(min_clearance_m, center_distance_m - ROBOT_HALF_WIDTH_M - PERSON_RADIUS_M)
        max_longitudinal_gap_m = max(max_longitudinal_gap_m, abs(robot[0] - person[0]))
        if not (
            0.0 <= robot[0] <= length_m
            and abs(robot[1]) + ROBOT_HALF_WIDTH_M <= PATH_HALF_WIDTH_M
            and abs(person[1]) + PERSON_RADIUS_M <= PATH_HALF_WIDTH_M
        ):
            off_path_snapshots += 1
        escort_snapshots += 1

    person_goal_error_m = math.hypot(person[0] - length_m, person[1] - person_lane_y_m)
    return_snapshots = 0
    for robot_x_m, robot_y_m in _route_points(positions, returning):
        robot, person = _set_poses(
            model, data, robot_id, person_id,
            robot_x_m, robot_y_m, float(length_m), person_lane_y_m,
        )
        if not (0.0 <= robot[0] <= length_m and abs(robot[1]) + ROBOT_HALF_WIDTH_M <= PATH_HALF_WIDTH_M):
            off_path_snapshots += 1
        return_snapshots += 1

    robot_return_error_m = math.hypot(robot[0], robot[1] - ROBOT_LANE_Y_M)
    passed = (
        min_clearance_m >= MIN_DEMO_CLEARANCE_M
        and max_longitudinal_gap_m <= 0.1
        and person_goal_error_m <= 1.0
        and robot_return_error_m <= 1.0
        and off_path_snapshots == 0
    )
    return {
        "scene_m": length_m,
        "outbound_route": outbound,
        "return_route": returning,
        "outbound_distance_m": round(route_distance(positions, outbound), 2),
        "return_distance_m": round(route_distance(positions, returning), 2),
        "escort_snapshots": escort_snapshots,
        "return_snapshots": return_snapshots,
        "minimum_geometric_clearance_m": round(min_clearance_m, 3),
        "maximum_longitudinal_gap_m": round(max_longitudinal_gap_m, 3),
        "person_goal_error_m": round(person_goal_error_m, 3),
        "robot_return_error_m": round(robot_return_error_m, 3),
        "off_path_snapshots": off_path_snapshots,
        "passed_scripted_demo": passed,
    }


def render_night_companion() -> str:
    """Save an actual MuJoCo view; the rendered pixels do not control motion."""
    model = mujoco.MjModel.from_xml_path(str(ROOT / "scenes" / "safe_walk_500m.xml"))
    data = mujoco.MjData(model)
    _set_poses(model, data, _mocap_id(model, "escort_robot"), _mocap_id(model, "pedestrian"), 12.0, ROBOT_LANE_Y_M, 12.0, PERSON_LANE_Y_M)
    camera = mujoco.MjvCamera()
    camera.type = mujoco.mjtCamera.mjCAMERA_FREE
    camera.lookat[:] = (12.0, 0.0, 0.9)
    camera.distance = 10.0
    camera.azimuth = 0.0
    camera.elevation = -38.0
    with mujoco.Renderer(model, width=800, height=480) as renderer:
        renderer.update_scene(data, camera=camera)
        pixels = renderer.render()
    if int(pixels.max()) - int(pixels.min()) < 10:
        raise RuntimeError("Night escort view is nearly blank")
    destination = IMAGE_DIR / "escort_night_side_by_side.png"
    write_png(destination, pixels)
    return str(destination)


def check_unlit_range_rays() -> dict[str, object]:
    """Compare MuJoCo geometry rays with the model lights on and off."""
    model = mujoco.MjModel.from_xml_path(str(ROOT / "models" / "escort_wheeled_v2.xml"))
    data = mujoco.MjData(model)
    obstacle_id = model.geom("test_obstacle").id
    model.geom_size[obstacle_id, 2] = 0.05  # 0.10 m tall test box.
    model.geom_pos[obstacle_id, 2] = 0.05
    mujoco.mj_forward(model, data)
    lit_hits = scan_obstacle(model, data, LOW_CANDIDATE_M)
    model.light_ambient[:] = 0
    model.light_diffuse[:] = 0
    model.light_specular[:] = 0
    model.vis.headlight.ambient[:] = 0
    model.vis.headlight.diffuse[:] = 0
    model.vis.headlight.specular[:] = 0
    mujoco.mj_forward(model, data)
    unlit_hits = scan_obstacle(model, data, LOW_CANDIDATE_M)
    return {
        "test_box_height_m": 0.10,
        "ray_count": len(ANGLES_DEG),
        "lit_hits": lit_hits,
        "unlit_hits": unlit_hits,
        "same_geometry_result": lit_hits > 0 and lit_hits == unlit_hits,
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--length", type=int, choices=(500, 2000), default=500)
    parser.add_argument("--render", action="store_true", help="Save a MuJoCo view of the scripted side-by-side scene")
    args = parser.parse_args()
    result = run_escort_patrol(args.length)
    result["unlit_range_ray_check"] = check_unlit_range_rays()
    if args.render:
        result["rendered_image"] = render_night_companion()
    print(json.dumps(result, ensure_ascii=False, indent=2))
    if not (result["passed_scripted_demo"] and result["unlit_range_ray_check"]["same_geometry_result"]):
        raise SystemExit(1)


if __name__ == "__main__":
    main()
