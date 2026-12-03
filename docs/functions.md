# 5일차 기능 분해 — 야간 보행자 동행 로봇의 1차 이동 시연

상태: 팀 검토용 v0.1 · 작성: 프로젝트 팀 · 근거: [D03 요구사항](requirements.md), [개발 범위](development-scope.md)

## 범위와 기능 흐름

이번 기능 분해는 **보행 경로 탐색·통행 불가 연결 회피·MuJoCo 가상 위치 확인·목표 지점 도착**에 한정합니다. 호출, 실제 GPS, 장애물 센서, 실제 바퀴 구동, 긴급 신고는 후속 기능입니다.

```mermaid
flowchart TD
    A[500 m 또는 2,000 m 시나리오 선택] --> B[보행 연결 지도와 차단 정보 구성]
    B --> C{통행 가능한 경로가 있습니까?}
    C -- 아니요 --> X[경로 없음 오류로 중단]
    C -- 예 --> D[MuJoCo 장면 불러오기]
    D --> E[임시 로봇 표지를 경로 지점으로 이동]
    E --> F[MuJoCo 좌표를 가상 위치값으로 읽기]
    F --> G[보행로 경계와 목표 오차 확인]
    G --> H{다음 지점이 있습니까?}
    H -- 예 --> E
    H -- 아니요 --> I[경로·거리·오차·판정 결과 출력]
```

차단 정보는 **시나리오가 사전에 제공**합니다. 이동은 mocap 표지의 위치를 1 m 안팎 간격으로 갱신하는 방식이며, 물리 시간에 따른 실제 바퀴 주행이 아닙니다.

## 기능 분해표

| ID | 기능 | 종류 | 입력 → 출력 | 연결 요구사항 | 현재 구현 |
| --- | --- | --- | --- | --- | --- |
| F-01 | 보행 연결 지도 구성 | 입력·운영 | 대표 거리 500/2,000 m → 지점 좌표와 보행 연결 | R-01 | `pedestrian_network()` 구현 |
| F-02 | 차단 연결 적용 | 판단 | 통행 불가 연결 목록 → 탐색에서 제외할 연결 | R-02, S-02 | `blocked_edges` 입력 구현. 자동 감지는 미구현 |
| F-03 | 통행 가능한 경로 탐색 | 판단 | 시작점·목적지·열린 연결 → 최단 지점 순서 또는 경로 없음 오류 | R-01, R-02 | `plan_route()` 구현 |
| F-04 | MuJoCo 장면 준비 | 운영 | 500/2,000 m XML → 모델·데이터·임시 로봇 표지 | R-03 | `run_demo()`의 장면 로드 구현 |
| F-05 | 경로 지점으로 이동 시연 | 행동 | 지점 좌표 → mocap 표지 위치 갱신 | R-03 | 구현. 구동계 제어는 미구현 |
| F-06 | 가상 위치값 확인 | 감지·기록 | MuJoCo 로봇 세계 좌표 → 위치 기록과 목표 좌표의 차이 | R-03 | `xpos` 읽기 구현. 실제 GPS는 미구현 |
| F-07 | 경계·도착 판정 | 안전·판단 | 위치 기록·목표점 → 경계 밖 기록 수·도착 오차 | R-03, S-01 | 현재 장면의 지정 좌표에서 판정 구현 |
| F-08 | 시연 결과 출력 | 운영 | 경로·거리·위치 기록·오차 → JSON과 `passed` | R-01~R-03, S-01 | `run_demo()` 결과 출력 구현 |

## 정상·차단·실패 흐름

| 경우 | 결정 지점 | 예상 결과 | 확인 방법 |
| --- | --- | --- | --- |
| 정상 경로 | F-03이 직접 연결을 선택 | `start → middle → goal` | `test_normal_route_uses_direct_pedestrian_link` |
| 직접 연결 차단 | F-02가 `middle–goal`을 제외하고 F-03 재탐색 | `start → middle → detour_middle → detour_goal → goal` | `test_blocked_direct_link_uses_open_detour` |
| 출발 연결 차단 | F-03에서 도달 가능한 경로가 없음 | `ValueError`로 명시적 중단. 장면 이동은 시작하지 않음 | `test_no_route_fails_explicitly` |
| 정상·차단 통합 시연 | F-04~F-08 실행 | 4개 조건 모두 목표 오차 ≤1 m, 보행로 밖 기록 0건 | `test_mujoco_virtual_location_reaches_goal` |

현재 차단 시나리오는 **이동 시작 전** 차단 정보를 받은 뒤 경로를 정합니다. 이동 중 새 장애물을 발견하고 재탐색하는 기능은 아직 없습니다.

## 인터페이스와 실패 위치

| 경계 | 전달 정보와 단위 | 실패하면 확인할 파일 |
| --- | --- | --- |
| 시나리오 → 지도 | 길이 `m`, 지점 `(x, y)` `m`, 차단 연결 이름 | `src/navigation.py` |
| 지도 → 경로 탐색 | 보행 연결 집합과 차단 연결 집합 | `src/navigation.py` |
| 경로 → MuJoCo 장면 | 순서가 있는 지점 이름과 좌표 `m` | `tools/run_navigation_demo.py`, `scenes/` |
| MuJoCo → 판정 | 표지의 세계 좌표 `m`, 목표 오차 `m`, 경계 밖 기록 수 | `tools/run_navigation_demo.py` |
| 판정 → 사용자 | `route`, `route_distance_m`, `goal_error_m`, `off_path_snapshots`, `passed` | 명령 출력 및 `tests/test_navigation.py` |

먼저 경로 단위 시험을 실행하고, 다음에 MuJoCo 통합 시험을 실행합니다. 이 구분으로 경로 계산 오류와 장면·위치 처리 오류를 나누어 찾습니다.

```powershell
uv run pytest -q tests/test_navigation.py
uv run python tools/run_navigation_demo.py --length 500 --blocked
```

## 후속 기능으로 분리한 항목

동적 바퀴 모델과 장애물 감지, 사람과의 거리 유지, 보행자 호출·동행, 스마트폰·고정 버튼, 실제 GPS·지도, 112·상황실 연동은 이번 기능 분해의 합격 판정에 포함하지 않습니다. 이 기능을 추가할 때에는 새로운 요구사항과 실패 시험을 먼저 정의합니다.
