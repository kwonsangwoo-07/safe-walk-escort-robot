# D04 테스트 시나리오·요구사항 추적표

상태: **팀 검토용 v0.1** · 1차 이동 시뮬레이션 기준 · 관련 [D03 요구사항](requirements.md), [자동 시험](../tests/test_navigation.py), [5일차 실행 기록](day5-verification.md)

요구사항 한 개가 어떤 시험으로 확인되는지 연결합니다. 아래의 `확인됨`은 현재 코드와 MuJoCo 장면의 시뮬레이션 판정이며 실물 로봇 성능이 아닙니다.

| 요구사항 | 시험 | Given — 조건 | When — 실행 | Then — 합격 기준 | 구현·기록 |
| --- | --- | --- | --- | --- | --- |
| R-01 | T-01 | 500 m·2,000 m 보행 연결이 열림 | 시작점에서 목적지까지 경로 탐색 | 두 길이 모두 `start → middle → goal` | `test_normal_route_uses_direct_pedestrian_link`; [기록](day5-verification.md) |
| R-02, S-02 | T-02 | `middle → goal` 연결이 통행 불가로 미리 표시됨 | 두 길이에서 경로 탐색 | 닫힌 연결을 쓰지 않고 `detour_middle`·`detour_goal`을 지남 | `test_blocked_direct_link_uses_open_detour`; [기록](day5-verification.md) |
| R-01 | T-03 | 출발 연결까지 통행 불가로 표시됨 | 경로 탐색 | 갈 수 없다는 오류를 명시하고 이동을 시작하지 않음 | `test_no_route_fails_explicitly` |
| R-03, S-01 | T-04 | 500 m·2,000 m × 정상·차단의 네 조건 | MuJoCo 가상 위치를 읽는 이동 시연 | 네 조건 모두 목표 오차 1 m 이하, 보행로 밖 기록 0건, `passed: true` | `test_mujoco_virtual_location_reaches_goal`; [기록](day5-verification.md) |
| S-03 | 후속 | 사람·차량이 존재하는 동적 장면 | 실제 구동·감지·제동 시험 | 충돌 없음 | **이번 단계에서 판정하지 않음** |

## 판정 순서

1. [장면](scene.md)의 XML을 생성하고 로딩합니다.
2. T-01~T-03으로 경로 선택과 실패 처리를 확인합니다.
3. T-04의 네 조건을 실행하고 경로·가상 위치·오차·경계 기록을 함께 봅니다.
4. 한 단계가 실패하면 [개발 범위](development-scope.md)의 단계별 확인 순서에 따라 원인을 고친 뒤 다시 실행합니다.

차단 정보는 시험 시작 전에 제공됩니다. 센서가 장애물을 자동으로 발견하거나 이동 중 재탐색하는 시험은 아닙니다. `src/judge.py`와 `tests/test_judge.py`는 이전 입력 기록 판정 예제이며 위 R-01~R-03 합격 건수에 더하지 않습니다.
