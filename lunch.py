import json
import os
import re
from datetime import datetime, timedelta, timezone
import requests
import streamlit as st

# ---------------------------------------------------------
# 기본 설정
# ---------------------------------------------------------
st.set_page_config(
    page_title="두근두근 급식실 - 크리스마스 에디션",
    page_icon="🎄",
    layout="centered",
)

NEIS_URL = "https://open.neis.go.kr/hub/mealServiceDietInfo"
ATPT_CODE = "B10"       # 서울특별시교육청
SCHUL_CODE = "7010073"  # 당곡고등학교
DATA_FILE = "data.json" # 서버에 저장될 파일
KST = timezone(timedelta(hours=9))

# ---------------------------------------------------------
# 크리스마스 테마 CSS
# ---------------------------------------------------------
st.markdown("""
<style>
  .stApp {
    background: linear-gradient(160deg, #0b261c 0%, #143d2d 60%, #0e2e22 100%);
    color: #fffdf7;
  }
  .xmas-title {
    text-align: center;
    color: #ffffff;
    font-size: 2rem;
    font-weight: 800;
    margin-bottom: 4px;
    text-shadow: 0 2px 8px rgba(0,0,0,0.4);
  }
  .xmas-sub {
    text-align: center;
    color: #d8f3dc;
    font-size: 0.95rem;
    margin-bottom: 18px;
  }
  .candy-bar {
    height: 8px;
    border-radius: 6px;
    margin-bottom: 16px;
    background: repeating-linear-gradient(
      -45deg,
      #c41e3a, #c41e3a 12px,
      #ffffff 12px, #ffffff 22px,
      #165b33 22px, #165b33 34px,
      #ffffff 34px, #ffffff 44px
    );
  }
  .cal-badge {
    display: inline-block;
    background: #fef2f2;
    color: #c41e3a;
    border: 1px solid #fecaca;
    font-weight: 700;
    padding: 4px 12px;
    border-radius: 999px;
    margin-bottom: 12px;
    font-size: 0.9rem;
  }
  .bar-wrap {
    background: #fffdf7;
    color: #1f2937;
    padding: 12px 16px;
    border-radius: 12px;
    margin-bottom: 10px;
  }
  .bar-track {
    width: 100%;
    height: 12px;
    background: #e5e7eb;
    border-radius: 999px;
    overflow: hidden;
    margin-top: 6px;
  }
  .bar-fill {
    height: 100%;
    background: linear-gradient(90deg, #165b33, #c41e3a);
    border-radius: 999px;
  }
  .bar-fill-heart {
    height: 100%;
    background: linear-gradient(90deg, #f59e0b, #c41e3a);
    border-radius: 999px;
  }
</style>
""", unsafe_allow_html=True)

# ---------------------------------------------------------
# 서버 파일(data.json) 저장 / 불러오기
# ---------------------------------------------------------
def load_db():
    if os.path.exists(DATA_FILE):
        try:
            with open(DATA_FILE, "r", encoding="utf-8") as f:
                return json.load(f)
        except Exception:
            pass
    return {"meals": {}, "hearts": {}}

def save_db(db):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(db, f, ensure_ascii=False, indent=2)

# ---------------------------------------------------------
# 나이스 API 유틸
# ---------------------------------------------------------
def parse_menus(ddish_nm: str):
    items = ddish_nm.split("<br/>")
    cleaned = [re.sub(r"\([0-9.\s]*\)", "", item).strip() for item in items]
    return [c for c in cleaned if c]

def fetch_daily_meal(ymd: str):
    params = {
        "Type": "json",
        "ATPT_OFCDC_SC_CODE": ATPT_CODE,
        "SD_SCHUL_CODE": SCHUL_CODE,
        "MMEAL_SC_CODE": "2",
        "MLSV_YMD": ymd,
    }
    res = requests.get(NEIS_URL, params=params, timeout=10)
    data = res.json()
    if "mealServiceDietInfo" not in data:
        return None
    row = data["mealServiceDietInfo"][1]["row"][0]
    return {
        "day": row["MLSV_YMD"],
        "menus": parse_menus(row["DDISH_NM"]),
        "calInfo": row.get("CAL_INFO", "칼로리 정보 없음"),
    }

def sync_recent_4_weeks(db):
    today = datetime.now(KST).date()
    saved_count = 0
    for week in range(4):
        end = today - timedelta(days=7 * week)
        start = end - timedelta(days=6)
        params = {
            "Type": "json",
            "ATPT_OFCDC_SC_CODE": ATPT_CODE,
            "SD_SCHUL_CODE": SCHUL_CODE,
            "MMEAL_SC_CODE": "2",
            "MLSV_FROM_YMD": start.strftime("%Y%m%d"),
            "MLSV_TO_YMD": end.strftime("%Y%m%d"),
        }
        res = requests.get(NEIS_URL, params=params, timeout=10)
        data = res.json()
        if "mealServiceDietInfo" not in data:
            continue
        for row in data["mealServiceDietInfo"][1]["row"]:
            ymd = row["MLSV_YMD"]
            db["meals"][ymd] = {
                "day": ymd,
                "menus": parse_menus(row["DDISH_NM"]),
                "calInfo": row.get("CAL_INFO", ""),
            }
            saved_count += 1
    save_db(db)
    return saved_count

