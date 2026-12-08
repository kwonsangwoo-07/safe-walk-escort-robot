"""Acceptance checks for the Day 6 model dimensions and turn clearance."""

import sys
from pathlib import Path

import mujoco

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
from check_mechanism import MODEL_PATH, check_mechanism  # noqa: E402


def test_v1_model_has_expected_joints_and_local_clearance():
    model = mujoco.MjModel.from_xml_path(str(MODEL_PATH))
    assert [model.joint(i).name for i in range(model.njnt)] == [
        "base_pose", "wheel_left_hinge", "wheel_right_hinge"
    ]
    result = check_mechanism()
    assert result["path_width_m"] == 3.0
    assert result["footprint_length_m"] == 0.76
    assert result["footprint_width_m"] == 0.8
    assert result["turn_envelope_diameter_m"] < 1.0
    assert min(result["lateral_margin_by_center_m"].values()) >= 0.2
    assert result["passed_local_geometry_check"]


def test_narrower_path_does_not_pass_the_geometry_check(tmp_path):
    narrower_model = tmp_path / "narrow.xml"
    source = MODEL_PATH.read_text(encoding="utf-8")
    assert 'size="2 1.5 0.015"' in source
    narrower_model.write_text(source.replace('size="2 1.5 0.015"', 'size="2 0.4 0.015"'), encoding="utf-8")
    assert not check_mechanism(narrower_model)["passed_local_geometry_check"]
