# 9일차 시스템·소프트웨어 구조 — 1차 이동 시뮬레이션

03 Design ⑦⑨ · D06 갱신 · 상태: **1인 수행 설계 초안 v0.1** · 근거: [요구사항](requirements.md), [동작 설계](behavior.md), [위험성 평가](risk.md) · 함께 제출: [시험 목록 v2](tests.md#9일차-시험-목록-v2), [상세 WBS](wbs.md), [산출물 목록](register.md)

## 시스템 흐름과 구현 경계

```text
시나리오 길이·사전 차단 정보 → 보행 그래프 → 경로 탐색 → 상태 판단 → MuJoCo 표지 이동
                                                   ↑                    ↓
                                      결과·오류 기록 ← 위치·경계 검사 ← 가상 좌표
```

현재 구현은 `src/navigation.py`와 `tools/run_navigation_demo.py`에 경로·표지 이동·판정이 모여 있습니다. **명시적 상태 기계와 정지 감시는 10일차 구현 대상**입니다. 7일차의 별도 모터·센서 모델 `models/escort_wheeled_v2.xml`은 장거리 경로 시연에 연결되지 않았습니다.

## 모듈·함수·입출력 계약

`m`은 거리, `s`는 시간입니다. 아래 `구현됨`은 현재 코드에 있는 함수이고, `예정`은 함수 이름과 계약만 정한 상태입니다.

| 상태 | 파일 · 함수 | 입력 → 출력과 단위 | 근거 |
| --- | --- | --- | --- |
| 구현됨 | `src/navigation.py` · `pedestrian_network(length_m)` | 길이 `int, m` → 지점별 `(x,y), m`와 보행 연결 집합 | [장면](scene.md), R-01 |
| 구현됨 | `src/navigation.py` · `plan_route(positions, pedestrian_edges, start, goal, blocked_edges)` | 지점·연결·차단 연결 → 순서 있는 지점 목록 또는 경로 없음 오류 | [요구사항](requirements.md) R-01·R-02, E-04·E-05 |
| 구현됨 | `src/navigation.py` · `route_distance(positions, route)` | 지점 좌표 `m`·경로 → 전체 거리 `float, m` | [기능 분해](functions.md), 시간 참고값 |
| 구현됨 | `tools/run_navigation_demo.py` · `run_demo(length_m, blocked)` | 길이 `m`·사전 차단 여부 `bool` → 경로, 거리 `m`, 좌표 기록 건수, 목표 오차 `m`, 경계 밖 건수, `passed` | [D04 시험](tests.md) T-01~T-04 |
| 보조 시연 | `tools/run_escort_patrol_demo.py` · `run_escort_patrol(length_m, person_lane_y_m)` | 길이·사전 지정한 사람 가로 위치 `m` → 나란히 이동·복귀 거리 `m`, 평면 근사 여유 `m`, 오차 `m`, 결과 | [발표 피드백](escort-patrol-feedback.md) P-01; 사람 추적 아님 |
| 예정 | `src/behavior.py` · `EscortFSM.step(event, observation)` | 사건 종류와 관측값(길이 `m`, 위치 `m`, 경과 `s`) → 다음 상태 Q0~Q9, 이동 허용 여부, 오류 사유 | [전이표](behavior.md#전이표) E-01~E-14 |
| 예정 | `src/safety.py` · `inside_path(x_m, y_m, length_m, half_width_m)` | 표지 중심·경로 길이·외형 반폭 `m` → 경계 안 여부 `bool` | [위험](risk.md) H-02, S-01 |
| 예정 | `src/safety.py` · `within_time_budget(state, elapsed_s, route_distance_m)` | 상태·누적 시간 `s`·경로 거리 `m` → 제한 안 여부 `bool` | [동작 설계](behavior.md#상태와-시간-제한), K-09 |

`EscortFSM.step`의 `event`와 `observation`의 필드 이름은 10일차 테스트를 작성하며 위 단위에 맞춰 고정합니다. 표에 없는 센서 융합, 실제 GPS, 모터 속도 명령, 스마트폰·112 연동은 현재 구현 계약에 넣지 않습니다.

## 통합 순서와 실패 위치

1. 장면 길이와 차단 연결을 받아 `pedestrian_network()`와 `plan_route()`를 단위 시험합니다.
2. 전이표 E-01~E-14와 경계·시간 검사 시험을 먼저 작성합니다.
3. 상태 기계가 경로·장면·가상 위치 결과를 순서대로 받도록 기존 `run_demo()`의 흐름에 연결합니다.
4. 500 m·2,000 m × 정상·차단의 네 시연과 경로 없음, 잘못된 입력, 장면 로드 실패를 구분해 기록합니다.

모듈 간 전달은 **지점 좌표 `m`, 시간 `s`, 차단 연결의 지점 이름 쌍**으로 고정합니다. 오류가 나면 경로 계산, 상태 전이, MuJoCo 로드, 경계 판정 중 어느 단계인지 먼저 기록합니다. [시험 목록 v2](tests.md#9일차-시험-목록-v2)와 [상세 WBS](wbs.md)가 이후 구현 기준입니다.
