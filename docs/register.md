# 프로젝트 산출물 목록

상태 기준: **작성**은 파일이 존재한다는 뜻이며 팀 검토·승인을 의미하지 않습니다. 실제 팀 검토를 마친 뒤 상태를 변경합니다. 저장소에 파일이 없는 항목은 **저장소 미등록**으로 표시합니다.

| ID | 산출물 | 저장소 위치 | 단계 | 상태 | 이번 범위와의 관계 |
| --- | --- | --- | --- | --- | --- |
| D01 | 문제 정의서 | [problem.md](problem.md) | 01 Discovery | 작성·검토 대기 | 전체 서비스의 문제와 대표 상황 |
| D02 | 팀 차터 | — | 01 Discovery | 저장소 미등록 | 팀 운영 문서 확인 필요 |
| D03 | 요구사항 명세 | [requirements.md](requirements.md) | 02 Requirements | 작성·검토 대기 | 1차 Must R-01~R-03과 안전 조건 |
| D04 | 테스트 시나리오·요구사항 추적표 | — | 02 Requirements | 별도 문서 미작성 | 현재 시험은 [test_navigation.py](../tests/test_navigation.py)에 존재 |
| D05 | 일정·작업 분담·위험 목록 | — | 02 Requirements | 저장소 미등록 | 팀 계획 확인 필요 |
| D06 | 시스템 구조·정보 흐름 | [design.md](design.md) | 03 Design | 초안 | 1차 흐름과 후속 서비스 구상을 구분 |
| D07 | MuJoCo 장면 구성표 | [scene.md](scene.md), [500 m XML](../scenes/safe_walk_500m.xml), [2,000 m XML](../scenes/safe_walk_2000m.xml) | 03 Design | 6일차 갱신·팀 검토 대기 | 기존 경로 장면 v0와 기구 v1을 구분 |
| D08 | 안전 개념 | [design.md](design.md) | 03 Design | 초안 | 경계 이탈만 현재 확인, 충돌은 후속 검증 |
| — | 기능 분해서 | [functions.md](functions.md) | 03 Design, 5일차 | 작성·검토 대기 | F-01~F-08, 요구사항·코드·시험 연결 |
| — | 개념 설계서 | [concept.md](concept.md) | 03 Design, 5일차 | 작성·검토 대기 | 1차 임시 바퀴형 외형과 형태 후보 비교 |
| — | 개발 환경 명세 | [env.md](env.md) | 03 Design, 5일차 | 작성·검토 대기 | 설치·실행 버전과 확인 명령 |
| — | 개발 범위·완료 기준 | [development-scope.md](development-scope.md) | 개발 계획 | 작성·검토 대기 | 1차 완료와 전체 로봇 완성 구분 |
| — | 5일차 실행 확인 기록 | [day5-verification.md](day5-verification.md) | 검증 기록 | 실행 확인·팀 검토 대기 | 현재 자동 시험과 네 시나리오 결과 |
| — | 6일차 기구 설계서 | [mechanism.md](mechanism.md) | 03 Design, 6일차 | 작성·팀 검토 대기 | 목표 위치·관절·치수·정적 회전 여유 |
| — | 6일차 기구 모델과 그림 | [기구 v1 XML](../models/escort_wheeled_v1.xml), [사선 보기](images/escort_v1_oblique.png), [위에서 보기](images/escort_v1_top.png) | 03 Design, 6일차 | 모델 로딩·렌더링 확인 | 두 바퀴 관절과 실제 MuJoCo 화면 |
| — | 6일차 모델 확인 결과 | [day6-verification.md](day6-verification.md), [기구 확인 시험](../tests/test_mechanism.py) | 검증 기록 | 40개 자동 시험 통과·팀 검토 대기 | 정적 외곽·회전 여유와 결과 해석 |
| — | 4→5→6일차 발표 메모 | [presentation-notes.md](presentation-notes.md) | 발표 준비 | 작성·팀 검토 대기 | 단계별 변화, 실제 MuJoCo 그림, 설명 문안 |
| — | 7일차 구동·전기 설계서 | [drive.md](drive.md) | 03 Design, 7일차 | 작성·팀 검토 대기 | 토크·속도·전력 예산·전원 연결 |
| — | 7일차 센서 설계서 | [sensors.md](sensors.md) | 03 Design, 7일차 | 작성·팀 검토 대기 | 기능별 감지·높이별 광선 비교·가상 위치 |
| — | 7일차 BOM | [bom.md](bom.md) | 03 Design, 7일차 | 사양 목표 초안·팀 검토 대기 | 부품·수량·시뮬레이션 요소·근거 연결 |
| — | 7일차 모델·확인 그림 | [기구 v2 XML](../models/escort_wheeled_v2.xml), [토크 그래프](images/drive_torque_v2.svg), [센서 그림](images/sensor_height_v2.png) | 03 Design, 7일차 | 모델 로딩·그림 확인 | 이상적 토크 상한과 센서 설치점 |
| — | 7일차 실행 확인 기록 | [day7-verification.md](day7-verification.md), [설계 시험](../tests/test_drive_sensors.py) | 검증 기록 | 실행 확인·팀 검토 대기 | 계산값·광선 적중·반례 시험 |

## 5일차 반영 내역

- 현재 Must 3개를 [기능 분해서](functions.md)의 F-01~F-08에 연결했습니다. 정상·차단·경로 없음의 분기를 구분했습니다.
- [개념 설계서](concept.md)에 4바퀴형·4족형·이족형의 적합성과 위험을 비교했습니다. 1차 장면에는 임시 4바퀴형을 유지하되 실제 제작 형태는 확정하지 않았습니다.
- [개발 환경 명세](env.md)에 로컬에서 확인한 버전과 재현 명령을 기록했습니다.
- 본 목록에서 기존 산출물과 5일차 문서의 상태를 구분했습니다. 미등록 문서를 작성된 것으로 표시하지 않았습니다.

## 다음 검토 항목

1. 팀이 D02 팀 차터와 D05 계획 문서를 저장소에 등록할지 결정합니다.
2. D04 추적표를 작성한다면 R-01~R-03, S-01~S-02를 시험 T-01~T-04와 연결합니다.
3. 후보 보행 구간의 실제 지형을 조사한 뒤 [개념 설계서](concept.md)의 로봇 형태 결정을 다시 검토합니다.
