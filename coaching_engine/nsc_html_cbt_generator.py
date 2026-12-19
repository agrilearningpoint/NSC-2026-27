#!/usr/bin/env python3
"""
NSC 2026-27 Trainee Agriculture — Offline Bilingual (EN + Hindi) HTML CBT Generator
AGRI QUIZ WORLD · By Satyam Sir & Team
Theme: Interactive Coaching Blue (#1D4ED8) + Orange (#EA580C) + Teal (#0D9488)
Marking: +1 Correct | -0.25 Wrong | 35/100 Minimum Qualifying Check
"""

import html
import json
from pathlib import Path
from typing import Any, Dict


def generate_nsc_cbt_html(test_data: Dict[str, Any], out_path: Path) -> None:
    title = test_data.get("title", "NSC 2026-27 CBT Test")
    day = test_data.get("day", 1)
    phase = test_data.get("phase", "NSC 2026-27 Batch")
    questions = test_data.get("questions", [])
    q_count = len(questions)
    dur_secs = int(test_data.get("duration_seconds", q_count * 54))
    dur_mins = max(1, round(dur_secs / 60))

    payload_json = json.dumps(questions, ensure_ascii=False).replace("</", "<\\/")

    doc = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{html.escape(title)} · NSC 2026-27 CBT</title>
