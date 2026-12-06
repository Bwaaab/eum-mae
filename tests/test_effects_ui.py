"""
이펙트 모듈(modules/effects.py) 독립 시각 테스트 플레이그라운드
실행 명령: py -m streamlit run tests/test_effects_ui.py
"""
import importlib
from pathlib import Path
import sys
import streamlit as st

# 프로젝트 루트 경로를 sys.path에 추가하여 modules 직접 임포트 보장
ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from modules import effects
importlib.reload(effects)
from modules.effects import EffectType, EFFECT_PRESETS

st.set_page_config(page_title="음메 - 이펙트 테스트", page_icon="✨", layout="centered")

st.title("✨ 이펙트 독립 테스트")
st.caption("modules/effects.py 시각 연출 검증용 테스트 도구")

st.divider()

# --- 1. 단일 이펙트(Atomic Effects) 테스트 ---
st.subheader("1. 단일 이펙트 테스트")
col1, col2 = st.columns([2, 1])

with col1:
    selected_atomic = st.selectbox(
        "이펙트 선택",
        options=[e.value for e in EffectType],
        format_func=lambda x: f"{x.upper()} ({x})"
    )
    duration_slider = 1.5
    fullscreen_mode = False
    cow_state = "open"
    cow_size = 210
    card_title = "🎉 오늘의 추천 메뉴! ✨"

    if selected_atomic == EffectType.ROLLING.value:
        duration_slider = st.slider("재생 시간 (초)", min_value=0.5, max_value=4.0, value=1.5, step=0.1)
        fullscreen_mode = st.checkbox("풀스크린 씬 모드", value=True)
    elif selected_atomic == EffectType.GLOW.value:
        test_food_name = st.text_input("테스트 음식명", value="황금 바삭 치킨 🍗")
        test_category = st.text_input("테스트 카테고리", value="야식/치킨")
    elif selected_atomic == EffectType.COW_ANIMATION.value:
        cow_state = st.selectbox("젖소 상태", options=["idle", "rolling", "open"], index=2)
        cow_size = st.slider("캐릭터 크기 (px)", min_value=140, max_value=280, value=210, step=10)
        fullscreen_mode = st.checkbox("풀스크린 씬 모드", value=False)
        if fullscreen_mode:
            duration_slider = st.slider("씬 유지 시간 (초)", min_value=0.8, max_value=4.0, value=2.3, step=0.1)
        if cow_state == "open":
            card_title = st.text_input("입에서 나오는 카드 문구", value="🎉 오늘의 추천 메뉴! ✨")
    elif selected_atomic == EffectType.SOUND.value:
        sound_kind = st.selectbox("효과음 종류", options=list(effects.SOUND_KINDS), index=0)
        sound_volume = st.slider("볼륨", min_value=0.0, max_value=1.0, value=0.2, step=0.05)
        sound_enabled = st.checkbox("효과음 활성화", value=True)
    else:
        st.caption("폭죽(컨페티) 파티클이 전체 화면에 발사됩니다.")

with col2:
    st.write(" ")
    st.write(" ")
    trigger_atomic = st.button("단일 효과 실행", use_container_width=True)

if trigger_atomic:
    opts = {}
    if selected_atomic == EffectType.ROLLING.value:
        opts["duration"] = duration_slider
        opts["fullscreen"] = fullscreen_mode
        st.info(f"실행 중: `{selected_atomic}` ({duration_slider}초, fullscreen={fullscreen_mode})")
    elif selected_atomic == EffectType.GLOW.value:
        opts["food_name"] = test_food_name
        opts["category"] = test_category
        st.info(f"실행 중: `{selected_atomic}` (메뉴: {test_food_name})")
    elif selected_atomic == EffectType.COW_ANIMATION.value:
        opts = {
            "state": cow_state,
            "size": cow_size,
            "fullscreen": fullscreen_mode,
            "duration": duration_slider,
            "card_title": card_title,
        }
        st.info(f"실행 중: `{selected_atomic}` (state={cow_state}, fullscreen={fullscreen_mode})")
    elif selected_atomic == EffectType.SOUND.value:
        opts = {
            "kind": sound_kind,
            "volume": sound_volume,
            "enabled": sound_enabled,
        }
        st.info(f"실행 중: `{selected_atomic}` (kind={sound_kind}, volume={sound_volume}, enabled={sound_enabled})")
    else:
        st.info(f"실행 중: `{selected_atomic}`")

    success = effects.play_atomic_effect(
        EffectType(selected_atomic),
        options=opts
    )
    if success:
        st.success("실행 완료!")
    else:
        st.warning("실행 실패 또는 미지원 연출")

st.divider()

# --- 2. 프리셋(세트) 테스트 ---
st.subheader("2. 프리셋 세트 테스트")
col3, col4 = st.columns([2, 1])

with col3:
    preset_keys = list(EFFECT_PRESETS.keys())
    selected_preset = st.selectbox("프리셋 선택", options=preset_keys)

with col4:
    st.write(" ")
    st.write(" ")
    trigger_preset = st.button("프리셋 실행", use_container_width=True)

if trigger_preset:
    st.info(f"프리셋 실행 중: `{selected_preset}`")
    success = effects.play_preset(selected_preset)
    if success:
        st.success("프리셋 완료!")

st.divider()

# --- 3. 기본 play() 인터페이스 테스트 ---
st.subheader("3. 기본 play() 테스트")
if st.button("effects.play() 호출", use_container_width=True):
    effects.play()
    st.success("play() 호출 완료!")

st.divider()

# --- 4. 전체 화면 배경 이미지 테스트 (#101) ---
st.subheader("4. 전체 화면 배경 이미지 테스트 (#101)")
enable_bg = st.checkbox("배경 이미지 적용 (effects.apply_background())", value=False)
bg_opacity = st.slider("가독성 보호 오버레이 투명도", min_value=0.0, max_value=0.6, value=0.0, step=0.05)
if enable_bg:
    applied = effects.apply_background(overlay_opacity=bg_opacity)
    if applied:
        st.success("assets/images/background.jpg 배경이 적용되었습니다!")
    else:
        st.warning("배경 이미지 파일을 찾을 수 없습니다.")
