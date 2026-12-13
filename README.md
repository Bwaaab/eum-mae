# 음메 (eum-mae)

오늘 먹을 메뉴를 후보 중에서 하나 뽑는 메뉴 추천 앱입니다.

Streamlit으로 동작합니다. 기본 메뉴를 카테고리별 카드로 보여주고, 고른 후보 중 하나를 무작위로 추첨한 뒤 젖소 연출과 결과 카드로 보여 줍니다.

![음메 실행 화면](assets/gif/demo.gif)

저장소: [Bwaaab/eum-mae](https://github.com/Bwaaab/eum-mae)

## 주요 기능

### 메뉴 고르기

- `data/default_foods.csv`의 기본 메뉴 125개를 불러옵니다. 한식·중식·일식·양식 각 30개, 디저트 5개입니다.
- 카테고리 탭으로 목록을 바꿉니다. 열려 있는 탭은 남색으로 표시하고, 라벨에 대괄호를 붙이지 않습니다.
- 메뉴는 사진과 이름이 붙은 4열 카드로 나옵니다. 카드를 누르면 선택과 해제가 바뀌고, 선택된 카드는 이름 띠가 빨간색입니다.
- 보고 있는 카테고리만 전체 선택하거나 전체 해제할 수 있습니다. 전부 선택되면 버튼이 빨강 `전체 해제 (N)`으로 바뀝니다. 다른 카테고리에서 고른 항목은 유지됩니다.
- 뽑기 버튼 위 문구에는 선택한 메뉴 개수만 나오고, 왼쪽 고정 패널에는 개수와 메뉴 이름이 함께 표시됩니다.

### 메뉴 추가와 삭제

- 제목 `음메` 오른쪽의 `메뉴 추가`를 누르면 팝업에서 이름, 카테고리, 사진을 입력합니다. 버튼은 메뉴 목록 스크롤 박스 바깥에 있어서 목록을 내려도 그대로 보입니다. 사진은 png, jpg, jpeg이며 생략할 수 있습니다.
- 이름이 비어 있거나 같은 이름이 이미 있으면 추가하지 않습니다. 사진이 없으면 `data/images/default.png`를 씁니다.
- 추가 메뉴의 id는 uuid입니다. 카드의 `삭제`로 목록에서 뺄 수 있습니다.
- 추가, 삭제, 선택은 브라우저 세션에만 남습니다. 브라우저를 새로고침하거나 세션이 끝나면 CSV 기본 목록으로 다시 시작합니다. 화면 버튼을 눌러 스크립트가 다시 실행될 때는 세션이 유지됩니다. 업로드한 사진 파일은 `data/images/`에 복사됩니다.

### 뽑기

- 선택한 메뉴가 없으면 `오늘의 메뉴 뽑기!` 버튼이 비활성화됩니다.
- 버튼을 누르면 선택된 id 가운데 하나를 같은 확률로 고릅니다.
- 선택 목록에 등록되지 않은 id가 있으면 추첨하지 않고 안내 문구를 보여 줍니다.

### 연출과 결과

- 화면 전체에 파스텔 초원 배경 이미지(`assets/images/background.jpg`)가 깔립니다.
- 뽑기가 시작되면 효과음과 함께 음식 이모지가 빠르게 바뀌는 롤링 연출이 나온 뒤, 젖소가 입을 벌리는 연출이 재생됩니다.
- 결과는 `@st.dialog` 모달로 열립니다. 어두운 반투명 오버레이 위에 입을 벌린 젖소, 음식 사진·이름·카테고리가 있는 글로우 카드, `저장하기`·`다시 뽑기`가 한 화면에 나옵니다.
- 축하 폭죽과 팡파레 효과음이 함께 재생되며, 뽑은 직후 한 번만 나옵니다. `저장하기` 같은 다른 버튼을 눌러 화면이 다시 실행될 때는 반복되지 않습니다.
- `저장하기`는 당첨 메뉴가 적힌 PNG(`result_menu.png`)를 받습니다.
- `다시 뽑기`를 누르면 고른 메뉴 목록은 그대로 두고, 상단 뽑기 버튼을 다시 누르지 않아도 바로 새 추첨과 연출이 이어집니다.
- 모달의 `X`나 어두운 바깥을 누르면 결과만 닫히고, 고른 메뉴 목록은 유지됩니다.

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

## 프로젝트 구조

```text
app.py                      화면 흐름과 세션 상태
models.py                   Food 데이터 규격
run.bat                     Windows 실행 스크립트
requirements.txt
modules/
  menu_list.py              기본 메뉴 로드, 선택, 추가, 삭제
  draw_engine.py            후보 id 중 하나 추첨
  effects.py                롤링, 젖소, 글로우, 폭죽, 효과음, 배경
  result_view.py            결과 모달, PNG 저장, 다시 뽑기
data/
  default_foods.csv         기본 메뉴
  images/                   음식 사진, default.png
assets/images/              젖소 캐릭터, 배경 이미지 등 연출 이미지
assets/gif/                 README 시연 GIF
tests/test_effects_ui.py    이펙트 단독 확인 화면
docs/                       설계, 회의록, 팀 약속, CI
```

추첨 순서는 `app.py`가 맡습니다. `app.py`는 먼저 `effects.apply_background()`로 배경을 적용하고, 제목 옆에서 `menu_list.render_add_entry()`로 메뉴 추가 버튼을 그립니다. 메뉴 목록이 선택한 id를 돌려주고, 뽑기 모듈이 그중에서 id 하나를 고른 뒤 `effects.play()`로 효과음·롤링·젖소 연출을 재생합니다. 이때 `play()`는 축하 연출을 한 번만 하도록 표시를 남깁니다. 결과 화면은 `result_view`가 `@st.dialog` 모달로 그리고, 젖소 유지·글로우는 `result_view`가 `effects`를 직접 호출합니다. 폭죽과 팡파레는 `result_view`가 `effects.show_celebration_effect()`를 호출할 때 그 표시를 확인해 한 번만 재생합니다. `다시 뽑기`는 `result_view`가 버튼만 그리고, 재추첨 흐름은 `app.py`에 넘긴 콜백이 처리합니다. 모달을 닫으면(`on_dismiss`) 결과 세션만 비웁니다.

`Food`는 `id`, `name`, `image_path`만 가집니다. 카테고리는 CSV와 세션의 분류표로만 다루고 `Food` 필드에는 넣지 않습니다. 음식 사진이 없거나 열리지 않으면 기본 이미지를 보여 줍니다.

## 구현 현황

| 영역 | 파일 | 현재 동작 | 대표 작업 |
| --- | --- | --- | --- |
| 공통 구조 | `app.py`, `models.py` | 세션의 메뉴 저장소와 당첨 결과를 유지하고, 배경·제목 옆 메뉴 추가·뽑기 버튼·결과 영역을 배치하며, 다시 뽑기 재추첨을 처리 | 아키텍처 (#14), 빈 선택 방지 (#15), 미등록 id 검사 (#34), 버튼 배치 (#102), 배경 적용 호출 (#106), 다시 뽑기 즉시 재추첨 (#121), 메뉴 추가 버튼 위치 (#126) |
| 리스트 | `modules/menu_list.py` | CSV 로드, 카테고리 카드, 선택 유지, 팝업 추가, 삭제, 탭·전체 선택 색 표시 | 메뉴 목록 (#11 계열), 추가 팝업 (#93), 선택 개수 표시 (#88), 탭·전체 선택 색 (#123) |
| 뽑기 | `modules/draw_engine.py` | 선택된 id에서 `random.choice` | 뽑기 모듈 |
| 이펙트 | `modules/effects.py` | 뽑기 롤링, 젖소 입 벌림, 카드 글로우, 컨페티, 효과음, 전체 화면 배경 | 폭죽 (#17), 글로우 (#18), 젖소 (#71), 3D 카드 등장 (#86), 배경 (#101), 효과음 (#113), 축하 연출 중복 방지 (#117) |
| 결과 | `modules/result_view.py` | 어두운 오버레이 결과 모달, PNG 저장, 다시 뽑기 버튼(재추첨은 app.py 콜백) | 결과 카드 (#23), 다시 뽑기 (#24), 결과 화면 정리 (#109), 다시 뽑기 콜백 (#121), 결과 모달 (#115) |

이펙트만 따로 보려면 다음을 실행합니다.

```bash
python -m streamlit run tests/test_effects_ui.py
```

효과음 종류(`draw`, `roulette`, `moo`, `fanfare`, `chime`)와 볼륨, 전체 화면 배경(`apply_background()`)도 이 테스트 화면에서 따로 확인할 수 있습니다.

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
