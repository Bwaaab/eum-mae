import base64
import io
import os
from pathlib import Path
import streamlit as st
from PIL import Image, ImageDraw, ImageFont
from models import Food
from modules import effects

DEFAULT_IMAGE_PATH = "data/images/default.png"


def _get_food_category(selected_food: Food) -> str:
    """세션 상태의 food_categories 맵에서 음식 ID 기준으로 카테고리 조회"""
    food_id = getattr(selected_food, "id", None)
    if food_id is None:
        return ""
    return st.session_state.get("food_categories", {}).get(food_id, "") or ""


def _load_food_image_b64(image_path: str) -> str:
    """음식 대표 이미지를 Base64 data URI로 변환 (파일 누락 시 기본 이미지 폴백)"""
    target_path = Path(image_path) if image_path else Path(DEFAULT_IMAGE_PATH)
    if not target_path.exists():
        target_path = Path(DEFAULT_IMAGE_PATH)
    if not target_path.exists():
        return ""

    raw_bytes = target_path.read_bytes()
    encoded = base64.b64encode(raw_bytes).decode("ascii")
    ext = target_path.suffix.lower().lstrip(".") or "png"
    mime = "jpeg" if ext in {"jpg", "jpeg"} else ext
    return f"data:image/{mime};base64,{encoded}"


def _load_korean_font(size: int) -> ImageFont.FreeTypeFont | ImageFont.ImageFont:
    """Windows/Linux/Cloud 환경에서 한글 깨짐을 방지하기 위한 폰트 로더"""
    font_candidates = [
        "C:/Windows/Fonts/malgunbd.ttf",
        "C:/Windows/Fonts/malgun.ttf",
        "/usr/share/fonts/truetype/nanum/NanumGothicBold.ttf",
        "/usr/share/fonts/truetype/nanum/NanumGothic.ttf",
    ]
    for path in font_candidates:
        if os.path.exists(path):
            return ImageFont.truetype(path, size=size)
    return ImageFont.load_default()


