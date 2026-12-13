# 음메 (eum-mae)

오늘 먹을 메뉴를 후보 중에서 하나 뽑는 메뉴 추천 앱입니다.

Streamlit으로 동작합니다. 기본 메뉴를 카테고리별 카드로 보여주고, 고른 후보 중 하나를 무작위로 추첨한 뒤 젖소 연출과 결과 카드로 보여 줍니다.

![음메 실행 화면](assets/gif/demo.gif)

저장소: [Bwaaab/eum-mae](https://github.com/Bwaaab/eum-mae)

## 주요 기능

### 메뉴 고르기

- 한식·중식·일식·양식·디저트 카테고리로 기본 메뉴를 볼 수 있습니다.
- 카드를 눌러 메뉴를 선택하거나 해제합니다. 선택된 카드는 이름 띠가 빨간색입니다.
- 카테고리마다 `전체 선택` / `전체 해제` 버튼이 있고, 목록을 열어 두지 않은 카테고리에서도 바로 쓸 수 있습니다. 전부 선택된 카테고리는 버튼이 빨강 `전체 해제 (N)`으로 바뀝니다.
- 열려 있는 카테고리 탭은 남색으로 표시됩니다.
- 선택한 메뉴 개수와 이름은 왼쪽 패널에서 확인할 수 있습니다.

### 메뉴 추가와 삭제

- 제목 옆 `메뉴 추가`로 이름, 카테고리, 사진(선택)을 넣어 메뉴를 추가할 수 있습니다.
- 카드의 `삭제`로 메뉴를 목록에서 뺄 수 있습니다.

### 뽑기

- `오늘의 메뉴 뽑기!`로 선택한 메뉴 중 하나를 무작위로 뽑습니다.
- 선택한 메뉴가 없으면 뽑기 버튼이 비활성화됩니다.

### 연출과 결과

- 뽑기가 시작되면 롤링·젖소 연출과 효과음이 나옵니다.
- 결과는 어두운 오버레이 모달로 열리고, 당첨 메뉴를 확인한 뒤 `저장하기` 또는 `다시 뽑기`를 할 수 있습니다.
- `다시 뽑기`는 고른 메뉴를 유지한 채 바로 새 추첨과 연출을 이어 갑니다.
- 모달의 `X`나 바깥을 누르면 결과만 닫히고, 선택한 메뉴는 유지됩니다.

## 실행 방법

Python 3.12 이상이 필요합니다.

1. 저장소를 클론한 뒤 프로젝트 루트로 이동합니다.
2. 가상환경을 만들고 활성화합니다.

```bash
python -m venv .venv
```

- Windows (PowerShell): `.venv\Scripts\Activate.ps1`
- Windows (cmd): `.venv\Scripts\activate.bat`
- macOS / Linux: `source .venv/bin/activate`

3. 의존성을 설치하고 앱을 실행합니다.

```bash
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

Windows에서는 프로젝트 루트의 `run.bat`을 실행하면 의존성을 설치한 뒤 같은 명령으로 앱을 띄웁니다. `run.bat`은 가상환경 활성화 없이 현재 Python으로 설치·실행합니다.

의존성은 `streamlit`(1.48 이상, 메뉴 추가 팝업·결과 모달 닫힘)과 `Pillow`(결과 PNG)입니다. `.venv`는 로컬 전용이라 저장소에 올리지 않습니다.

## 사용 순서

1. 카테고리를 고르고 뽑기에 넣을 메뉴 카드를 누릅니다.
2. `오늘의 메뉴 뽑기!`를 누릅니다.
3. 연출이 끝나면 어두운 오버레이 결과 모달에서 메뉴를 확인합니다.
4. 카드를 파일로 남기려면 `저장하기`, 같은 후보로 바로 다시 추첨하려면 `다시 뽑기`를 누릅니다. 모달을 닫으려면 `X`나 바깥을 누릅니다.

## 디렉터리 구조

```text
app.py
models.py
run.bat
requirements.txt
modules/
  menu_list.py
  draw_engine.py
  effects.py
  result_view.py
data/
  default_foods.csv
  images/
assets/
  images/
  gif/
docs/
tests/
```

## 구현 현황

| 영역 | 파일 | 현재 동작 | 대표 작업 |
| --- | --- | --- | --- |
| 공통 구조 | `app.py`, `models.py` | 세션의 메뉴 저장소와 당첨 결과를 유지하고, 배경·제목 옆 메뉴 추가·뽑기 버튼·결과 영역을 배치하며, 다시 뽑기 재추첨을 처리 | 아키텍처 (#14), 빈 선택 방지 (#15), 미등록 id 검사 (#34), 버튼 배치 (#102), 배경 적용 호출 (#106), 다시 뽑기 즉시 재추첨 (#121), 메뉴 추가 버튼 위치 (#126) |
| 리스트 | `modules/menu_list.py` | CSV 로드, 카테고리 카드, 선택 유지, 팝업 추가, 삭제, 탭·전체 선택 색 표시 | 메뉴 목록 (#11 계열), 추가 팝업 (#93), 선택 개수 표시 (#88), 탭·전체 선택 색 (#123) |
| 뽑기 | `modules/draw_engine.py` | 선택된 id에서 `random.choice` | 뽑기 모듈 |
| 이펙트 | `modules/effects.py` | 뽑기 롤링, 젖소 입 벌림, 카드 글로우, 컨페티, 효과음, 전체 화면 배경 | 폭죽 (#17), 글로우 (#18), 젖소 (#71), 3D 카드 등장 (#86), 배경 (#101), 효과음 (#113), 축하 연출 중복 방지 (#117) |
| 결과 | `modules/result_view.py` | 어두운 오버레이 결과 모달, PNG 저장, 다시 뽑기 버튼(재추첨은 app.py 콜백) | 결과 카드 (#23), 다시 뽑기 (#24), 결과 화면 정리 (#109), 다시 뽑기 콜백 (#121), 결과 모달 (#115) |

## 팀

| 이름 | 역할 | GitHub | 담당 |
| --- | --- | --- | --- |
| 석혜인 | 팀장 | [@bwaaab](https://github.com/bwaaab) | 이펙트 |
| 장산 | 개발 리드 | [@BanIru2](https://github.com/BanIru2) | 뽑기, 공통 (`app.py`, `models.py`) |
| 이규민 | 리뷰·품질 | [@schere02](https://github.com/schere02) | 리스트 |
| 김가연 | 문서 | [@yabi1](https://github.com/yabi1) | 결과 화면 |

## 기여

작업 순서, 브랜치 이름, 이슈·PR 형식은 [CONTRIBUTING.md](CONTRIBUTING.md)를 따릅니다.

- [팀 약속](docs/team-agreement.md)
- [코드 품질 유지](docs/maintaining_code_quality.md)
- [CI 파이프라인](docs/ci-pipeline.md)
- [개발 설계](<docs/음메 개발 설계/음메 개발 설계.md>)
- [행동 수칙](CODE_OF_CONDUCT.md)

## 라이선스

[MIT License](LICENSE)
