"""Counterchecks for the scripted co-motion and return demonstration."""

import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
from run_escort_patrol_demo import check_unlit_range_rays, run_escort_patrol  # noqa: E402


@pytest.mark.parametrize("length_m", [500, 2000])
def test_person_stays_beside_marker_and_marker_returns(length_m):
    result = run_escort_patrol(length_m)
    assert result["outbound_route"] == ["start", "middle", "goal"]
    assert result["return_route"] == ["goal", "middle", "start"]
    assert result["outbound_distance_m"] == result["return_distance_m"] == length_m
    assert result["minimum_geometric_clearance_m"] >= 0.2
    assert result["maximum_longitudinal_gap_m"] <= 0.1
    assert result["person_goal_error_m"] <= 1.0
    assert result["robot_return_error_m"] <= 1.0
    assert result["off_path_snapshots"] == 0
    assert result["passed_scripted_demo"]


def test_a_too_close_person_lane_is_rejected():
    result = run_escort_patrol(500, person_lane_y_m=-0.25)
    assert result["minimum_geometric_clearance_m"] < 0.2
    assert not result["passed_scripted_demo"]


def test_range_rays_still_intersect_the_box_without_scene_lighting():
    result = check_unlit_range_rays()
    assert result["ray_count"] == 181
    assert result["lit_hits"] == result["unlit_hits"] == 25
    assert result["same_geometry_result"]
