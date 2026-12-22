# D07 장면 구성 갱신 — v0 경로 장면과 6일차 기구 v1

상태: 검토용 v0.2 · 관련 [6일차 기구 설계](mechanism.md), [기존 D06·D08 설계](design.md)

## 장면 두 종류의 역할

| 장면 | 파일 | 포함 요소 | 확인할 수 있는 것 | 확인할 수 없는 것 |
| --- | --- | --- | --- | --- |
| 경로 장면 v0 | [`safe_walk_500m.xml`](../scenes/safe_walk_500m.xml), [`safe_walk_2000m.xml`](../scenes/safe_walk_2000m.xml) | 폭 3 m 보행로, 임시 mocap 로봇·보행자, 주거지·버튼 표지 | 500 m·2,000 m 경로·위치 시연 | 실제 바퀴 구동·장애물 감지·비상 연동 |
| 기구 장면 v1 | [`escort_wheeled_v1.xml`](../models/escort_wheeled_v1.xml) | 폭 3 m 보행로의 짧은 단면, 본체, 좌·우 바퀴 관절, 단순 지지구 | 외곽 치수와 정적 회전 범위 | 500 m·2,000 m 장거리 실제 주행, 모터 성능·안전 거리 |
| 구동·센서 장면 v2 | [`escort_wheeled_v2.xml`](../models/escort_wheeled_v2.xml) | v1 기구에 좌·우 이상적 토크 제한, 앞쪽 거리 센서 사이트, 가상 위치 센서, 시험 상자 추가 | 7일차 토크 목표와 거리 센서 높이의 설계 확인 | 실제 모터 정격·배터리 시간·센서 반사율·자율 주행 |

기존 v0의 임시 로봇을 v1 모델로 교체하지 않았습니다. 두 장면을 한 기능으로 묶으려면 바퀴 제어, 위치 추종, 동적 안전 확인을 먼저 구현해야 합니다.

## 7일차 v2 관찰용 구성

| 요소 | 모델 이름 | 역할 |
| --- | --- | --- |
| 사선 관찰 카메라 | `oblique` | 로봇 앞쪽의 시험 상자와 센서 설치 위치를 렌더링합니다. |
| 위쪽 관찰 카메라 | `top` | 보행로 경계와 주행선을 렌더링합니다. |
| 앞쪽 거리 센서 설치 위치 | `lidar_front` | 바닥 기준 0.08 m. `mj_ray` 검사에서 181개 광선의 시작점으로 사용합니다. |
| 위치 수신기 설치 후보 | `gnss_mount` | 상단 위치 표시. `virtual_position`은 이 지점의 정확한 MuJoCo 좌표입니다. |
| 시험 장애물 | `test_obstacle` | 높이를 0.05·0.10·0.20 m로 바꾸어 광선 교차를 비교합니다. |
| 붉은·노란 광선 | `low_ray_illustration`, `high_ray_illustration` | 높이 0.08·0.16 m의 설명용 선입니다. 실제 적중 수는 별도 스크립트로 계산합니다. |

![MuJoCo v2에서 로봇과 0.10 m 상자를 사선으로 본 화면](images/sensor_height_v2.png)

구동·전기 계산과 센서 결과는 [구동 설계](drive.md), [센서 설계](sensors.md), [7일차 확인 기록](day7-verification.md)을 참조합니다. v2 카메라는 **관찰·발표용**이며, 이 영상으로 장애물을 자동 판별하지 않습니다.

## 확인 그림

| 기존 경로 장면 v0 | 새 기구 장면 v1 |
| --- | --- |
| ![500 m 보행로 시작 부근의 MuJoCo 렌더](images/scene_v0_500m.png) | ![기구 v1의 MuJoCo 렌더](images/escort_v1_oblique.png) |

기구의 위쪽 시점과 정적 여유 계산은 [기구 설계서](mechanism.md#실제-mujoco-확인-그림)에 있습니다. 세 이미지는 모두 MuJoCo 모델에서 직접 렌더링했습니다.

## 발표 피드백용 동행·복귀 시연

[추가 시연](escort-patrol-feedback.md)은 기존 경로 장면 v0의 `escort_robot`과 `pedestrian` mocap 표지를 함께 움직이고, 보행자 종료 후 로봇만 반대 방향으로 움직입니다. 새 XML 모델을 만들거나 7일차 기구 v2를 장거리 장면에 연결한 것은 아닙니다. [실제 MuJoCo 그림](images/escort_night_side_by_side.png)은 어두운 장면의 옆 배치를 보여줍니다.
