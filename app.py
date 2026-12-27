<!DOCTYPE html>
<html lang="ro">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no" />
  <title>Activity de Gașcă — Final</title>
  <style>
    :root {
      --bg: #0e121a;
      --card: #171d2b;
      --card-2: #20283b;
      --text: #f5f7fc;
      --muted: #9aa5bc;
      --accent: #ff5c77;
      --accent-2: #ffb84d;
      --mystery: #9b7bff;
      --ok: #2ecc71;
      --warn: #ff4d4d;
      --border: rgba(255,255,255,0.1);
      --radius: 18px;
    }
    * { box-sizing: border-box; -webkit-tap-highlight-color: transparent; }
    body {
      margin: 0;
      font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
      background: radial-gradient(circle at top, #212a42 0%, var(--bg) 62%);
      color: var(--text);
      min-height: 100dvh;
      display: flex;
      justify-content: center;
      padding: 16px;
    }
    .app {
      width: 100%;
      max-width: 700px;
      display: flex;
      flex-direction: column;
      gap: 14px;
    }
    header {
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 10px;
      flex-wrap: wrap;
    }
    h1 {
      margin: 0;
      font-size: 1.32rem;
      letter-spacing: -0.02em;
      display: flex;
      align-items: center;
      gap: 8px;
    }
    .badges { display: flex; gap: 8px; align-items: center; }
    .pill {
      background: var(--card);
      border: 1px solid var(--border);
      color: var(--muted);
      font-size: 0.78rem;
      padding: 6px 10px;
      border-radius: 999px;
    }
    .panel {
      background: var(--card);
      border: 1px solid var(--border);
      border-radius: var(--radius);
      padding: 18px;
      box-shadow: 0 14px 32px rgba(0,0,0,0.32);
    }
    .grid-2 {
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(210px, 1fr));
      gap: 12px;
    }
    label {
      display: block;
      font-size: 0.82rem;
      color: var(--muted);
      margin-bottom: 6px;
    }
    input, select {
      width: 100%;
      background: var(--card-2);
      border: 1px solid var(--border);
      color: var(--text);
      border-radius: 12px;
      padding: 11px 12px;
      font-size: 0.95rem;
      outline: none;
    }
    .btn {
      border: 0;
      border-radius: 14px;
      padding: 13px 16px;
      font-size: 1rem;
      font-weight: 700;
      cursor: pointer;
      color: #fff;
      background: linear-gradient(135deg, var(--accent), #ff8552);
      transition: transform 0.08s ease, opacity 0.15s ease;
    }
    .btn:active { transform: scale(0.98); }
    .btn-secondary {
      background: var(--card-2);
      color: var(--text);
      border: 1px solid var(--border);
    }
    .btn-ok { background: linear-gradient(135deg, #27ae60, #2ecc71); }
    .btn-skip { background: #374158; }
    .row { display: flex; gap: 10px; flex-wrap: wrap; }
    .row > * { flex: 1 1 140px; }

    .scoreboard {
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(120px, 1fr));
      gap: 10px;
    }
    .team-box {
      background: var(--card-2);
      border: 2px solid transparent;
      border-radius: 14px;
      padding: 10px 12px;
      text-align: center;
    }
    .team-box.active {
      border-color: var(--accent-2);
      box-shadow: 0 0 0 3px rgba(255,184,77,0.16);
    }
    .team-name {
      font-size: 0.85rem;
      color: var(--muted);
      white-space: nowrap;
      overflow: hidden;
      text-overflow: ellipsis;
    }
    .team-score { font-size: 1.5rem; font-weight: 800; margin-top: 2px; }

    .timer-wrap {
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 12px;
      margin-bottom: 10px;
    }
    .timer {
      font-size: 2.2rem;
      font-weight: 900;
      font-variant-numeric: tabular-nums;
    }
    .timer.danger { color: var(--warn); }
    .bar {
      height: 10px;
      background: var(--card-2);
      border-radius: 999px;
      overflow: hidden;
      margin-bottom: 14px;
    }
    .bar > div {
      height: 100%;
      width: 100%;
      background: linear-gradient(90deg, var(--ok), var(--accent-2));
      transition: width 0.25s linear;
    }
    .bar.danger > div { background: var(--warn); }

    .card-stage {
      text-align: center;
      padding: 24px 16px;
      background: var(--card-2);
      border: 1px solid var(--border);
      border-radius: 16px;
      margin-bottom: 14px;
      position: relative;
    }
    .card-stage.mystery {
      border-color: rgba(155,123,255,0.65);
      box-shadow: inset 0 0 0 1px rgba(155,123,255,0.25);
    }
    .tags {
      display: flex;
      justify-content: center;
      gap: 8px;
      flex-wrap: wrap;
      margin-bottom: 10px;
    }
    .mode-badge {
      display: inline-block;
      padding: 6px 12px;
      border-radius: 999px;
      font-size: 0.88rem;
      font-weight: 700;
      background: rgba(255,184,77,0.16);
      color: var(--accent-2);
    }
    .mystery-badge {
      display: inline-block;
      padding: 6px 12px;
      border-radius: 999px;
      font-size: 0.84rem;
      font-weight: 700;
      background: rgba(155,123,255,0.22);
      color: #d6c8ff;
    }
    .word {
      font-size: clamp(1.65rem, 5.2vw, 2.55rem);
      font-weight: 900;
      line-height: 1.15;
      margin: 6px 0;
    }
    .pts { color: var(--muted); font-size: 0.92rem; }
    .hidden { display: none !important; }
    .small { font-size: 0.84rem; color: var(--muted); }
    canvas#confetti {
      position: fixed;
      inset: 0;
      pointer-events: none;
      z-index: 50;
    }
  </style>
</head>
<body>
  <canvas id="confetti" class="hidden"></canvas>
  <div class="app">
    <header>
      <h1>🎲 Activity de Gașcă</h1>
      <div class="badges">
        <span class="pill" id="deckInfo">0 cuvinte</span>
        <button class="pill" id="soundToggle" style="cursor:pointer;" type="button">🔊 Sunet: ON</button>
      </div>
    </header>

    <!-- SETUP -->
    <section class="panel" id="setupView">
      <div class="grid-2" style="margin-bottom: 12px;">
        <div>
          <label for="teamCount">Număr de echipe</label>
          <select id="teamCount">
            <option value="2" selected>2 echipe</option>
            <option value="3">3 echipe</option>
            <option value="4">4 echipe</option>
          </select>
        </div>
        <div>
          <label for="targetScore">Scor țintă</label>
          <select id="targetScore">
            <option value="15">15 puncte (rapid)</option>
            <option value="25" selected>25 puncte (standard)</option>
            <option value="40">40 puncte (lung)</option>
          </select>
        </div>
        <div>
          <label for="roundTime">Durată rundă</label>
          <select id="roundTime">
            <option value="45">45 secunde</option>
            <option value="60" selected>60 secunde</option>
            <option value="90">90 secunde</option>
          </select>
        </div>
        <div>
          <label for="difficulty">Dificultate</label>
          <select id="difficulty">
            <option value="all" selected>Toate nivelurile</option>
            <option value="easy">Ușor (3 pct)</option>
            <option value="medium">Mediu (4 pct)</option>
            <option value="hard">Greu / Amuzant (5 pct)</option>
          </select>
        </div>
      </div>

      <div class="grid-2" id="teamInputs" style="margin-bottom: 14px;"></div>

      <div class="row" style="margin-bottom: 10px;">
        <button class="btn" id="startGameBtn" type="button">Pornește jocul</button>
        <button class="btn btn-secondary" id="resetSaveBtn" type="button">Resetează salvarea</button>
      </div>
      <div class="small">Regulă Mister: cartonașele marcate 🔮 Mister oferă +2 puncte bonus dacă sunt ghicite.</div>
    </section>

    <!-- GAME -->
    <section class="panel hidden" id="gameView">
      <div class="scoreboard" id="scoreboard" style="margin-bottom: 14px;"></div>

      <div class="timer-wrap">
        <div>
          <div class="small">Rândul echipei (Misterul turei: explicatorul)</div>
          <div style="font-weight:800;font-size:1.12rem" id="activeTeamLabel">-</div>
        </div>
        <div class="timer" id="timerText">60</div>
      </div>
      <div class="bar" id="timerBar"><div></div></div>

      <div class="card-stage" id="cardStage">
        <div class="tags">
          <span class="mode-badge" id="modeBadge">💬 Descrie</span>
          <span class="mystery-badge hidden" id="mysteryBadge">🔮 Mister (+2 bonus)</span>
        </div>
        <div class="word" id="wordText">Apasă „Start rundă”</div>
        <div class="pts" id="ptsText">Pregătiți cronometrul</div>
      </div>

      <div class="row" id="preRoundControls">
        <button class="btn btn-ok" id="startRoundBtn" type="button">Start rundă</button>
        <button class="btn btn-secondary" id="backSetupBtn" type="button">Setări</button>
      </div>

      <div class="row hidden" id="inRoundControls">
        <button class="btn btn-ok" id="guessedBtn" type="button">✓ Ghicit</button>
        <button class="btn btn-skip" id="passBtn" type="button">↷ Pass</button>
        <button class="btn btn-secondary" id="stopRoundBtn" type="button">Oprește</button>
      </div>
    </section>

    <!-- WIN -->
    <section class="panel hidden" id="winView" style="text-align:center;">
      <div style="font-size:2.4rem;">🏆</div>
      <h2 id="winnerTitle" style="margin:8px 0 6px;">Victorie!</h2>
      <p class="small" id="finalStandings" style="margin-bottom:16px;"></p>
      <div class="row">
        <button class="btn btn-ok" id="playAgainBtn" type="button">Joacă din nou</button>
        <button class="btn btn-secondary" id="winToSetupBtn" type="button">Schimbă echipele</button>
      </div>
    </section>
  </div>

  <script>
    const STORAGE_KEY = "activity_de_gasca_v1";
    const WORDS = [
      // Easy (3)
      { w: "Pizza", d: "easy", p: 3 }, { w: "Bicicletă", d: "easy", p: 3 }, { w: "Umbrelă", d: "easy", p: 3 },
      { w: "Telefon", d: "easy", p: 3 }, { w: "Câine", d: "easy", p: 3 }, { w: "Soare", d: "easy", p: 3 },
      { w: "Chitară", d: "easy", p: 3 }, { w: "Cafenea", d: "easy", p: 3 }, { w: "Tren", d: "easy", p: 3 },
      { w: "Cheie", d: "easy", p: 3 }, { w: "Ochelari", d: "easy", p: 3 }, { w: "Plajă", d: "easy", p: 3 },
      { w: "Minge", d: "easy", p: 3 }, { w: "Periuță de dinți", d: "easy", p: 3 }, { w: "Tort", d: "easy", p: 3 },
      { w: "Lift", d: "easy", p: 3 }, { w: "Ceas", d: "easy", p: 3 }, { w: "Avion", d: "easy", p: 3 },
      { w: "Pașaport", d: "easy", p: 3 }, { w: "Lanternă", d: "easy", p: 3 },
      // Medium (4)
      { w: "Pompier", d: "medium", p: 4 }, { w: "Carantină", d: "medium", p: 4 }, { w: "Bumerang", d: "medium", p: 4 },
      { w: "Labirint", d: "medium", p: 4 }, { w: "Busolă", d: "medium", p: 4 }, { w: "Cameleon", d: "medium", p: 4 },
      { w: "Camping", d: "medium", p: 4 }, { w: "Submarin", d: "medium", p: 4 }, { w: "Astronaut", d: "medium", p: 4 },
      { w: "Alpinist", d: "medium", p: 4 }, { w: "Acvariu", d: "medium", p: 4 }, { w: "Baterie externă", d: "medium", p: 4 },
      { w: "Oglindă retrovizoare", d: "medium", p: 4 }, { w: "Parcare laterală", d: "medium", p: 4 },
      { w: "Cutie de viteze", d: "medium", p: 4 }, { w: "Ștergătoare", d: "medium", p: 4 },
      // Hard / Funny (5)
      { w: "Îți sună alarma de 5 ori", d: "hard", p: 5 }, { w: "Când uiți parola chiar la casă", d: "hard", p: 5 },
      { w: "Grătarul care nu se aprinde", d: "hard", p: 5 }, { w: "Sărbători în familie", d: "hard", p: 5 },
      { w: "Trafic bară la bară luni dimineața", d: "hard", p: 5 }, { w: "Când cazi pe gheață cu stil", d: "hard", p: 5 },
      { w: "Mesaj trimis pe grupul greșit", d: "hard", p: 5 }, { w: "Dejà vu", d: "hard", p: 5 },
      { w: "Ședință care putea fi un email", d: "hard", p: 5 }, { w: "Când se termină bateria la 1%", d: "hard", p: 5 }
    ];

    const MODES = [
      { icon: "💬", name: "Descrie" },
      { icon: "🎭", name: "Mimează" },
      { icon: "🎨", name: "Desenează" }
    ];

    const $ = (id) => document.getElementById(id);
    $("deckInfo").textContent = `${WORDS.length} cuvinte`;

    let soundOn = true;
    let state = {
      teams: [],
      activeTeam: 0,
      target: 25,
      duration: 60,
      remaining: 60,
      timerId: null,
      inRound: false,
      used: [],
      currentCard: null
    };

    function escapeHtml(s) {
      return String(s).replace(/[&<>"']/g, (c) => ({
        "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;"
      }[c]));
    }

    function saveState() {
      try {
        localStorage.setItem(STORAGE_KEY, JSON.stringify({
          soundOn,
          target: state.target,
          duration: state.duration,
          difficulty: $("difficulty").value,
          teamCount: Number($("teamCount").value),
          teams: state.teams,
          activeTeam: state.activeTeam
        }));
      } catch (_) {}
    }

    function loadState() {
      try {
        const raw = localStorage.getItem(STORAGE_KEY);
        if (!raw) return null;
        return JSON.parse(raw);
      } catch (_) { return null; }
    }

    function renderTeamInputs(savedNames = []) {
      const count = Number($("teamCount").value);
      const wrap = $("teamInputs");
      wrap.innerHTML = "";
      for (let i = 0; i < count; i++) {
        const val = savedNames[i] || `Echipa ${i + 1}`;
        const div = document.createElement("div");
        div.innerHTML = `<label>Echipa ${i + 1}</label><input type="text" data-team value="${escapeHtml(val)}" maxlength="22" />`;
        wrap.appendChild(div);
      }
    }

    const saved = loadState();
    if (saved) {
      soundOn = saved.soundOn !== false;
      if (saved.teamCount) $("teamCount").value = String(saved.teamCount);
      if (saved.target) $("targetScore").value = String(saved.target);
      if (saved.duration) $("roundTime").value = String(saved.duration);
      if (saved.difficulty) $("difficulty").value = saved.difficulty;
      renderTeamInputs((saved.teams || []).map((t) => t.name));
    } else {
      renderTeamInputs();
    }
    $("soundToggle").textContent = soundOn ? "🔊 Sunet: ON" : "🔇 Sunet: OFF";

    $("teamCount").addEventListener("change", () => renderTeamInputs());
    $("soundToggle").addEventListener("click", () => {
      soundOn = !soundOn;
      $("soundToggle").textContent = soundOn ? "🔊 Sunet: ON" : "🔇 Sunet: OFF";
      saveState();
    });

    function beep(freq = 660, ms = 180) {
      if (!soundOn) return;
      try {
        const ctx = new (window.AudioContext || window.webkitAudioContext)();
        const osc = ctx.createOscillator();
        const gain = ctx.createGain();
        osc.type = "sine";
        osc.frequency.value = freq;
        gain.gain.value = 0.08;
        osc.connect(gain);
        gain.connect(ctx.destination);
        osc.start();
        setTimeout(() => { osc.stop(); ctx.close(); }, ms);
      } catch (_) {}
    }

    function pickCard() {
      const diff = $("difficulty").value;
      const usedSet = new Set(state.used);
      let pool = WORDS.filter((item, idx) => !usedSet.has(idx) && (diff === "all" || item.d === diff));
      if (pool.length === 0) {
        state.used = [];
        pool = WORDS.filter((item) => diff === "all" || item.d === diff);
      }
      const chosen = pool[Math.floor(Math.random() * pool.length)];
      const globalIdx = WORDS.indexOf(chosen);
      state.used.push(globalIdx);
      const mode = MODES[Math.floor(Math.random() * MODES.length)];
      const isMystery = Math.random() < 0.22;
      const totalPts = chosen.p + (isMystery ? 2 : 0);
      return { ...chosen, mode, isMystery, totalPts };
    }

    function renderScoreboard() {
      const sb = $("scoreboard");
      sb.innerHTML = "";
      state.teams.forEach((t, idx) => {
        const el = document.createElement("div");
        el.className = "team-box" + (idx === state.activeTeam ? " active" : "");
        el.innerHTML = `<div class="team-name">${escapeHtml(t.name)}</div><div class="team-score">${t.score}</div>`;
        sb.appendChild(el);
      });
      $("activeTeamLabel").textContent = state.teams[state.activeTeam]?.name || "-";
    }

    function setCardUI(card) {
      state.currentCard = card;
      $("modeBadge").textContent = `${card.mode.icon} ${card.mode.name}`;
      $("mysteryBadge").classList.toggle("hidden", !card.isMystery);
      $("cardStage").classList.toggle("mystery", card.isMystery);
      $("wordText").textContent = card.w;
      $("ptsText").textContent = card.isMystery
        ? `${card.p} pct + 2 bonus Mister = ${card.totalPts} pct • Țintă: ${state.target}`
        : `${card.p} puncte • Țintă: ${state.target}`;
    }

    function startGame() {
      const inputs = [...document.querySelectorAll("[data-team]")];
      state.teams = inputs.map((inp, i) => ({ name: inp.value.trim() || `Echipa ${i + 1}`, score: 0 }));
      state.activeTeam = 0;
      state.target = Number($("targetScore").value);
      state.duration = Number($("roundTime").value);
      state.remaining = state.duration;
      state.used = [];
      state.currentCard = null;

      $("setupView").classList.add("hidden");
      $("winView").classList.add("hidden");
      $("gameView").classList.remove("hidden");
      $("mysteryBadge").classList.add("hidden");
      $("cardStage").classList.remove("mystery");
      $("wordText").textContent = "Apasă „Start rundă”";
      $("ptsText").textContent = "Pregătiți cronometrul";
      $("timerText").textContent = state.duration;
      $("timerBar").firstElementChild.style.width = "100%";
      renderScoreboard();
      saveState();
    }

    function startRound() {
      state.inRound = true;
      state.remaining = state.duration;
      $("preRoundControls").classList.add("hidden");
      $("inRoundControls").classList.remove("hidden");
      setCardUI(pickCard());
      updateTimerUI();

      clearInterval(state.timerId);
      state.timerId = setInterval(() => {
        state.remaining -= 1;
        updateTimerUI();
        if (state.remaining <= 5 && state.remaining > 0) beep(880, 90);
        if (state.remaining <= 0) {
          beep(420, 420);
          endRound();
        }
      }, 1000);
    }

    function updateTimerUI() {
      $("timerText").textContent = state.remaining;
      const pct = Math.max(0, (state.remaining / state.duration) * 100);
      $("timerBar").firstElementChild.style.width = pct + "%";
      const danger = state.remaining <= 10;
      $("timerText").classList.toggle("danger", danger);
      $("timerBar").classList.toggle("danger", danger);
    }

    function endRound() {
      clearInterval(state.timerId);
      state.inRound = false;
      $("inRoundControls").classList.add("hidden");
      $("preRoundControls").classList.remove("hidden");
      $("mysteryBadge").classList.add("hidden");
      $("cardStage").classList.remove("mystery");

      const winner = state.teams.find((t) => t.score >= state.target);
      if (winner) {
        showWin();
        return;
      }
      state.activeTeam = (state.activeTeam + 1) % state.teams.length;
      renderScoreboard();
      saveState();
      $("wordText").textContent = "Runda s-a încheiat";
      $("ptsText").textContent = `Urmează: ${state.teams[state.activeTeam].name}`;
    }

    function showWin() {
      $("gameView").classList.add("hidden");
      $("winView").classList.remove("hidden");
      const sorted = [...state.teams].sort((a, b) => b.score - a.score);
      $("winnerTitle").textContent = `Victorie: ${sorted[0].name}!`;
      $("finalStandings").textContent = sorted.map((t, i) => `${i + 1}. ${t.name} — ${t.score} pct`).join(" • ");
      launchConfetti();
    }

    function launchConfetti() {
      const canvas = $("confetti");
      const ctx = canvas.getContext("2d");
      canvas.width = window.innerWidth;
      canvas.height = window.innerHeight;
      canvas.classList.remove("hidden");
      const pieces = Array.from({ length: 100 }, () => ({
        x: Math.random() * canvas.width,
        y: Math.random() * -canvas.height,
        r: 4 + Math.random() * 6,
        vy: 2 + Math.random() * 4,
        c: ["#ff5c77", "#ffb84d", "#2ecc71", "#9b7bff"][Math.floor(Math.random() * 4)]
      }));
      let frames = 0;
      function tick() {
        ctx.clearRect(0, 0, canvas.width, canvas.height);
        pieces.forEach((p) => {
          p.y += p.vy;
          ctx.fillStyle = p.c;
          ctx.fillRect(p.x, p.y, p.r, p.r * 0.7);
        });
        frames++;
        if (frames < 190) requestAnimationFrame(tick);
        else canvas.classList.add("hidden");
      }
      tick();
    }

    $("startGameBtn").addEventListener("click", startGame);
    $("startRoundBtn").addEventListener("click", startRound);
    $("stopRoundBtn").addEventListener("click", endRound);
    $("guessedBtn").addEventListener("click", () => {
      if (!state.inRound || !state.currentCard) return;
      state.teams[state.activeTeam].score += state.currentCard.totalPts;
      beep(980, 110);
      renderScoreboard();
      saveState();
      if (state.teams[state.activeTeam].score >= state.target) {
        endRound();
        return;
      }
      setCardUI(pickCard());
    });
    $("passBtn").addEventListener("click", () => {
      if (!state.inRound) return;
      beep(520, 90);
      setCardUI(pickCard());
    });
    $("backSetupBtn").addEventListener("click", () => {
      clearInterval(state.timerId);
      state.inRound = false;
      $("gameView").classList.add("hidden");
      $("setupView").classList.remove("hidden");
    });
    $("playAgainBtn").addEventListener("click", startGame);
    $("winToSetupBtn").addEventListener("click", () => {
      $("winView").classList.add("hidden");
      $("setupView").classList.remove("hidden");
    });
    $("resetSaveBtn").addEventListener("click", () => {
      try { localStorage.removeItem(STORAGE_KEY); } catch (_) {}
      $("teamCount").value = "2";
      $("targetScore").value = "25";
      $("roundTime").value = "60";
      $("difficulty").value = "all";
      renderTeamInputs();
    });
  </script>
</body>
</html>
