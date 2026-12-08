"""Calculate Day 7 wheel-drive design targets from the MuJoCo v2 model.

These are engineering assumptions for a flat, smooth simulated path. The
actuators are ideal torque bounds, not measured DC motor characteristics.
"""

from __future__ import annotations

import argparse
import json
import math
from pathlib import Path

import mujoco

ROOT = Path(__file__).resolve().parents[1]
MODEL_PATH = ROOT / "models" / "escort_wheeled_v2.xml"
GRAPH_PATH = ROOT / "docs" / "images" / "drive_torque_v2.svg"
ACCELERATION_M_S2 = 0.5
ROLLING_RESISTANCE_RATIO = 0.03
GRAVITY_M_S2 = 9.81
SPEED_M_S = 1.0
TORQUE_MARGIN_FACTOR = 2.0
RUN_HOURS = 1.0
ENERGY_MARGIN_FACTOR = 1.5
POWER_W = {"two_drive_motors": 30, "controller": 15, "range_sensor": 5, "location_receiver": 1, "other": 5}


def calculate_drive(model_path: Path = MODEL_PATH) -> dict[str, object]:
    model = mujoco.MjModel.from_xml_path(str(model_path))
    mass_kg = float(model.body_subtreemass[model.body("escort_base").id])
    radius_m = float(model.geom("wheel_left").size[0])
    force_n = mass_kg * ACCELERATION_M_S2 + ROLLING_RESISTANCE_RATIO * mass_kg * GRAVITY_M_S2
    per_wheel_nm = force_n * radius_m / 2
    design_nm = per_wheel_nm * TORQUE_MARGIN_FACTOR
    wheel_rpm = SPEED_M_S / (2 * math.pi * radius_m) * 60
    actuator_limits = {model.actuator(i).name: float(model.actuator_ctrlrange[i, 1]) for i in range(model.nu)}
    total_power_w = sum(POWER_W.values())
    minimum_energy_wh = total_power_w * RUN_HOURS * ENERGY_MARGIN_FACTOR
    return {
        "model": model_path.name,
        "model_mass_kg": round(mass_kg, 3),
        "wheel_radius_m": round(radius_m, 3),
        "assumed_speed_m_s": SPEED_M_S,
        "assumed_acceleration_m_s2": ACCELERATION_M_S2,
        "assumed_rolling_resistance_ratio": ROLLING_RESISTANCE_RATIO,
        "required_total_force_n": round(force_n, 4),
        "raw_torque_per_wheel_nm": round(per_wheel_nm, 4),
        "torque_margin_factor": TORQUE_MARGIN_FACTOR,
        "design_torque_per_wheel_nm": round(design_nm, 4),
        "target_wheel_speed_rpm": round(wheel_rpm, 2),
        "ideal_simulated_actuator_torque_limits_nm": actuator_limits,
        "assumed_power_budget_w": POWER_W,
        "total_assumed_power_w": total_power_w,
        "one_hour_energy_with_margin_wh": minimum_energy_wh,
        "candidate_battery_nominal_wh": 24 * 5,
        "passed_ideal_torque_bound": len(actuator_limits) == 2 and all(limit >= design_nm for limit in actuator_limits.values()),
    }


def save_graph(result: dict[str, object]) -> Path:
    raw = float(result["raw_torque_per_wheel_nm"])
    design = float(result["design_torque_per_wheel_nm"])
    limit = min(result["ideal_simulated_actuator_torque_limits_nm"].values())
    labels = (("Raw calculation", raw, "#60a5fa"), ("2x design target", design, "#22c55e"), ("v2 ideal limit", limit, "#fbbf24"))
    rows = []
    for index, (label, value, color) in enumerate(labels):
        y = 105 + index * 80
        width = value / 1.1 * 560
        rows.append(f'<text x="24" y="{y+25}" font-size="18" fill="#e5e7eb">{label}</text>')
        rows.append(f'<rect x="230" y="{y}" width="{width:.1f}" height="36" rx="5" fill="{color}"/>')
        rows.append(f'<text x="{240+width:.1f}" y="{y+25}" font-size="18" fill="#f8fafc">{value:.3f} N·m</text>')
    svg = (
        '<svg xmlns="http://www.w3.org/2000/svg" width="960" height="400" viewBox="0 0 960 400">'
        '<rect width="960" height="400" fill="#111827"/>'
        '<text x="24" y="50" font-size="26" font-family="Arial,sans-serif" fill="#ffffff">Wheel torque per side — flat-path design assumptions</text>'
        + ''.join(rows)
        + '<text x="24" y="365" font-size="15" fill="#cbd5e1">MuJoCo v2 bounds ideal joint torque; rated motor torque-speed performance is unverified.</text>'
        + '</svg>'
    )
    GRAPH_PATH.parent.mkdir(parents=True, exist_ok=True)
    GRAPH_PATH.write_text(svg, encoding="utf-8")
    return GRAPH_PATH


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--graph", action="store_true")
    args = parser.parse_args()
    result = calculate_drive()
    if args.graph:
        result["graph"] = str(save_graph(result))
    print(json.dumps(result, ensure_ascii=False, indent=2))
    if not result["passed_ideal_torque_bound"]:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