def _create_result_card_image(selected_food: Food) -> bytes:
    """당첨 메뉴 정보가 담긴 PNG 결과 카드 이미지 바이트 생성"""
    food_name = getattr(selected_food, "name", str(selected_food))
    category = _get_food_category(selected_food)

    width, height = 720, 420
    img = Image.new("RGB", (width, height), color=(255, 251, 242))
    draw = ImageDraw.Draw(img)

    draw.rectangle([20, 20, width - 20, height - 20], outline=(235, 180, 90), width=4)
    draw.rectangle([24, 24, width - 24, 105], fill=(255, 232, 185))

    title_font = _load_korean_font(30)
    category_font = _load_korean_font(24)
    menu_font = _load_korean_font(54)
    footer_font = _load_korean_font(20)

    draw.text((width // 2, 65), "EUM-MAE 오늘의 추천 메뉴", fill=(90, 55, 20), font=title_font, anchor="mm")

    if category:
        draw.text((width // 2, 165), f"[ {category} ]", fill=(150, 100, 45), font=category_font, anchor="mm")

    draw.text((width // 2, 240), food_name, fill=(35, 35, 35), font=menu_font, anchor="mm")
    draw.text((width // 2, 345), "맛있는 식사 시간 되세요!", fill=(120, 120, 120), font=footer_font, anchor="mm")

    buf = io.BytesIO()
    img.save(buf, format="PNG")
    return buf.getvalue()


def _reset_selected_food() -> None:
    """모달 닫힘(바깥 어두운 배경 클릭 등) 시 선택 결과 세션 초기화"""
    st.session_state.selected = None


def _inject_transparent_overlay_css() -> None:
    """별도 창 박스 없이 화면 전체 까만 반투명 배경만 유지되도록 모달 프레임 투명화 (#115)"""
    st.markdown(
        """
        <style>
        /* 전체 화면 어두운 반투명 오버레이 유지 */
        div[data-testid="stDialog"] {
            background-color: rgba(0, 0, 0, 0.72) !important;
        }
        /* 네모난 팝업 창 테두리·배경·그림자 제거 */
        div[role="dialog"] {
            background: transparent !important;
            border: none !important;
            box-shadow: none !important;
            padding-top: 0.4rem !important;
            padding-bottom: 0.6rem !important;
            max-width: 460px !important;
        }
        /* 상단 기본 타이틀 텍스트 숨김 (우측 X 버튼만 은은하게 유지) */
        div[role="dialog"] header {
            background: transparent !important;
            border-bottom: none !important;
            min-height: 1.5rem !important;
            padding: 0 0.5rem !important;
        }
        div[role="dialog"] header h2,
        div[role="dialog"] header [data-testid="stHeading"] {
            display: none !important;
        }
        div[role="dialog"] header button {
            color: rgba(255, 255, 255, 0.75) !important;
        }
        div[role="dialog"] [data-testid="stVerticalBlock"] {
            gap: 0.35rem !important;
        }
        /* 컨페티 iframe이 버튼 클릭을 가로막지 않도록 처리 */
        div[role="dialog"] iframe {
            pointer-events: none !important;
        }
        </style>
        """,
        unsafe_allow_html=True,
    )


def show_result_card(selected_food: Food) -> None:
    """당첨 메뉴(메뉴명, 대표 이미지, 카테고리) 중앙 강조 카드 및 입 벌린 젖소 연동 렌더링 (#23, #109, #115)"""
    food_name = getattr(selected_food, "name", str(selected_food))
    category = _get_food_category(selected_food)
    image_path = getattr(selected_food, "image_path", DEFAULT_IMAGE_PATH)

    # #109, #115: 어두운 반투명 오버레이 위 입 벌린 젖소 캐릭터 유지
    effects.render_cow_character(
        state="open",
        size=85,
        speech="음메~! 오늘의 추천 메뉴 나왔다! 🐮✨",
        fullscreen=False,
        show_emerge_card=False,
    )

    effects.inject_card_glow_css()

    img_uri = _load_food_image_b64(image_path)
    if img_uri:
        image_html = (
            f'<div style="margin: 6px auto; width: 115px; height: 115px; border-radius: 12px; '
            f'overflow: hidden; border: 2px solid rgba(255, 180, 0, 0.45); background: #FFFDF7;">'
            f'<img src="{img_uri}" alt="{food_name}" style="width: 100%; height: 100%; object-fit: cover;">'
            f'</div>'
        )
    else:
        image_html = (
            f'<div style="margin: 6px auto; width: 100px; height: 100px; border-radius: 14px; '
            f'border: 2px dashed rgba(255, 180, 0, 0.65); background: rgba(255, 243, 214, 0.7); '
            f'display: flex; align-items: center; justify-content: center; font-size: 2.6rem;">'
            f'🍽️</div>'
        )

    category_html = (
        f'<div class="eum-mae-glow-category" style="margin-top: 2px; font-size: 0.85rem;">🏷️ {category}</div>'
        if category
        else ""
    )

    card_html = (
        f'<div class="eum-mae-glow-card" style="width: 100%; max-width: 390px; margin: 2px auto 8px auto; padding: 12px 14px;">'
        f'<div class="eum-mae-glow-badge" style="font-size: 0.8rem; padding: 3px 10px;">🎉 오늘의 추천 메뉴!</div>'
        f'{image_html}'
        f'<div class="eum-mae-food-name" style="font-size: 1.45rem; margin: 2px 0;">{food_name}</div>'
        f'{category_html}'
        f'<p class="eum-mae-glow-desc" style="margin: 2px 0 0 0; font-size: 0.82rem;">오늘 드실 가장 맛있는 한 끼! 🐮✨</p>'
        f'</div>'
    )
    st.markdown(card_html, unsafe_allow_html=True)


@st.dialog("오늘의 추천 메뉴 결과", width="small", on_dismiss=_reset_selected_food)
def _show_result_modal(selected_food: Food, on_redraw=None) -> None:
    """까만 반투명 오버레이 위에 젖소·당첨 카드·저장·다시 뽑기 버튼을 통합 렌더링 (#115)"""
    _inject_transparent_overlay_css()
    show_result_card(selected_food)

    img_bytes = _create_result_card_image(selected_food)
    col_download, col_redraw = st.columns(2)

    with col_download:
        st.download_button(
            label="💾 저장하기",
            data=img_bytes,
            file_name="result_menu.png",
            mime="image/png",
            use_container_width=True,
        )

    with col_redraw:
        if st.button("🔄 다시 뽑기", key="redraw-menu-btn", use_container_width=True):
            if callable(on_redraw):
                on_redraw()
            else:
                st.session_state.selected = None
                st.session_state.redraw_requested = True
            st.rerun()

    # #17: 축하 폭죽(컨페티) 및 팡파레 연출 유지 (버튼 렌더링 이후 호출해 클릭 간섭 방지)
    effects.show_celebration_effect()


def render_result(selected_food: Food, on_redraw=None) -> None:
    """당첨 결과 오버레이 표시, 저장하기 및 다시 뽑기 (#109, #115)"""
    if not selected_food:
        return

    _show_result_modal(selected_food, on_redraw=on_redraw)
