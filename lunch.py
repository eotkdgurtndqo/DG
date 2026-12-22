<!DOCTYPE html>
<html lang="ko">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>두근두근 급식실 - 크리스마스 &amp; 서버 연동</title>
  <style>
    :root {
      --bg-dark: #0b261c;
      --bg-mid: #143d2d;
      --red: #c41e3a;
      --red-dark: #9e162d;
      --green: #165b33;
      --gold: #d4af37;
      --cream: #fffdf7;
      --text: #1f2937;
      --muted: #64748b;
      --border: #e5e7eb;
    }

    * { box-sizing: border-box; margin: 0; padding: 0; }

    body {
      font-family: system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
      background: linear-gradient(160deg, var(--bg-dark) 0%, var(--bg-mid) 60%, #0e2e22 100%);
      color: var(--text);
      min-height: 100vh;
      padding: 28px 16px 60px;
      position: relative;
      overflow-x: hidden;
    }

    /* 눈송이 배경 */
    .snow-layer {
      position: fixed;
      inset: 0;
      pointer-events: none;
      z-index: 0;
      overflow: hidden;
    }

    .snowflake {
      position: absolute;
      top: -20px;
      color: rgba(255, 255, 255, 0.75);
      user-select: none;
      animation: fall linear infinite;
    }

    @keyframes fall {
      to { transform: translateY(105vh) rotate(360deg); }
    }

    /* 상단 전구 장식 */
    .lights {
      display: flex;
      justify-content: center;
      gap: 18px;
      margin-bottom: 14px;
      position: relative;
      z-index: 1;
    }

    .bulb {
      width: 12px;
      height: 16px;
      border-radius: 50% 50% 60% 60%;
      animation: twinkle 1.8s infinite alternate;
    }

    .bulb:nth-child(3n+1) { background: #ff4d6d; box-shadow: 0 0 10px #ff4d6d; }
    .bulb:nth-child(3n+2) { background: #ffd166; box-shadow: 0 0 10px #ffd166; animation-delay: 0.6s; }
    .bulb:nth-child(3n)   { background: #52b788; box-shadow: 0 0 10px #52b788; animation-delay: 1.2s; }

    @keyframes twinkle {
      from { opacity: 0.55; transform: scale(0.92); }
      to   { opacity: 1; transform: scale(1.08); }
    }

    .container {
      max-width: 620px;
      margin: 0 auto;
      position: relative;
      z-index: 1;
    }

    header {
      text-align: center;
      color: #fff;
      margin-bottom: 18px;
    }

    header h1 {
      font-size: 1.8rem;
      font-weight: 800;
      text-shadow: 0 2px 8px rgba(0,0,0,0.35);
      margin-bottom: 6px;
    }

    header p {
      font-size: 0.92rem;
      color: #d8f3dc;
      margin-bottom: 10px;
    }

    .server-badge {
      display: inline-flex;
      align-items
