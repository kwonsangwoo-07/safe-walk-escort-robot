"""Day 7 design gates, including deliberate underpowered and misplaced cases."""

import sys
from pathlib import Path

import mujoco
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
from check_drive import calculate_drive  # noqa: E402
from check_sensors import MODEL_PATH, check_sensors  # noqa: E402


def test_v2_drive_target_and_power_budget():
    result = calculate_drive()
    assert result["design_torque_per_wheel_nm"] == 0.8769
    assert result["target_wheel_speed_rpm"] >= 79.5
    assert result["one_hour_energy_with_margin_wh"] == 84.0
    assert result["passed_ideal_torque_bound"]


def test_underpowered_ideal_actuators_fail(tmp_path):
    source = MODEL_PATH.read_text(encoding="utf-8")
    assert source.count('ctrlrange="-1 1"') == 2
    underpowered = tmp_path / "underpowered.xml"
    underpowered.write_text(source.replace('ctrlrange="-1 1"', 'ctrlrange="-0.5 0.5"'), encoding="utf-8")
    assert not calculate_drive(underpowered)["passed_ideal_torque_bound"]


def test_lower_sensor_sees_ten_centimeter_obstacle():
    result = check_sensors()
    assert result["selected_site_height_m"] == 0.08
    assert result["rows"][0]["low_0_08m_hits"] == 0
    assert result["rows"][1]["high_0_16m_hits"] == 0
    assert result["rows"][1]["low_0_08m_hits"] > 0
    assert result["passed_height_design_check"]


def test_misplaced_sensor_site_fails(tmp_path):
    source = MODEL_PATH.read_text(encoding="utf-8")
    assert 'name="lidar_front" pos="0.42 0 -0.26"' in source
    misplaced = tmp_path / "misplaced.xml"
    misplaced.write_text(source.replace('name="lidar_front" pos="0.42 0 -0.26"', 'name="lidar_front" pos="0.42 0 -0.18"'), encoding="utf-8")
    assert not check_sensors(misplaced)["passed_height_design_check"]


def test_virtual_position_sensor_reports_model_world_position():
    model = mujoco.MjModel.from_xml_path(str(MODEL_PATH))
    data = mujoco.MjData(model)
    mujoco.mj_forward(model, data)
    assert np.allclose(data.sensor("virtual_position").data, data.site("gnss_mount").xpos)
