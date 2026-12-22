# 프로젝트 산출물 목록

수행 형태: **1인 프로젝트**. 상태 기준: **작성**은 파일이 존재한다는 뜻이며 지도 교사의 검토·승인을 의미하지 않습니다. 피드백을 받고 반영한 뒤 상태를 변경합니다. 저장소에 파일이 없는 항목은 **저장소 미등록**으로 표시합니다.

| ID | 산출물 | 저장소 위치 | 단계 | 상태 | 이번 범위와의 관계 |
| --- | --- | --- | --- | --- | --- |
| D01 | 문제 정의서 | [problem.md](problem.md) | 01 Discovery | 작성·검토 대기 | 전체 서비스의 문제와 대표 상황 |
| D02 | 팀 차터 | [charter.md](charter.md) | 01 Discovery | 1인 수행 초안·검토 대기 | 목표·범위·플랫폼과 1인 담당 |
| D03 | 요구사항 명세 | [requirements.md](requirements.md) | 02 Requirements | v0.4·검토 대기 | Must R-01~R-03 유지, 피드백 보조 시연은 Should |
| D04 | 테스트 시나리오·요구사항 추적표 | [tests.md](tests.md), [자동 시험](../tests/test_navigation.py) | 02 Requirements / 9일차 갱신 | v0.3·검토 대기 | 기존 T-01~T-04, 전이 시험 계획, 보조 시연 P-01·P-02 |
| D05 | 일정·담당·위험 목록 | [plan.md](plan.md), [상세 WBS](wbs.md) | 02 Requirements / 8·9일차 갱신 | v0.4·검토 대기 | 1인 담당, K-01~K-10, 후속 작업 순서 |
| D06 | 시스템 구조·정보 흐름 | [architecture.md](architecture.md), [소프트웨어 구조](software.md), [설계 상세](design.md) | 03 Design | 9일차 갱신·검토 대기 | 현재와 예정 모듈·입출력·단위 구분 |
| D07 | MuJoCo 장면 구성표 | [scene.md](scene.md), [500 m XML](../scenes/safe_walk_500m.xml), [2,000 m XML](../scenes/safe_walk_2000m.xml), [기구 v2 XML](../models/escort_wheeled_v2.xml) | 03 Design | 7일차 갱신·검토 대기 | 기존 경로 장면 v0, 기구 v1, 구동·센서 v2를 구분 |
| D08 | 안전 개념·위험 평가 | [architecture.md](architecture.md), [위험 평가](risk.md), [설계 상세](design.md) | 03 Design | 피드백 갱신·검토 대기 | H-01~H-07의 현재 검사와 남은 검증 구분 |
| — | 기능 분해서 | [functions.md](functions.md) | 03 Design, 5일차 | 작성·검토 대기 | F-01~F-08, 요구사항·코드·시험 연결 |
| — | 개념 설계서 | [concept.md](concept.md) | 03 Design, 5일차 | 작성·검토 대기 | 1차 임시 바퀴형 외형과 형태 후보 비교 |
| — | 개발 환경 명세 | [env.md](env.md) | 03 Design, 5일차 | 작성·검토 대기 | 설치·실행 버전과 확인 명령 |
| — | 개발 범위·완료 기준 | [development-scope.md](development-scope.md) | 개발 계획 | 작성·검토 대기 | 1차 완료와 전체 로봇 완성 구분 |
| — | 5일차 실행 확인 기록 | [day5-verification.md](day5-verification.md) | 검증 기록 | 실행 확인·검토 대기 | 현재 자동 시험과 네 시나리오 결과 |
| — | 6일차 기구 설계서 | [mechanism.md](mechanism.md) | 03 Design, 6일차 | 작성·검토 대기 | 목표 위치·관절·치수·정적 회전 여유 |
| — | 6일차 기구 모델과 그림 | [기구 v1 XML](../models/escort_wheeled_v1.xml), [사선 보기](images/escort_v1_oblique.png), [위에서 보기](images/escort_v1_top.png) | 03 Design, 6일차 | 모델 로딩·렌더링 확인 | 두 바퀴 관절과 실제 MuJoCo 화면 |
| — | 6일차 모델 확인 결과 | [day6-verification.md](day6-verification.md), [기구 확인 시험](../tests/test_mechanism.py) | 검증 기록 | 40개 자동 시험 통과·검토 대기 | 정적 외곽·회전 여유와 결과 해석 |
| — | 1~7일차 프로젝트 진행 요약 | [presentation-notes.md](presentation-notes.md) | 공유 자료 | 7일차 갱신·검토 대기 | 단계별 변화, 실제 MuJoCo 그림, 핵심 수치와 검증 범위 |
| — | 7일차 구동·전기 설계서 | [drive.md](drive.md) | 03 Design, 7일차 | 작성·검토 대기 | 토크·속도·전력 예산·전원 연결 |
| — | 7일차 센서 설계서 | [sensors.md](sensors.md) | 03 Design, 7일차 | 작성·검토 대기 | 기능별 감지·높이별 광선 비교·가상 위치 |
| — | 7일차 BOM | [bom.md](bom.md) | 03 Design, 7일차 | 사양 목표 초안·검토 대기 | 부품·수량·시뮬레이션 요소·근거 연결 |
| — | 7일차 모델·확인 그림 | [기구 v2 XML](../models/escort_wheeled_v2.xml), [토크 그래프](images/drive_torque_v2.svg), [센서 그림](images/sensor_height_v2.png) | 03 Design, 7일차 | 모델 로딩·그림 확인 | 이상적 토크 상한과 센서 설치점 |
| — | 7일차 실행 확인 기록 | [day7-verification.md](day7-verification.md), [설계 시험](../tests/test_drive_sensors.py) | 검증 기록 | 실행 확인·검토 대기 | 계산값·광선 적중·반례 시험 |
| — | 8일차 동작 설계 | [behavior.md](behavior.md) | 03 Design, 8일차 | 설계 초안·구현 전 | Q0~Q9 상태, E-01~E-14 전이, 시간·복구 |
| — | 8일차 위험성 평가 | [risk.md](risk.md), [계획 갱신](plan.md) | 03 Design, 8일차 | 설계 초안·현장 미검증 | 안전 위험 H-01~H-06, 프로젝트 위험 K-07~K-09 |
| — | 9일차 소프트웨어 구조 | [software.md](software.md) | 03 Design, 9일차 | 설계 초안·검토 대기 | 기존 함수와 10일차 구현 예정 함수 구분 |
| — | 9일차 시험 목록 v2 | [tests.md](tests.md) | 03 Design, 9일차 | 목록 작성·신규 시험 예정 | U·S·I·T·C 수준과 기존/예정 구분 |
| — | 9일차 상세 WBS·개발 기준 | [wbs.md](wbs.md) | 03 Design, 9일차 | 개발 기준 초안·검토 대기 | 10~16일차 1인 작업, 기준 문서 판·변경 절차 |
| — | 발표 피드백 확인 시연 | [설명·결과](escort-patrol-feedback.md), [시연 코드](../tools/run_escort_patrol_demo.py), [자동 시험](../tests/test_escort_patrol_demo.py), [MuJoCo 그림](images/escort_night_side_by_side.png) | 보조 시연 | 500 m·2,000 m 실행 확인 | 사전 지정한 사람 옆 이동·복귀, 어두운 장면의 거리 광선 |

