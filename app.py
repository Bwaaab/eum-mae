import streamlit as st
from models import Food
from modules import menu_list, draw_engine, effects, result_view

# 중앙 데이터 저장소 최초 초기화 (세션 유지)
if "registry" not in st.session_state:
    st.session_state.registry = menu_list.load_default_foods()
if "selected" not in st.session_state:
    st.session_state.selected = None
if "redraw_requested" not in st.session_state:
    st.session_state.redraw_requested = False

effects.apply_background()

col_title, col_add = st.columns([4, 1], vertical_alignment="bottom")
with col_title:
    st.markdown("<h1 style='font-size: 3.2rem; margin: 0;'>🐮 음메</h1>", unsafe_allow_html=True)
with col_add:
    menu_list.render_add_entry(st.session_state.registry)

# 메뉴 목록을 출력할 스크롤 박스 및 메뉴 목록 UI 표시
# 선택된 ID 수집
with st.container(height=450):
    selected_ids = menu_list.render_menu(list(st.session_state.registry.values()))

st.caption(f"선택한 메뉴 {len(selected_ids)}개")

# [뽑기] 버튼 중앙 하단 배치
st.markdown(
    "<style>"
    ".st-key-draw-menu-btn button { min-height: 3.5rem !important; }"
    ".st-key-draw-menu-btn button p { font-size: 1.2rem !important; }"
    "</style>",
    unsafe_allow_html=True,
)
_, col_btn, _ = st.columns([1, 2, 1])
with col_btn:
    clicked = st.button("🎲 오늘의 메뉴 뽑기!", key="draw-menu-btn", disabled=(len(selected_ids) == 0), use_container_width=True)

result_area = st.empty()

# [뽑기] 버튼 클릭 시 동작 시퀀스
if clicked or st.session_state.redraw_requested:
    st.session_state.redraw_requested = False
    
    if any(food_id not in st.session_state.registry for food_id in selected_ids):
        st.error("등록되지 않은 메뉴가 포함되어 있습니다. 메뉴 목록을 다시 확인해주세요.")
    else:
        # 세션 초기화
        st.session_state.selected = None

        # 순수 추첨
        selected_id = draw_engine.draw(selected_ids)
        selected_food = st.session_state.registry[selected_id]
    
        # 연출 재생
        effects.play()
    
        # 당첨 결과 세션에 보관 (이후 다운로드 클릭 시에도 결과 유지)
        st.session_state.selected = selected_food

# 재뽑기 요청
def _request_redraw() -> None:
    st.session_state.selected = None
    st.session_state.redraw_requested = True

# 결과 출력 (세션에 당첨 데이터가 있으면 항상 표시)
if st.session_state.selected is not None:
    with result_area.container():
        result_view.render_result(st.session_state.selected, on_redraw=_request_redraw)