# ---------------------------------------------------------
# 화면 렌더링
# ---------------------------------------------------------
db = load_db()

st.markdown('<div class="xmas-title">🎄 두근두근 급식실</div>', unsafe_allow_html=True)
st.markdown('<div class="xmas-sub">당곡고등학교 중식 정보 · Streamlit 서버 연동</div>', unsafe_allow_html=True)
st.markdown('<div class="candy-bar"></div>', unsafe_allow_html=True)

tab1, tab2, tab3 = st.tabs(["📅 날짜별 급식", "📊 4주 메뉴 TOP 10", "❤️ 인기 하트 TOP 10"])

# 탭 1: 날짜별 급식
with tab1:
    today_kst = datetime.now(KST).date()
    selected_date = st.date_input("🎁 날짜 선택", value=today_kst)
    ymd = selected_date.strftime("%Y%m%d")

    meal = fetch_daily_meal(ymd)
    if meal is None:
        st.info(f"⛄ 선택한 날짜({selected_date})에는 급식이 없습니다.")
    else:
        # 조회한 급식을 서버(data.json)에 저장
        db["meals"][ymd] = meal
        save_db(db)

        st.markdown(f'<div class="cal-badge">✨ 총 열량: {meal["calInfo"]}</div>', unsafe_allow_html=True)
        for menu in meal["menus"]:
            col1, col2 = st.columns([4, 1])
            with col1:
                st.markdown(f"**{menu}**")
            with col2:
                count = db["hearts"].get(menu, 0)
                if st.button(f"❤️ {count}", key=f"heart_{ymd}_{menu}"):
                    db["hearts"][menu] = count + 1
                    save_db(db)
                    st.rerun()

# 탭 2: 최근 4주 메뉴 TOP 10 (서버에 저장된 데이터 기준)
with tab2:
    col_info, col_btn = st.columns([3, 1])
    with col_info:
        st.write(f"서버(`data.json`)에 저장된 급식 기록: **총 {len(db['meals'])}일**")
    with col_btn:
        if st.button("4주 급식 동기화"):
            with st.spinner("최근 28일 치 급식을 저장하는 중..."):
                sync_recent_4_weeks(db)
            st.success("동기화 완료!")
            st.rerun()

    if not db["meals"]:
        st.warning("아직 저장된 급식 기록이 없습니다. **[4주 급식 동기화]** 버튼을 눌러 보세요!")
    else:
        counts = {}
        for entry in db["meals"].values():
            for m in set(entry.get("menus", [])):
                counts[m] = counts.get(m, 0) + 1

        top10 = sorted(counts.items(), key=lambda x: x[1], reverse=True)[:10]
        max_val = top10[0][1]

        for idx, (menu, cnt) in enumerate(top10, start=1):
            pct = int((cnt / max_val) * 100)
            st.markdown(f"""
            <div class="bar-wrap">
              <div style="display:flex; justify-content:space-between; font-weight:700;">
                <span>{idx}. {menu}</span>
                <span style="color:#c41e3a;">{cnt}일</span>
              </div>
              <div class="bar-track">
                <div class="bar-fill" style="width:{pct}%;"></div>
              </div>
            </div>
            """, unsafe_allow_html=True)

# 탭 3: 인기 하트 TOP 10 (서버에 저장된 하트 기준)
with tab3:
    hearts_top10 = sorted(
        [(m, c) for m, c in db["hearts"].items() if c > 0],
        key=lambda x: x[1],
        reverse=True,
    )[:10]

    if not hearts_top10:
        st.info("아직 하트를 받은 메뉴가 없습니다. 날짜별 급식 탭에서 좋아하는 메뉴에 ❤️를 눌러 보세요!")
    else:
        max_h = hearts_top10[0][1]
        for idx, (menu, cnt) in enumerate(hearts_top10, start=1):
            pct = int((cnt / max_h) * 100)
            st.markdown(f"""
            <div class="bar-wrap">
              <div style="display:flex; justify-content:space-between; font-weight:700;">
                <span>{idx}. {menu}</span>
                <span style="color:#c41e3a;">❤️ {cnt}</span>
              </div>
              <div class="bar-track">
                <div class="bar-fill-heart" style="width:{pct}%;"></div>
              </div>
            </div>
            """, unsafe_allow_html=True)