## 5일차 작업 사항

- [D04 시험·추적표](tests.md)에 Must 3개와 안전 조건을 T-01~T-04의 Given/When/Then, 실제 자동 시험에 연결했습니다.
- [D05 계획·위험 목록](plan.md)에 일차별 산출물과 위험·대응을 적었습니다. 모든 작업은 1인 수행이며 별도 달력 마감일은 제공되지 않았습니다.
- 현재 Must 3개를 [기능 분해서](functions.md)의 F-01~F-08에 연결했습니다. 정상·차단·경로 없음의 분기를 구분했습니다.
- [개념 설계서](concept.md)에 4바퀴형·4족형·이족형의 적합성과 위험을 비교했습니다. 1차 장면에는 임시 4바퀴형을 유지하되 실제 제작 형태는 확정하지 않았습니다.
- [개발 환경 명세](env.md)에 로컬에서 확인한 버전과 재현 명령을 기록했습니다.
- 본 목록에서 기존 산출물과 5일차 문서의 작성·검토 상태를 구분했습니다.

## 6일차 산출물

- [기구 설계서](mechanism.md): 목표 위치, 바퀴 관절, 치수와 3 m 보행로에서의 정적 회전 범위를 기록했습니다.
- [기구 모델 v1](../models/escort_wheeled_v1.xml)과 [사선](images/escort_v1_oblique.png)·[위쪽](images/escort_v1_top.png) MuJoCo 그림을 추가했습니다.
- [D07 장면 구성표](scene.md)에 기존 경로 장면과 새 기구 모델의 역할을 구분했습니다.
- [실행 확인 기록](day6-verification.md)에 외곽 0.76 × 0.80 m, 회전 지름 0.994 m, 최소 경계 여유 0.353 m를 기록했습니다. 모두 **가정한 장면의 정적 기하 결과**입니다.

