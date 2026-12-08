# 5일차 개발 환경 명세

상태: 팀 검토용 v0.1 · 확인 환경: Windows, PowerShell · 저장소: [safe-walk-escort-robot](https://github.com/kwonsangwoo-07/safe-walk-escort-robot)

## 기준 파일과 확인된 로컬 환경

| 항목 | 프로젝트 기준 | 이번 작업에서 확인한 로컬 값 |
| --- | --- | --- |
| 운영 체제·셸 | Windows, PowerShell 명령 예시 | Windows, PowerShell |
| Python | `pyproject.toml`에서 **3.11 이상** | **3.12.16** (2026-12-08 재구성 후 확인) |
| 의존성 관리 | `uv`, `pyproject.toml`, `uv.lock` | `uv` **0.12.10** |
| MuJoCo | `mujoco>=3.17,<4` | **3.17.0** |
| pytest | 개발 의존성 `pytest>=8,<10` | **9.2.0** |
| NumPy | MuJoCo의 설치 의존성 | **2.5.5** |
| 장면 형식 | MJCF, 확장자 `.xml` | `scenes/safe_walk_500m.xml`, `scenes/safe_walk_2000m.xml` |
| 형상 관리 | GitHub의 `main` 브랜치 | Git 저장소로 관리 |

오른쪽 버전은 **이 컴퓨터에서 확인한 값**입니다. 모든 팀원의 컴퓨터가 같다는 뜻은 아닙니다. `uv.lock`을 기준으로 의존성을 설치하고, 실행 전에 로컬 버전을 출력해 기록합니다.

## 파일의 역할

| 경로 | 역할 |
| --- | --- |
| `tools/build_scenes.py` | 대표 거리 두 조건의 MuJoCo XML 생성 |
| `scenes/` | 보행로·임시 로봇·보행자 표지 배치 |
| `src/navigation.py` | 보행 연결 지도와 최단 경로 탐색 |
| `tools/run_navigation_demo.py` | 차단 시나리오 설정, mocap 이동, 가상 위치 읽기, JSON 결과 출력 |
| `tests/test_navigation.py` | 현재 Must 기능의 정상·차단·경로 없음·통합 시험 |
| `models/escort_wheeled_v1.xml` | 6일차 바퀴 관절과 본체 치수 모델 |
| `tools/check_mechanism.py`, `tests/test_mechanism.py` | MuJoCo 기하 계산·렌더링과 정적 회전 여유 시험 |
| `models/escort_wheeled_v2.xml` | 7일차 이상적 바퀴 토크 제한·거리 센서 사이트·가상 위치 센서 모델 |
| `tools/check_drive.py`, `tools/check_sensors.py` | 구동·전력 가정 계산과 MuJoCo 광선 교차 확인 |
| `tests/test_drive_sensors.py` | 7일차 설계 조건과 일부러 실패시킨 반례의 자동 시험 |
| `src/judge.py`, `tests/test_judge.py` | 이전 요구사항 초안의 기록 판정 예제. 현재 Must 합격 건수와 분리 |

## 설치와 단계별 확인

저장소 최상위 폴더에서 실행합니다. `uv`가 설치되어 있어야 합니다.

```powershell
uv sync --locked --group dev
uv run --locked python -c "import sys, mujoco, pytest; print(sys.version.split()[0], mujoco.__version__, pytest.__version__)"
uv run --locked python tools/build_scenes.py
uv run --locked pytest -q tests/test_navigation.py
uv run --locked python tools/run_navigation_demo.py --length 500
uv run --locked python tools/run_navigation_demo.py --length 500 --blocked
uv run --locked python tools/run_navigation_demo.py --length 2000
uv run --locked python tools/run_navigation_demo.py --length 2000 --blocked
```

시험 결과를 먼저 확인하고, 그래픽 창이 가능한 환경에서만 다음 명령으로 장면을 엽니다.

```powershell
uv run --locked python -m mujoco.viewer --mjcf=scenes/safe_walk_500m.xml
```

현재 자동 시험은 장면 로딩과 좌표 기반 시연을 확인합니다. 뷰어에서 움직이는 바퀴 구동 로봇을 확인하는 시험이 아니며, 그래픽 화면을 보지 않았다는 사실을 기능 검증 결과와 혼동하지 않습니다.

## 문제 발생 시 확인 순서

1. `uv sync --locked --group dev`가 실패하면 `uv` 설치 상태와 Python 버전을 확인합니다.
2. XML 로딩에 실패하면 `tools/build_scenes.py`와 `scenes/` 파일을 확인합니다.
3. 경로 단위 시험에 실패하면 `src/navigation.py`의 연결·차단 입력을 확인합니다.
4. 통합 시험에 실패하면 `tools/run_navigation_demo.py`의 MuJoCo 좌표 읽기와 결과 판정을 확인합니다.

실제 GPS 수신기, ROS 2, 스마트폰 앱, 신고 시스템은 현재 설치·실행 환경에 포함되지 않습니다.