<style>
  :root {{
    --blue: #1D4ED8; --blue-dark: #1E3A8A; --blue-soft: #EFF6FF;
    --orange: #EA580C; --orange-soft: #FFF7ED;
    --teal: #0D9488; --teal-soft: #F0FDFA;
    --purple: #6D28D9; --red: #DC2626; --green: #16A34A;
    --bg: #F8FAFC; --card: #FFFFFF; --text: #0F172A; --muted: #475569; --border: #CBD5E1;
  }}
  * {{ box-sizing: border-box; }}
  body {{ margin: 0; font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, 'Noto Sans Devanagari', sans-serif; background: var(--bg); color: var(--text); }}
  header {{
    background: linear-gradient(135deg, #0F172A 0%, #1E3A8A 65%, #1D4ED8 100%);
    color: #fff; padding: 12px 16px; border-bottom: 4px solid #F97316;
    display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 10px;
    position: sticky; top: 0; z-index: 50;
  }}
  .brand {{ font-size: 12px; font-weight: 800; letter-spacing: .06em; color: #FDBA74; text-transform: uppercase; }}
  .title {{ font-size: 16px; font-weight: 800; margin-top: 2px; }}
  .controls {{ display: flex; align-items: center; gap: 8px; flex-wrap: wrap; }}
  .pill {{ background: rgba(255,255,255,.14); border: 1px solid rgba(255,255,255,.28); padding: 5px 10px; border-radius: 999px; font-size: 13px; font-weight: 700; }}
  .btn {{ border: none; border-radius: 8px; padding: 8px 13px; font-size: 13px; font-weight: 700; cursor: pointer; transition: .15s; }}
  .btn-lang {{ background: #F97316; color: #fff; }}
  .btn-submit {{ background: #10B981; color: #fff; }}
  .btn-nav {{ background: var(--blue); color: #fff; }}
  .btn-outline {{ background: #fff; color: var(--blue-dark); border: 1.5px solid var(--blue); }}
  .btn-review {{ background: var(--purple); color: #fff; }}
  .layout {{ max-width: 1120px; margin: 16px auto; padding: 0 12px; display: grid; grid-template-columns: 1fr 290px; gap: 16px; }}
  @media (max-width: 860px) {{ .layout {{ grid-template-columns: 1fr; }} }}
  .card {{ background: var(--card); border: 1px solid var(--border); border-radius: 12px; padding: 18px; box-shadow: 0 2px 10px rgba(15,23,42,.05); }}
  .q-meta {{ display: flex; justify-content: space-between; align-items: center; gap: 8px; flex-wrap: wrap; margin-bottom: 12px; padding-bottom: 8px; border-bottom: 1.5px solid #E2E8F0; }}
  .sec-badge {{ background: var(--blue-soft); color: var(--blue-dark); font-size: 12px; font-weight: 800; padding: 4px 10px; border-radius: 999px; }}
  .mark-badge {{ background: var(--orange-soft); color: var(--orange); font-size: 12px; font-weight: 800; padding: 4px 10px; border-radius: 999px; }}
  .q-text {{ font-size: 17px; font-weight: 700; line-height: 1.5; margin-bottom: 14px; }}
  .opt {{
    display: flex; align-items: flex-start; gap: 10px; width: 100%; text-align: left;
    padding: 11px 13px; margin-bottom: 9px; border: 1.5px solid var(--border); border-radius: 10px;
    background: #fff; font-size: 15px; line-height: 1.4; cursor: pointer; color: var(--text);
  }}
  .opt:hover {{ border-color: var(--blue); background: var(--blue-soft); }}
  .opt.selected {{ border-color: var(--blue); background: #DBEAFE; font-weight: 700; }}
  .opt.correct {{ border-color: var(--green); background: #DCFCE7; font-weight: 700; }}
  .opt.wrong {{ border-color: var(--red); background: #FEE2E2; font-weight: 700; }}
  .opt-key {{ min-width: 26px; height: 26px; border-radius: 50%; background: #E2E8F0; color: var(--text); display: inline-flex; align-items: center; justify-content: center; font-weight: 800; font-size: 13px; flex-shrink: 0; }}
  .opt.selected .opt-key {{ background: var(--blue); color: #fff; }}
  .exp-box {{ display: none; margin-top: 12px; padding: 12px 14px; border-radius: 10px; background: var(--teal-soft); border-left: 4px solid var(--teal); font-size: 14.5px; line-height: 1.45; }}
  .nav-bar {{ display: flex; justify-content: space-between; gap: 8px; flex-wrap: wrap; margin-top: 16px; padding-top: 12px; border-top: 1px solid #E2E8F0; }}
  .palette {{ display: grid; grid-template-columns: repeat(5, 1fr); gap: 6px; margin-top: 10px; max-height: 360px; overflow-y: auto; }}
  .p-btn {{ padding: 7px 0; border-radius: 7px; border: 1px solid var(--border); background: #fff; font-weight: 700; font-size: 12.5px; cursor: pointer; }}
  .p-btn.cur {{ outline: 2.5px solid var(--orange); }}
  .p-btn.ans {{ background: var(--teal); color: #fff; border-color: var(--teal); }}
  .p-btn.rev {{ background: var(--purple); color: #fff; border-color: var(--purple); }}
  .p-btn.ok {{ background: var(--green); color: #fff; border-color: var(--green); }}
  .p-btn.bad {{ background: var(--red); color: #fff; border-color: var(--red); }}
  .summary {{ display: none; margin-bottom: 14px; background: linear-gradient(135deg, #EFF6FF, #F0FDFA); border: 2px solid var(--blue); border-radius: 12px; padding: 16px; }}
  .stats {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(120px, 1fr)); gap: 10px; margin-top: 10px; }}
  .stat {{ background: #fff; border: 1px solid var(--border); border-radius: 9px; padding: 10px; text-align: center; }}
  .stat-val {{ font-size: 20px; font-weight: 800; color: var(--blue-dark); }}
  .stat-lbl {{ font-size: 12px; color: var(--muted); font-weight: 700; }}
  footer {{ text-align: center; padding: 16px; font-size: 12.5px; color: var(--muted); font-weight: 600; }}
</style>
</head>
<body>
<header>
  <div>
    <div class="brand">AGRI QUIZ WORLD · NSC 2026–27 TRAINEE AGRICULTURE CBT · DAY {day}</div>
    <div class="title">{html.escape(title)}</div>
  </div>
  <div class="controls">
    <span class="pill" id="timer">⏱ {dur_mins:02d}:00</span>
    <span class="pill">+1 / −0.25</span>
    <button class="btn btn-lang" id="langBtn" onclick="toggleLang()">हिन्दी / EN</button>
    <button class="btn btn-submit" id="submitBtn" onclick="submitTest()">Submit CBT</button>
  </div>
</header>

<div class="layout">
  <div>
    <div class="summary" id="summaryBox"></div>
    <div class="card">
      <div class="q-meta">
        <span class="sec-badge" id="qCounter">Question 1 / {q_count}</span>
        <span class="mark-badge" id="qSection">{html.escape(phase)}</span>
      </div>
      <div class="q-text" id="qText"></div>
      <div id="optsWrap"></div>
      <div class="exp-box" id="expBox"></div>
      <div class="nav-bar">
        <button class="btn btn-outline" onclick="go(cur - 1)">← Previous</button>
        <button class="btn btn-outline" onclick="clearAns()">Clear</button>
        <button class="btn btn-review" onclick="toggleReview()">Mark Review</button>
        <button class="btn btn-nav" onclick="go(cur + 1)">Next →</button>
      </div>
    </div>
  </div>

  <div class="card">
    <div style="font-weight:800;font-size:14px;color:var(--blue-dark);">Question Palette ({q_count} Qs)</div>
    <div style="font-size:12px;color:var(--muted);margin-top:4px;">Teal: Answered · Purple: Review</div>
    <div class="palette" id="palette"></div>
    <button class="btn btn-outline" style="width:100%;margin-top:12px;" onclick="restartTest()">Reset / Retest</button>
  </div>
</div>

<footer>NSC 2026–27 Automated CBT Batch · Official +1 / −0.25 Pattern · AGRI QUIZ WORLD · By Satyam Sir &amp; Team</footer>

<script>
const QS = {payload_json};
const TOTAL_SECS = {dur_secs};
let cur = 0, lang = 'en', submitted = false, secsLeft = TOTAL_SECS;
let answers = new Array(QS.length).fill(null);
let reviews = new Array(QS.length).fill(false);

const timerEl = document.getElementById('timer');
let tHandle = setInterval(() => {{
  if (submitted) return;
  secsLeft = Math.max(0, secsLeft - 1);
  const m = String(Math.floor(secsLeft / 60)).padStart(2, '0');
  const s = String(secsLeft % 60).padStart(2, '0');
  timerEl.textContent = '⏱ ' + m + ':' + s;
  if (secsLeft === 0) submitTest();
}}, 1000);

function toggleLang() {{
  lang = lang === 'en' ? 'hi' : 'en';
  document.getElementById('langBtn').textContent = lang === 'en' ? 'हिन्दी में देखें' : 'Switch to English';
  render();
}}

function selectOpt(idx) {{
  if (submitted) return;
  answers[cur] = idx;
  render();
}}

function clearAns() {{
  if (submitted) return;
  answers[cur] = null;
  render();
}}

function toggleReview() {{
  if (submitted) return;
  reviews[cur] = !reviews[cur];
  render();
}}

function go(idx) {{
  if (idx < 0 || idx >= QS.length) return;
  cur = idx;
  render();
}}

function submitTest() {{
  if (submitted) return;
  submitted = true;
  let right = 0, wrong = 0, unatt = 0;
  QS.forEach((q, i) => {{
    if (answers[i] === null) unatt++;
    else if (answers[i] === q.a) right++;
    else wrong++;
  }});
  const score = (right * 1.0 - wrong * 0.25).toFixed(2);
  const pct = ((score / QS.length) * 100).toFixed(1);
  const status = parseFloat(pct) >= 35 ? 'QUALIFIED (≥35%)' : 'NEEDS REVISION (<35%)';
  const sum = document.getElementById('summaryBox');
  sum.style.display = 'block';
  sum.innerHTML = `
    <div style="font-size:17px;font-weight:800;color:var(--blue-dark);">NSC CBT Result · ${{status}}</div>
    <div class="stats">
      <div class="stat"><div class="stat-val">${{score}} / ${{QS.length}}</div><div class="stat-lbl">Net Score (+1/−0.25)</div></div>
      <div class="stat"><div class="stat-val" style="color:var(--green)">${{right}}</div><div class="stat-lbl">Correct</div></div>
      <div class="stat"><div class="stat-val" style="color:var(--red)">${{wrong}}</div><div class="stat-lbl">Wrong (−${{(wrong*0.25).toFixed(2)}})</div></div>
      <div class="stat"><div class="stat-val">${{unatt}}</div><div class="stat-lbl">Skipped</div></div>
      <div class="stat"><div class="stat-val">${{pct}}%</div><div class="stat-lbl">Percentage</div></div>
    </div>`;
  render();
}}

function restartTest() {{
  submitted = false; secsLeft = TOTAL_SECS; cur = 0;
  answers.fill(null); reviews.fill(false);
  document.getElementById('summaryBox').style.display = 'none';
  render();
}}

function render() {{
  const q = QS[cur];
  document.getElementById('qCounter').textContent = `Question ${{cur + 1}} / ${{QS.length}}`;
  document.getElementById('qSection').textContent = q.sec || 'NSC 2026-27 CBT';
  document.getElementById('qText').textContent = (lang === 'hi' && q.qh) ? q.qh : q.qe;
  const opts = (lang === 'hi' && q.oh && q.oh.length === 4) ? q.oh : q.oe;
  const wrap = document.getElementById('optsWrap');
  wrap.innerHTML = '';
  const keys = ['A', 'B', 'C', 'D'];
  opts.forEach((txt, i) => {{
    const btn = document.createElement('button');
    btn.className = 'opt';
    if (submitted) {{
      if (i === q.a) btn.classList.add('correct');
      else if (answers[cur] === i) btn.classList.add('wrong');
    }} else if (answers[cur] === i) {{
      btn.classList.add('selected');
    }}
    btn.onclick = () => selectOpt(i);
    btn.innerHTML = `<span class="opt-key">${{keys[i]}}</span><span>${{txt}}</span>`;
    wrap.appendChild(btn);
  }});
  const exp = document.getElementById('expBox');
  if (submitted) {{
    exp.style.display = 'block';
    const eTxt = (lang === 'hi' && q.eh) ? q.eh : q.ee;
    exp.innerHTML = `<strong>Solution (${{keys[q.a]}}):</strong> ${{eTxt}}`;
  }} else {{
    exp.style.display = 'none';
  }}
  const pal = document.getElementById('palette');
  pal.innerHTML = '';
  QS.forEach((item, i) => {{
    const b = document.createElement('button');
    b.className = 'p-btn' + (i === cur ? ' cur' : '');
    if (submitted) {{
      if (answers[i] === item.a) b.classList.add('ok');
      else if (answers[i] !== null) b.classList.add('bad');
    }} else {{
      if (reviews[i]) b.classList.add('rev');
      else if (answers[i] !== null) b.classList.add('ans');
    }}
    b.textContent = i + 1;
    b.onclick = () => go(i);
    pal.appendChild(b);
  }});
}}
render();
</script>
</body>
</html>
"""
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(doc, encoding="utf-8")
