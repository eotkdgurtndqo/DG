<!DOCTYPE html>
<html lang="ko">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>🎄 두근두근 급식실 - 크리스마스 서버 에디션</title>
  <style>
    /* 크리스마스 디자인 토큰 */
    :root {
      --green-dark: #14532d;
      --green-mid: #166534;
      --green-light: #f0fdf4;
      --red-dark: #b91c1c;
      --red-mid: #dc2626;
      --red-light: #fef2f2;
      --gold: #eab308;
      --gold-warm: #f59e0b;
      --gold-light: #fefce8;
      --cream: #fffdf7;
      --text: #1c1917;
      --muted: #57534e;
      --border: #e7e0d2;
      --shadow: 0 12px 30px -6px rgba(0, 0, 0, 0.28), 0 4px 12px -2px rgba(0, 0, 0, 0.16);
      --radius-lg: 22px;
      --radius-md: 14px;
      --radius-sm: 8px;
    }

    * {
      box-sizing: border-box;
      margin: 0;
      padding: 0;
    }

    body {
      font-family: system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Apple SD Gothic Neo", "Noto Sans KR", sans-serif;
      background: radial-gradient(circle at top center, #1e6b3a 0%, var(--green-dark) 52%, #0c351c 100%);
      color: var(--text);
      line-height: 1.5;
      padding: 20px 16px 56px;
      min-height: 100vh;
      position: relative;
      overflow-x: hidden;
    }

    /* 눈송이 배경 레이어 */
    .snow-container {
      position: fixed;
      inset: 0;
      pointer-events: none;
      z-index: 0;
      overflow: hidden;
    }

    .snowflake {
      position: absolute;
      top: -24px;
      color: rgba(255, 253, 247, 0.85);
      user-select: none;
      animation-name: snowfall;
      animation-timing-function: linear;
      animation-iteration-count: infinite;
      filter: drop-shadow(0 0 4px rgba(255, 255, 255, 0.6));
    }

    @keyframes snowfall {
      0% { transform: translateY(-24px) translateX(0px) rotate(0deg); opacity: 0; }
      10% { opacity: 0.9; }
      50% { transform: translateY(50vh) translateX(18px) rotate(180deg); }
      90% { opacity: 0.85; }
      100% { transform: translateY(108vh) translateX(-14px) rotate(360deg); opacity: 0; }
    }

    .container {
      position: relative;
      z-index: 1;
      width: 100%;
      max-width: 640px;
      margin: 0 auto;
    }

    /* 전구 장식 */
    .lights-row {
      display: flex;
      justify-content: center;
      align-items: center;
      gap: 18px;
      margin-bottom: 14px;
      padding: 0 8px;
    }

    .bulb {
      width: 12px;
      height: 16px;
      border-radius: 50% 50% 45% 45%;
      position: relative;
      animation: twinkle 1.8s infinite ease-in-out alternate;
    }

    .bulb::before {
      content: "";
      position: absolute;
      top: -4px;
      left: 3px;
      width: 6px;
      height: 4px;
      background: #292524;
      border-radius: 2px;
    }

    .bulb.red { background: var(--red-mid); box-shadow: 0 0 12px var(--red-mid); animation-delay: 0s; }
    .bulb.gold { background: var(--gold); box-shadow: 0 0 12px var(--gold); animation-delay: 0.6s; }
    .bulb.green { background: #22c55e; box-shadow: 0 0 12px #22c55e; animation-delay: 1.2s; }

    @keyframes twinkle {
      from { opacity: 0.55; transform: scale(0.92); }
      to { opacity: 1; transform: scale(1.06); }
    }

    /* 헤더 */
    header {
      text-align: center;
      margin-bottom: 20px;
      color: var(--cream);
    }

    .header-badges {
      display: flex;
      flex-wrap: wrap;
      justify-content: center;
      align-items: center;
      gap: 8px;
      margin-bottom: 10px;
    }

    .header-ribbon {
      display: inline-flex;
      align-items: center;
      gap: 6px;
      background: rgba(185, 28, 28, 0.9);
      border: 1px solid rgba(234, 179, 8, 0.6);
      color: #fef9c3;
      font-size: 0.78rem;
      font-weight: 700;
      padding: 4px 14px;
      border-radius: 999px;
      box-shadow: 0 2px 8px rgba(0, 0, 0, 0.2);
    }

    .server-badge {
      display: inline-flex;
      align-items: center;
      gap: 6px;
      background: rgba(20, 83, 45, 0.9);
      border: 1px solid rgba(134, 239, 172, 0.6);
      color: #dcfce7;
      font-size: 0.76rem;
      font-weight: 700;
      padding: 4px 12px;
      border-radius: 999px;
      transition: all 0.25s ease;
    }

    .server-badge .dot {
      width: 8px;
      height: 8px;
      border-radius: 50%;
      background: #facc15;
      box-shadow: 0 0 6px #facc15;
    }

    .server-badge.connected .dot {
      background: #4ade80;
      box-shadow: 0 0 8px #4ade80;
    }

    .server-badge.error {
      background: rgba(127, 29, 29, 0.9);
      border-color: #fca5a5;
      color: #fee2e2;
    }

    .server-badge.error .dot {
      background: #f87171;
      box-shadow: 0 0 6px #f87171;
    }

    header h1 {
      font-size: 1.85rem;
      font-weight: 800;
      letter-spacing: -0.02em;
      margin-bottom: 6px;
      text-shadow: 0 2px 10px rgba(0, 0, 0, 0.3);
    }

    header p {
      font-size: 0.9rem;
      color: rgba(255, 253, 247, 0.85);
    }

    /* 탭 전환 영역 (3개 탭) */
    .tabs {
      display: flex;
      background: rgba(12, 53, 28, 0.75);
      border: 1px solid rgba(234, 179, 8, 0.35);
      padding: 5px;
      border-radius: 16px;
      margin-bottom: 20px;
      gap: 6px;
      backdrop-filter: blur(6px);
    }

    .tab-btn {
      flex: 1;
      padding: 11px 8px;
      border: none;
      border-radius: 11px;
      font-size: 0.88rem;
      font-weight: 700;
      font-family: inherit;
      background: transparent;
      color: rgba(255, 253, 247, 0.78);
      cursor: pointer;
      transition: all 0.2s ease;
      white-space: nowrap;
    }

    .tab-btn:hover:not(.active) {
      color: var(--cream);
      background: rgba(255, 255, 255, 0.08);
    }

    .tab-btn.active {
      background: linear-gradient(135deg, var(--red-dark), var(--red-mid));
      color: var(--cream);
      box-shadow: 0 4px 12px rgba(185, 28, 28, 0.45);
    }

    /* 카드 공통 + 캔디케인 스트라이프 */
    .card {
      position: relative;
      background: var(--cream);
      border-radius: var(--radius-lg);
      padding: 28px 24px 24px;
      box-shadow: var(--shadow);
      border: 2px solid rgba(234, 179, 8, 0.45);
      overflow: hidden;
    }

    .card::before {
      content: "";
      position: absolute;
      top: 0;
      left: 0;
      right: 0;
      height: 10px;
      background: repeating-linear-gradient(
        -45deg,
        var(--red-dark),
        var(--red-dark) 12px,
        #ffffff 12px,
        #ffffff 22px,
        var(--green-mid) 22px,
        var(--green-mid) 34px,
        #ffffff 34px,
        #ffffff 44px
      );
    }

    .hidden { display: none !important; }

    /* 날짜 선택 영역 */
    .date-picker-row {
      display: flex;
      flex-wrap: wrap;
      justify-content: space-between;
      align-items: center;
      gap: 12px;
      padding-bottom: 18px;
      margin-bottom: 18px;
      border-bottom: 1px dashed rgba(217, 119, 6, 0.35);
    }

    .date-picker-row label {
      font-weight: 700;
      font-size: 1rem;
      color: var(--green-dark);
      display: flex;
      align-items: center;
      gap: 6px;
    }

    input[type="date"] {
      padding: 10px 14px;
      border: 1.5px solid #d6c7ad;
      border-radius: var(--radius-md);
      font-size: 0.95rem;
      font-weight: 600;
      font-family: inherit;
      color: var(--green-dark);
      background-color: #ffffff;
      cursor: pointer;
    }

    input[type="date"]:focus {
      outline: none;
      border-color: var(--red-dark);
      box-shadow: 0 0 0 3px rgba(185, 28, 28, 0.15);
    }

    /* 배지 및 동기화 버튼 */
    .meta-row {
      display: flex;
      flex-wrap: wrap;
      justify-content: space-between;
      align-items: center;
      gap: 8px;
      margin-bottom: 14px;
    }

    .cal-badge {
      display: inline-flex;
      align-items: center;
      gap: 6px;
      background: var(--gold-light);
      color: #854d0e;
      border: 1px solid rgba(234, 179, 8, 0.55);
      font-size: 0.85rem;
      font-weight: 700;
      padding: 6px 12px;
      border-radius: 999px;
    }

    .date-badge {
      font-size: 0.85rem;
      color: var(--green-mid);
      font-weight: 700;
    }

    .sync-bar {
      display: flex;
      flex-wrap: wrap;
      justify-content: space-between;
      align-items: center;
      gap: 10px;
      background: var(--gold-light);
      border: 1px solid rgba(234, 179, 8, 0.45);
      padding: 10px 14px;
      border-radius: var(--radius-md);
      margin-bottom: 16px;
      font-size: 0.85rem;
      color: #713f12;
    }

    .sync-btn {
      display: inline-flex;
      align-items: center;
      gap: 6px;
      padding: 7px 14px;
      border: none;
      border-radius: 999px;
      background: linear-gradient(135deg, var(--green-mid), var(--green-dark));
      color: #ffffff;
      font-size: 0.82rem;
      font-weight: 700;
      font-family: inherit;
      cursor: pointer;
      transition: transform 0.15s, opacity 0.15s;
    }

    .sync-btn:hover:not(:disabled) {
      opacity: 0.92;
      transform: translateY(-1px);
    }

    .sync-btn:disabled {
      opacity: 0.6;
      cursor: not-allowed;
    }

    /* 상태 메시지 박스 */
    .status-box {
      text-align: center;
      padding: 36px 18px;
      color: var(--muted);
      font-size: 0.95rem;
      background: var(--red-light);
      border-radius: var(--radius-md);
      border: 1.5px dashed rgba(185, 28, 28, 0.3);
      line-height: 1.65;
    }

    .status-box .emoji {
      display: block;
      font-size: 2.2rem;
      margin-bottom: 8px;
    }

    .status-box strong {
      color: var(--red-dark);
    }

    /* 메뉴 리스트 */
    .menu-list {
      display: flex;
      flex-direction: column;
    }

    .menu-item {
      display: flex;
      justify-content: space-between;
      align-items: center;
      gap: 12px;
      padding: 13px 6px;
      border-bottom: 1px solid rgba(231, 224, 210, 0.8);
    }

    .menu-item:last-child { border-bottom: none; }

    .menu-name {
      font-size: 1rem;
      font-weight: 600;
      color: var(--text);
      word-break: keep-all;
    }

    .heart-btn {
      flex-shrink: 0;
      display: inline-flex;
      align-items: center;
      gap: 4px;
      padding: 8px 14px;
      border-radius: 999px;
      border: 1.5px solid #e7d8c9;
      background: #ffffff;
      color: var(--text);
      font-size: 0.9rem;
      font-weight: 700;
      font-family: inherit;
      cursor: pointer;
      transition: all 0.15s ease;
      user-select: none;
    }

    .heart-btn:hover {
      background: var(--red-light);
      border-color: var(--red-mid);
      color: var(--red-dark);
    }

    .heart-btn:active { transform: scale(0.92); }

    .heart-btn.liked {
      background: var(--red-light);
      border-color: var(--red-mid);
      color: var(--red-dark);
    }

    /* TOP 10 요약 및 막대그래프 */
    .stats-summary {
      background: linear-gradient(135deg, var(--green-light), var(--gold-light));
      border: 1.5px solid rgba(22, 101, 52, 0.25);
      color: var(--green-dark);
      padding: 14px 16px;
      border-radius: var(--radius-md);
      font-size: 0.93rem;
      font-weight: 600;
      margin-bottom: 20px;
      text-align: center;
    }

    .stats-summary strong {
      font-weight: 800;
      color: var(--red-dark);
    }

    .bar-list {
      display: flex;
      flex-direction: column;
      gap: 14px;
    }

    .bar-row {
      display: flex;
      flex-direction: column;
      gap: 6px;
    }

    .bar-label {
      display: flex;
      justify-content: space-between;
      align-items: center;
      font-size: 0.94rem;
    }

    .bar-rank-name {
      display: flex;
      align-items: center;
      gap: 8px;
      font-weight: 600;
      color: var(--text);
    }

    .rank-badge {
      display: inline-flex;
      align-items: center;
      justify-content: center;
      min-width: 24px;
      height: 24px;
      padding: 0 5px;
      border-radius: 7px;
      background: #f5f5f4;
      border: 1px solid #d6d3d1;
      font-size: 0.78rem;
      font-weight: 800;
      color: var(--muted);
    }

    .rank-badge.gold {
      background: linear-gradient(135deg, #fde047, var(--gold-warm));
      border-color: #ca8a04;
      color: #422006;
      box-shadow: 0 2px 6px rgba(234, 179, 8, 0.4);
    }

    .rank-badge.silver {
      background: linear-gradient(135deg, #f1f5f9, #cbd5e1);
      border-color: #94a3b8;
      color: #1e293b;
    }

    .rank-badge.bronze {
      background: linear-gradient(135deg, #fed7aa, #d97706);
      border-color: #b45309;
      color: #431407;
    }

    .bar-count {
      font-weight: 800;
      color: var(--red-dark);
      font-size: 0.88rem;
    }

    .bar-track {
      width: 100%;
      height: 13px;
      background: #ede9df;
      border-radius: 999px;
      overflow: hidden;
    }

    .bar-fill {
      height: 100%;
      border-radius: 999px;
      width: 0;
      transition: width 0.7s cubic-bezier(0.22, 1, 0.36, 1);
      background: linear-gradient(90deg, var(--green-mid), var(--red-mid));
    }

    .bar-fill.gold-bar {
      background: linear-gradient(90deg, var(--gold-warm), var(--red-dark));
    }

    footer {
      text-align: center;
      margin-top: 22px;
      font-size: 0.82rem;
      color: rgba(255, 253, 247, 0.72);
    }

    @media (max-width: 480px) {
      .card { padding: 24px 16px 18px; }
      header h1 { font-size: 1.55rem; }
      .tab-btn { font-size: 0.78rem; padding: 10px 4px; }
    }
  </style>
</head>
<body>
  <!-- 눈송이 배경 레이어 -->
  <div class="snow-container" id="snow-container" aria-hidden="true"></div>

  <div class="container">
    <!-- 전구 장식 -->
    <div class="lights-row" aria-hidden="true">
      <span class="bulb red"></span>
      <span class="bulb gold"></span>
      <span class="bulb green"></span>
      <span class="bulb red"></span>
      <span class="bulb gold"></span>
      <span class="bulb green"></span>
      <span class="bulb red"></span>
    </div>

    <!-- 헤더 -->
    <header>
      <div class="header-badges">
        <div class="header-ribbon">✨ MERRY CHRISTMAS &amp; HAPPY LUNCH ✨</div>
        <div class="server-badge" id="server-status">
          <span class="dot"></span>
          <span id="server-status-text">서버 연결 중…</span>
        </div>
      </div>
      <h1>🎄 두근두근 급식실 🎅</h1>
      <p>당곡고등학교 중식 정보 · 실시간 서버 저장 및 통계</p>
    </header>

    <!-- 상단 탭 버튼 (3개) -->
    <nav class="tabs" aria-label="급식 메뉴 탭">
      <button type="button" class="tab-btn active" id="tab-daily">🎁 날짜별 급식</button>
      <button type="button" class="tab-btn" id="tab-freq">🌟 최근 4주 TOP 10</button>
      <button type="button" class="tab-btn" id="tab-hearts">❤️ 인기 하트 TOP 10</button>
    </nav>

    <!-- 탭 1: 날짜별 급식 보기 -->
    <main id="view-daily" class="card">
      <div class="date-picker-row">
        <label for="date-input">🎄 날짜 선택</label>
        <input type="date" id="date-input" aria-label="급식 날짜 선택">
      </div>
      <div id="daily-content">
        <div class="status-box">
          <span class="emoji">🎅</span>
          오늘의 급식 선물을 준비하는 중입니다…
        </div>
      </div>
    </main>

    <!-- 탭 2: 최근 4주 자주 나온 메뉴 TOP 10 (서버 저장 기준) -->
    <section id="view-freq" class="card hidden" aria-live="polite">
      <div class="sync-bar">
        <span>📡 나이스 API의 최근 4주 급식을 서버에 저장합니다.</span>
        <button type="button" class="sync-btn" id="sync-4weeks-btn">🔄 4주 급식 동기화</button>
      </div>
      <div id="freq-content">
        <div class="status-box">
          <span class="emoji">🎁</span>
          서버에 저장된 급식 기록을 불러오는 중입니다…
        </div>
      </div>
    </section>

    <!-- 탭 3: 인기 메뉴 하트 TOP 10 (서버 저장 기준) -->
    <section id="view-hearts" class="card hidden" aria-live="polite">
      <div id="hearts-content">
        <div class="status-box">
          <span class="emoji">❤️</span>
          서버에 저장된 누적 하트 순위를 불러오는 중입니다…
        </div>
      </div>
    </section>

    <footer>
      ❄️ 따뜻하고 맛있는 하루 보내세요 · 당곡고등학교 급식실 ❄️
    </footer>
  </div>

  <!-- Firebase Firestore 모듈 연동 -->
  <script type="module">
    import { initializeApp } from "https://www.gstatic.com/firebasejs/11.6.1/firebase-app.js";
    import { getAuth, signInAnonymously, signInWithCustomToken } from "https://www.gstatic.com/firebasejs/11.6.1/firebase-auth.js";
    import {
      getFirestore,
      doc,
      setDoc,
      collection,
      onSnapshot,
      increment
    } from "https://www.gstatic.com/firebasejs/11.6.1/firebase-firestore.js";

    // 환경 전역 변수 및 상수 설정
    const appId = typeof __app_id !== "undefined" ? __app_id : "dglunch-christmas-app";
    const NEIS_URL = "https://open.neis.go.kr/hub/mealServiceDietInfo";
    const ATPT_OFCDC_SC_CODE = "B10"; // 서울특별시교육청
    const SD_SCHUL_CODE = "7010073";  // 당곡고등학교
    const MMEAL_SC_CODE = "2";        // 중식
    const DAY_MS = 24 * 60 * 60 * 1000;

    // Firestore 인스턴스 및 실시간 데이터 캐시
    let db = null;
    let auth = null;
    let currentUser = null;

    // 서버에서 실시간으로 동기화되는 상태 객체
    const heartCounts = {};       // { [menuName]: count }
    const savedMeals = {};        // { [YYYYMMDD]: { day, menus, calInfo } }
    let currentDailyMeal = null;  // 현재 날짜별 탭에 표시 중인 급식 데이터
    let isSyncing = false;

    /**
     * 서버 연결 상태 배지 업데이트
     */
    function setServerStatus(state, text) {
      const badge = document.getElementById("server-status");
      const label = document.getElementById("server-status-text");
      badge.className = "server-badge";
      if (state === "connected") badge.classList.add("connected");
      if (state === "error") badge.classList.add("error");
      label.textContent = text;
    }

    /**
     * 눈송이(Snowfall) 배경 생성
     */
    function createSnowflakes() {
      const container = document.getElementById("snow-container");
      const symbols = ["❄", "❅", "❆", "•"];
      for (let i = 0; i < 28; i++) {
        const flake = document.createElement("span");
        flake.className = "snowflake";
        flake.textContent = symbols[i % symbols.length];
        flake.style.left = `${Math.random() * 100}vw`;
        flake.style.fontSize = `${10 + Math.random() * 14}px`;
        flake.style.animationDuration = `${7 + Math.random() * 10}s`;
        flake.style.animationDelay = `${Math.random() * -16}s`;
        container.appendChild(flake);
      }
    }

    /**
     * 한국 시간(Asia/Seoul) 기준 YYYY-MM-DD 문자열 반환
     */
    function getKoreanDateStr(date = new Date()) {
      return date.toLocaleDateString("sv-SE", { timeZone: "Asia/Seoul" });
    }

    function stripHyphens(dateStr) {
      return dateStr.replaceAll("-", "");
    }

    /**
     * DDISH_NM 문자열에서 <br/> 분리 및 알레르기 번호 제거
     */
    function parseMenus(ddishNm) {
      if (!ddishNm) return [];
      return ddishNm
        .split("<br/>")
        .map(item => item.replace(/\([0-9.\s]*\)/g, "").trim())
        .filter(item => item.length > 0);
    }

    /**
     * Firestore 문서 ID에 사용할 안전한 키 생성 (슬래시 등 특수문자 치환)
     */
    function toSafeDocId(menuName) {
      return encodeURIComponent(menuName).replaceAll(".", "%2E");
    }

    /**
     * 상단 탭 전환
     */
    function switchTab(tab) {
      document.getElementById("tab-daily").classList.toggle("active", tab === "daily");
      document.getElementById("tab-freq").classList.toggle("active", tab === "freq");
      document.getElementById("tab-hearts").classList.toggle("active", tab === "hearts");

      document.getElementById("view-daily").classList.toggle("hidden", tab !== "daily");
      document.getElementById("view-freq").classList.toggle("hidden", tab !== "freq");
      document.getElementById("view-hearts").classList.toggle("hidden", tab !== "hearts");

      if (tab === "freq") renderFreqTop10();
      if (tab === "hearts") renderHeartTop10();
    }

    /**
     * Firebase 초기화, 인증 및 실시간 리스너 구독
     */
    async function initFirebase() {
      try {
        if (typeof __firebase_config === "undefined") {
          throw new Error("Firebase 설정 정보가 없습니다.");
        }
        const firebaseConfig = JSON.parse(__firebase_config);
        const app = initializeApp(firebaseConfig);
        db = getFirestore(app);
        auth = getAuth(app);

        // RULE 3: 항상 인증을 먼저 완료한 뒤 Firestore 작업 수행
        if (typeof __initial_auth_token !== "undefined" && __initial_auth_token) {
          await signInWithCustomToken(auth, __initial_auth_token);
        } else {
          await signInAnonymously(auth);
        }
        currentUser = auth.currentUser;
        if (!currentUser) throw new Error("인증 실패");

        setServerStatus("connected", "서버 연결됨 (실시간 저장)");
        subscribeToHearts();
        subscribeToMeals();
      } catch (err) {
        console.error("Firebase 연결 오류:", err);
        setServerStatus("error", "오프라인 모드 (연결 확인 필요)");
      }
    }

    /**
     * 실시간 하트 수 구독 (public/data/hearts)
     */
    function subscribeToHearts() {
      if (!currentUser || !db) return;
      const heartsRef = collection(db, "artifacts", appId, "public", "data", "hearts");
      onSnapshot(
        heartsRef,
        (snapshot) => {
          snapshot.forEach((docSnap) => {
            const data = docSnap.data();
            if (data && data.menu) {
              heartCounts[data.menu] = Number(data.count || 0);
            }
          });
          // 현재 화면의 하트 수치와 인기 TOP 10을 실시간 갱신
          updateVisibleHeartButtons();
          if (!document.getElementById("view-hearts").classList.contains("hidden")) {
            renderHeartTop10();
          }
        },
        (error) => {
          console.error("하트 실시간 구독 오류:", error);
        }
      );
    }

    /**
     * 실시간 저장된 급식 기록 구독 (public/data/meals)
     */
    function subscribeToMeals() {
      if (!currentUser || !db) return;
      const mealsRef = collection(db, "artifacts", appId, "public", "data", "meals");
      onSnapshot(
        mealsRef,
        (snapshot) => {
          snapshot.forEach((docSnap) => {
            const data = docSnap.data();
            if (data && data.day) {
              savedMeals[data.day] = data;
            }
          });
          if (!document.getElementById("view-freq").classList.contains("hidden")) {
            renderFreqTop10();
          }
        },
        (error) => {
          console.error("급식 실시간 구독 오류:", error);
        }
      );
    }

    /**
     * 하트 클릭 시 Firestore에 원자적 증가(+1) 저장
     */
    async function incrementHeart(menuName) {
      // 즉각적인 UI 반응(낙관적 업데이트)
      heartCounts[menuName] = (heartCounts[menuName] || 0) + 1;
      updateVisibleHeartButtons();

      if (!currentUser || !db) return;
      try {
        const docRef = doc(db, "artifacts", appId, "public", "data", "hearts", toSafeDocId(menuName));
        await setDoc(
          docRef,
          { menu: menuName, count: increment(1), updatedAt: new Date().toISOString() },
          { merge: true }
        );
      } catch (err) {
        console.error("하트 저장 오류:", err);
      }
    }

    /**
     * 날짜별 급식 데이터를 Firestore에 저장 (날짜 키: YYYYMMDD)
     */
    async function saveMealToServer(dayKey, menus, calInfo) {
      savedMeals[dayKey] = { day: dayKey, menus, calInfo };
      if (!currentUser || !db) return;
      try {
        const docRef = doc(db, "artifacts", appId, "public", "data", "meals", dayKey);
        await setDoc(
          docRef,
          { day: dayKey, menus, calInfo, updatedAt: new Date().toISOString() },
          { merge: true }
        );
      } catch (err) {
        console.error("급식 저장 오류:", err);
      }
    }

    /**
     * 화면에 표시된 하트 버튼 숫자 동기화
     */
    function updateVisibleHeartButtons() {
      document.querySelectorAll(".heart-btn[data-menu]").forEach((btn) => {
        const menu = btn.dataset.menu;
        const count = heartCounts[menu] || 0;
        btn.textContent = `❤️ ${count}`;
        btn.classList.toggle("liked", count > 0);
        btn.setAttribute("aria-label", `${menu} 좋아요 ${count}개`);
      });
    }

    /**
     * 탭 1: 날짜별 급식 조회 (API 호출 + 서버 저장)
     */
    async function loadDailyMeal(dateStr) {
      const container = document.getElementById("daily-content");
      const dayKey = stripHyphens(dateStr);

      container.innerHTML = `
        <div class="status-box">
          <span class="emoji">🎅</span>
          <strong>${dateStr}</strong> 급식 선물을 불러오는 중입니다…
        </div>
      `;

      // 1) 서버에 이미 저장되어 있다면 먼저 빠르게 보여주기
      if (savedMeals[dayKey] && savedMeals[dayKey].menus?.length) {
        currentDailyMeal = savedMeals[dayKey];
        renderDailyMenus(dateStr, currentDailyMeal.menus, currentDailyMeal.calInfo);
      }

      // 2) 나이스 API에서 최신 데이터 확인 후 서버 저장
      const params = new URLSearchParams({
        Type: "json",
        ATPT_OFCDC_SC_CODE,
        SD_SCHUL_CODE,
        MMEAL_SC_CODE,
        MLSV_YMD: dayKey,
      });

      try {
        const res = await fetch(`${NEIS_URL}?${params}`);
        const data = await res.json();

        if (!data.mealServiceDietInfo) {
          if (!savedMeals[dayKey]) {
            container.innerHTML = `
              <div class="status-box">
                <span class="emoji">⛄</span>
                <strong>${dateStr}</strong>에는 산타도 급식실도 잠시 쉬어갑니다! 🎄<br>
                다른 평일 날짜를 선택해 메뉴를 확인해 보세요.
              </div>
            `;
          }
          return;
        }

        const row = data.mealServiceDietInfo[1].row[0];
        const menus = parseMenus(row.DDISH_NM);
        const calInfo = row.CAL_INFO || "칼로리 정보 없음";

        currentDailyMeal = { day: dayKey, menus, calInfo };
        renderDailyMenus(dateStr, menus, calInfo);
        await saveMealToServer(dayKey, menus, calInfo);
      } catch (err) {
        console.error("날짜별 급식 API 오류:", err);
        if (!savedMeals[dayKey]) {
          container.innerHTML = `
            <div class="status-box">
              <span class="emoji">🛷</span>
              눈보라 때문에 나이스 서버에 연결하지 못했습니다.<br>
              잠시 후 다시 시도해 주세요!
            </div>
          `;
        }
      }
    }

    /**
     * 날짜별 급식 메뉴 및 하트 버튼 렌더링
     */
    function renderDailyMenus(dateStr, menus, calInfo) {
      const container = document.getElementById("daily-content");
      const todayStr = getKoreanDateStr();
      const dateLabel = dateStr === todayStr ? `✨ 오늘 (${dateStr})` : `📅 ${dateStr}`;

      container.innerHTML = `
        <div class="meta-row">
          <span class="cal-badge">🔥 ${calInfo}</span>
          <span class="date-badge">${dateLabel}</span>
        </div>
        <div class="menu-list" id="menu-list"></div>
      `;

      const listEl = document.getElementById("menu-list");
      menus.forEach((menu) => {
        const item = document.createElement("div");
        item.className = "menu-item";

        const nameSpan = document.createElement("span");
        nameSpan.className = "menu-name";
        nameSpan.textContent = menu;

        const count = heartCounts[menu] || 0;
        const btn = document.createElement("button");
        btn.type = "button";
        btn.dataset.menu = menu;
        btn.className = count > 0 ? "heart-btn liked" : "heart-btn";
        btn.textContent = `❤️ ${count}`;
        btn.addEventListener("click", () => incrementHeart(menu));

        item.append(nameSpan, btn);
        listEl.append(item);
      });
    }

    /**
     * 최근 4주(28일) 급식을 1주씩 나누어 API에서 받아 Firestore에 저장
     */
    async function syncLast4Weeks() {
      if (isSyncing) return;
      isSyncing = true;
      const syncBtn = document.getElementById("sync-4weeks-btn");
      syncBtn.disabled = true;
      syncBtn.textContent = "⏳ 동기화 중…";

      let syncedCount = 0;
      try {
        for (let week = 0; week < 4; week++) {
          const endDate = new Date(Date.now() - 7 * week * DAY_MS);
          const startDate = new Date(endDate.getTime() - 6 * DAY_MS);

          const params = new URLSearchParams({
            Type: "json",
            ATPT_OFCDC_SC_CODE,
            SD_SCHUL_CODE,
            MMEAL_SC_CODE,
            MLSV_FROM_YMD: stripHyphens(getKoreanDateStr(startDate)),
            MLSV_TO_YMD: stripHyphens(getKoreanDateStr(endDate)),
          });

          const res = await fetch(`${NEIS_URL}?${params}`);
          const data = await res.json();
          if (!data.mealServiceDietInfo) continue;

          const rows = data.mealServiceDietInfo[1].row;
          for (const row of rows) {
            const menus = parseMenus(row.DDISH_NM);
            const calInfo = row.CAL_INFO || "칼로리 정보 없음";
            await saveMealToServer(row.MLSV_YMD, menus, calInfo);
            syncedCount++;
          }
        }
        renderFreqTop10();
        syncBtn.textContent = `✅ 완료 (${syncedCount}일 저장)`;
        setTimeout(() => {
          syncBtn.textContent = "🔄 4주 급식 동기화";
          syncBtn.disabled = false;
          isSyncing = false;
        }, 1800);
      } catch (err) {
        console.error("4주 급식 동기화 오류:", err);
        syncBtn.textContent = "⚠️ 동기화 재시도";
        syncBtn.disabled = false;
        isSyncing = false;
      }
    }

    /**
     * 공통 가로 막대그래프 렌더링 (1~3위 금/은/동 배지)
     */
    function renderBarChart(container, summaryHtml, entries, unitLabel) {
      const maxCount = entries[0][1];
      let html = `
        <div class="stats-summary">${summaryHtml}</div>
        <div class="bar-list">
      `;

      entries.forEach(([menu, count], idx) => {
        const rank = idx + 1;
        const widthPct = maxCount > 0 ? Math.round((count / maxCount) * 100) : 0;

        let badgeClass = "rank-badge";
        let badgeText = rank;
        let barClass = "bar-fill";

        if (rank === 1) { badgeClass += " gold"; badgeText = "🥇"; barClass += " gold-bar"; }
        else if (rank === 2) { badgeClass += " silver"; badgeText = "🥈"; }
        else if (rank === 3) { badgeClass += " bronze"; badgeText = "🥉"; }

        html += `
          <div class="bar-row">
            <div class="bar-label">
              <span class="bar-rank-name">
                <span class="${badgeClass}">${badgeText}</span>
                <span>${menu}</span>
              </span>
              <span class="bar-count">${count}${unitLabel}</span>
            </div>
            <div class="bar-track">
              <div class="${barClass}" data-width="${widthPct}%"></div>
            </div>
          </div>
        `;
      });

      html += `</div>`;
      container.innerHTML = html;

      requestAnimationFrame(() => {
        container.querySelectorAll(".bar-fill").forEach((bar) => {
          bar.style.width = bar.dataset.width;
        });
      });
    }

    /**
     * 탭 2: 서버에 저장된 급식 기록 기준 '최근 4주 TOP 10' 렌더링
     */
    function renderFreqTop10() {
      const container = document.getElementById("freq-content");
      const cutoffKey = stripHyphens(getKoreanDateStr(new Date(Date.now() - 27 * DAY_MS)));
      const mealList = Object.values(savedMeals).filter((m) => m.day >= cutoffKey);

      if (mealList.length === 0) {
        container.innerHTML = `
          <div class="status-box">
            <span class="emoji">⛄</span>
            서버에 저장된 최근 4주 급식 기록이 없습니다.<br>
            위의 <strong>[🔄 4주 급식 동기화]</strong> 버튼을 눌러 급식 데이터를 저장해 주세요!
          </div>
        `;
        return;
      }

      const menuFreq = {};
      mealList.forEach((meal) => {
        new Set(meal.menus || []).forEach((menu) => {
          menuFreq[menu] = (menuFreq[menu] || 0) + 1;
        });
      });

      const top10 = Object.entries(menuFreq)
        .sort((a, b) => b[1] - a[1] || a[0].localeCompare(b[0], "ko"))
        .slice(0, 10);

      renderBarChart(
        container,
        `🎄 서버에 저장된 최근 4주 급식일은 총 <strong>${mealList.length}일</strong>입니다.`,
        top10,
        "일"
      );
    }

    /**
     * 탭 3: 서버에 저장된 누적 하트 기준 '인기 메뉴 하트 TOP 10' 렌더링
     */
    function renderHeartTop10() {
      const container = document.getElementById("hearts-content");
      const entries = Object.entries(heartCounts)
        .filter(([, count]) => count > 0)
        .sort((a, b) => b[1] - a[1] || a[0].localeCompare(b[0], "ko"))
        .slice(0, 10);

      if (entries.length === 0) {
        container.innerHTML = `
          <div class="status-box">
            <span class="emoji">❤️</span>
            아직 서버에 저장된 하트가 없습니다.<br>
            <strong>날짜별 급식</strong> 탭에서 좋아하는 메뉴에 하트를 눌러 보세요!
          </div>
        `;
        return;
      }

      const totalHearts = Object.values(heartCounts).reduce((acc, v) => acc + v, 0);
      renderBarChart(
        container,
        `❤️ 지금까지 서버에 모인 하트는 총 <strong>${totalHearts}개</strong>입니다.`,
        entries,
        "개"
      );
    }

    // 앱 초기화
    window.addEventListener("DOMContentLoaded", () => {
      createSnowflakes();

      document.getElementById("tab-daily").addEventListener("click", () => switchTab("daily"));
      document.getElementById("tab-freq").addEventListener("click", () => switchTab("freq"));
      document.getElementById("tab-hearts").addEventListener("click", () => switchTab("hearts"));
      document.getElementById("sync-4weeks-btn").addEventListener("click", syncLast4Weeks);

      const dateInput = document.getElementById("date-input");
      const todayStr = getKoreanDateStr();
      dateInput.value = todayStr;
      dateInput.addEventListener("change", (e) => {
        if (e.target.value) loadDailyMeal(e.target.value);
      });

      initFirebase().then(() => {
        loadDailyMeal(todayStr);
      });
    });
  </script>
</body>
</html>
