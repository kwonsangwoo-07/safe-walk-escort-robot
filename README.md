# 야간 보행자 동행 로봇

## 프로젝트 목표
일몰 무렵부터 일출 전까지, 어둡거나 인적이 드문 지정 보행 구간을 순찰하며 요청한 보행자와 동행하는 로봇을 설계합니다.

## 이용 상황
지하철역, 버스정류장 또는 큰 대로에서 주거 구간으로 이동하는 야간 보행자를 대상으로 합니다. 집이 순찰 경로 안에 있으면 집 앞까지, 경로 밖에 있으면 지정된 종료 지점까지 동행합니다.

## 전체 서비스 구상
- 지정 보행 구간 왕복 순찰
- 스마트폰 또는 구간 내 호출 버튼을 통한 동행 요청
- 보행자와 동행하며 통행을 방해하지 않도록 이동
- 비상 버튼 작동 시 112와 운영 상황실에 동시에 긴급 신호 전달

## 현재 개발 범위
이번 단계는 **보행 경로 탐색, 통행 불가 연결 회피, MuJoCo 가상 위치 확인과 목표 지점 도착**입니다. 스마트폰·호출 버튼·112·상황실 연동은 후속 단계입니다. [개발 범위와 완료 기준](docs/development-scope.md)에 이번 단계와 전체 로봇의 완료 기준을 구분했습니다.

## 현재 작업물

- [1일차 D02 팀 차터](docs/charter.md): 1인 수행의 목표·범위·플랫폼과 작업 방식
- [D01 문제 정의서](docs/problem.md): 대표 사용자, 현재 귀가 흐름, 불편의 숫자와 근거, 로봇이 맡는 단계
- [D03 요구사항 명세](docs/requirements.md): 요구사항 계층, 수치 목표, 우선순위, 판정 방법
- [4일차 D06·D08 시스템 구조와 안전 개념](docs/architecture.md): 현재 데이터 흐름·인터페이스·검증 경계
- [5일차 D05 계획과 위험 목록](docs/plan.md): 일차별 산출물과 위험·대응, [D04 시험·추적표](docs/tests.md)
- [개발 범위와 완료 기준](docs/development-scope.md): 이번 단계의 합격 조건과 단계별 확인 방법
- [03 Design 초안](docs/design.md): 시스템 구조, 장면 구성, 안전 개념
- [5일차 기능 분해서](docs/functions.md): F-01~F-08의 역할, 정상·차단·경로 없음 흐름, 요구사항과 코드 연결
- [5일차 개념 설계서](docs/concept.md): 이동 형태 후보 비교와 임시 4바퀴형 장면 선택 근거
- [개발 환경 명세](docs/env.md): 확인된 버전, 설치·시험 명령, 오류 확인 순서
- [산출물 목록](docs/register.md): 문서·장면·시험의 작성 상태와 남은 항목
- [5일차 작업 및 실행 확인 기록](docs/day5-verification.md): 네 시나리오 결과와 해석 범위
- [6일차 기구 설계서](docs/mechanism.md): 바퀴 관절·치수·회전 범위 계산과 MuJoCo 확인 그림
- [D07 장면 구성 갱신](docs/scene.md): 기존 경로 장면 v0와 기구 모델 v1의 차이
- [6일차 실행 결과](docs/day6-verification.md): 기구 모델의 치수·회전 여유와 실제 MuJoCo 그림
- [1~7일차 프로젝트 진행 요약](docs/presentation-notes.md): 단계별 그림, 핵심 결과와 검증 범위
- [7일차 구동·전기 설계](docs/drive.md), [센서 설계](docs/sensors.md), [BOM](docs/bom.md)
- [7일차 설계 확인 기록](docs/day7-verification.md): 바퀴 토크·전력 예산과 거리 센서 높이 시험

- [8일차 동작 설계](docs/behavior.md): 상태·전이·시간 제한·실패 복구, [위험성 평가](docs/risk.md): 안전 위험과 D05 위험 갱신

- [9일차 소프트웨어 구조](docs/software.md): 함수·입출력·단위, [시험 목록](docs/tests.md), [상세 WBS와 개발 기준](docs/wbs.md)

- [발표 피드백 확인 시연](docs/escort-patrol-feedback.md): 사람 옆 이동·로봇 복귀·어두운 장면의 거리 광선 비교와 MuJoCo 그림
- [기구·센서 모델 v2](models/escort_wheeled_v2.xml): 이상적 바퀴 토크 제한과 센서 위치를 표현한 별도 모델
- [기구 모델 v1](models/escort_wheeled_v1.xml), [기구 확인 코드](tools/check_mechanism.py), [기구 확인 시험](tests/test_mechanism.py)
- [MuJoCo 500m 장면](scenes/safe_walk_500m.xml), [2km 장면](scenes/safe_walk_2000m.xml): 첫 배치 장면 v0
- [판정 코드](src/judge.py)와 [판정 테스트](tests/test_judge.py)
- [경로 탐색](src/navigation.py), [MuJoCo 이동 시연](tools/run_navigation_demo.py), [핵심 기능 테스트](tests/test_navigation.py)
- [로봇 형태 비교](docs/robot-form-options.md): 바퀴형·사족형·이족형 구상 이미지와 선택 기준

## 실행

```powershell
uv sync --group dev
uv run pytest -q tests
uv run python tools/build_scenes.py
uv run pytest -q tests/test_navigation.py
uv run python tools/run_navigation_demo.py --length 500
uv run python tools/run_navigation_demo.py --length 500 --blocked
uv run python tools/run_navigation_demo.py --length 2000
uv run python tools/run_navigation_demo.py --length 2000 --blocked
uv run python tools/check_mechanism.py --render
uv run python tools/check_drive.py --graph
uv run python tools/check_sensors.py --render
uv run python -m mujoco.viewer --mjcf=scenes/safe_walk_500m.xml
```

2km 장면을 보려면 마지막 명령의 파일명을 `safe_walk_2000m.xml`로 바꿉니다. `--blocked`는 통행 불가 연결을 미리 알려주는 시험 조건입니다. 시연 결과의 `passed`는 경로·위치·도착의 **1차 시뮬레이션 판정**이며 실제 GPS, 장애물 자동 감지, 바퀴 구동, 충돌 안전을 입증하지 않습니다. 로봇 형태는 아직 미정이며 XML의 4바퀴는 임시 외형입니다.