## 7일차 산출물

- [구동·전기 설계서](drive.md): 평지 가정의 바퀴당 설계 목표 0.8769 N·m, 약 80 rpm, 전력 예산 56 W를 계산했습니다.
- [센서 설계서](sensors.md): 센서 높이 0.16 m와 0.08 m에서 시험 상자에 맞은 MuJoCo 광선 수를 비교했습니다.
- [BOM](bom.md): 설계 사양 목표와 수량, 시뮬레이션 요소, 근거 문서를 연결했습니다. 제품·가격은 미선정입니다.
- [토크 그래프](images/drive_torque_v2.svg)와 [거리 센서 MuJoCo 그림](images/sensor_height_v2.png), [모델 v2](../models/escort_wheeled_v2.xml), [실행 확인 기록](day7-verification.md)을 추가했습니다.
- [D07 장면 구성표](scene.md#7일차-v2-관찰용-구성)에 센서 설치점과 관찰 카메라·시험 장애물을 정리했습니다.

## 8일차 산출물

- [동작 설계](behavior.md)에 현재 경로 시연에 대응하는 상태·시간 제한·전이 E-01~E-14·실패 복구를 적었습니다. 시간 감시와 명시적 상태 기계는 구현 전입니다.
- [위험성 평가](risk.md)에 안전 위험 H-01~H-06의 피해·심각도·가능성·설계 대책을 적고, [D05 계획](plan.md)에 K-07~K-09를 추가했습니다.

## 9일차 산출물

- [소프트웨어 구조](software.md)에 현재 함수와 10일차 구현 예정 함수의 입력·출력·단위·근거 문서를 연결했습니다.
- [D04 시험 목록 v2](tests.md#9일차-시험-목록-v2)에 단위·전이·통합·시스템·조건 시험의 완료/예정 상태를 구분했습니다.
- [상세 WBS와 개발 기준](wbs.md)에 10~16일차 작업, 1인 담당, 문서 판과 변경 절차를 기록했습니다.

## 발표 피드백 반영

- [사람 옆 이동·복귀·야간 센서 시연](escort-patrol-feedback.md)에 500 m·2,000 m의 왕복 결과와 MuJoCo 그림을 추가했습니다.
- [요구사항](requirements.md)의 Must 3개는 유지하고 이 시연을 Should로 분리했습니다. [시험 목록](tests.md#발표-피드백에-따른-보조-시연)에 P-01·P-02를 연결했습니다.
- [위험 평가](risk.md)에 사람의 갑작스러운 움직임 H-07과 사전 지정된 동행 결과의 오해 K-10을 기록했습니다.

## 다음 검토 항목

1. 10일차에 [전이·안전 시험](tests.md#9일차-시험-목록-v2)을 먼저 작성하고 [소프트웨어 구조](software.md)의 예정 모듈을 구현합니다.
2. [위험 평가](risk.md)의 사람·차량 충돌, 낮은 장애물, 실제 위치·정지 성능은 현장 및 동적 시험 전까지 미검증으로 유지합니다.
3. 후보 보행 구간의 실제 지형과 지도 교사 피드백을 반영해 [개념 설계](concept.md)와 [개발 기준](wbs.md)을 갱신합니다.
