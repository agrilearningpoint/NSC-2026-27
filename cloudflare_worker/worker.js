/**
 * Dedicated Cloudflare Worker — NSC 2026-27 Trainee Agriculture (59-Day Automated CBT Engine)
 * AGRI QUIZ WORLD · By Satyam Sir & Team
 * Start Date: 2026-12-22 (Day 1) | End Date: 2027-02-18 (Day 59) | Exam: 2027-02-21 (Tentative)
 * Marking: +1 / -0.25 | Pattern: 100 Qs (70 Part I Agri + 30 Part II Aptitude) | 90 Min
 * Delivery: 100% English in Telegram, Zero Drive Links, Silent Auto-Pin on 08:30 AM Plan,
 *           Evergreen No-Timer Polls (<50 Qs) + Bilingual EN+HI HTML CBT (>=50 Qs HTML-only).
 */

const START_DATE_IST = "2026-12-22";
const TOTAL_DAYS = 59;
const REPO_RAW_BASE = "https://raw.githubusercontent.com/agrilearningpoint/NSC-2026-27/main";
const HTML_ONLY_THRESHOLD = 50;

function getIstDateString(now = new Date()) {
  const istMs = now.getTime() + 5.5 * 60 * 60 * 1000;
  return new Date(istMs).toISOString().slice(0, 10);
}

function getDayNumber(istDateStr) {
  const start = new Date(`${START_DATE_IST}T00:00:00Z`);
  const cur = new Date(`${istDateStr}T00:00:00Z`);
  return Math.floor((cur - start) / (24 * 60 * 60 * 1000)) + 1;
}

function slotFromCron(cron, scheduledTime) {
  const map = {
    "0 3 * * *": "0830",
    "0 4 * * *": "0930",
    "0 5 * * *": "1030",
    "0 9 * * *": "1430",
    "0 10 * * *": "1530",
    "0 12 * * *": "1730",
  };
  if (map[cron]) return map[cron];
  const d = scheduledTime ? new Date(scheduledTime) : new Date();
  const h = d.getUTCHours();
  return { 3: "0830", 4: "0930", 5: "1030", 9: "1430", 10: "1530", 12: "1730" }[h] || null;
}

async function tgCall(env, method, payload, retries = 4) {
  for (let a = 0; a < retries; a++) {
    const r = await fetch(`https://api.telegram.org/bot${env.TELEGRAM_BOT_TOKEN}/${method}`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(payload),
    });
    const data = await r.json();
    if (r.status === 429 && data?.parameters?.retry_after) {
      await new Promise((res) => setTimeout(res, (data.parameters.retry_after + 1) * 1000));
      continue;
    }
    return data;
  }
  return { ok: false, error: "Max retries exceeded" };
}

async function tgSendFileFromUrl(env, fileUrl, filename, caption, mime = "application/pdf") {
  const fr = await fetch(fileUrl);
  if (!fr.ok) throw new Error(`Missing asset ${fileUrl} (${fr.status})`);
  const blob = await fr.blob();
  const form = new FormData();
  form.append("chat_id", env.TELEGRAM_CHAT_ID);
  form.append("caption", caption);
  form.append("parse_mode", "HTML");
  form.append("document", new File([blob], filename, { type: mime }));
  const r = await fetch(`https://api.telegram.org/bot${env.TELEGRAM_BOT_TOKEN}/sendDocument`, { method: "POST", body: form });
  return r.json();
}

async function runSlot(env, dayNum, slot) {
  const sched = await (await fetch(`${REPO_RAW_BASE}/schedule/59_day_nsc_master_schedule.json`)).json();
  const dayObj = sched.days.find((d) => d.day === dayNum);
  if (!dayObj) return { ok: false, reason: `Day ${dayNum} not found` };

  if (slot === "0830") {
    const text =
      `🌿 <b>GOOD MORNING — NSC 2026–27 | DAY ${dayNum} OF ${TOTAL_DAYS}</b>\n` +
      `📅 <b>${dayObj.date} (${dayObj.weekday})</b> | <b>${dayObj.phase}</b>\n` +
      `━━━━━━━━━━━━━━━━━━━━━━\n` +
      `📋 <b>TODAY'S NSC CBT SCHEDULE (IST):</b>\n\n` +
      `🕤 <b>09:30 AM:</b> ${dayObj.slot_0930}\n` +
      `🕥 <b>10:30 AM:</b> ${dayObj.slot_1030}\n` +
      `🕝 <b>02:30 PM:</b> ${dayObj.slot_1430}\n` +
      `🕞 <b>03:30 PM:</b> ${dayObj.slot_1530}\n` +
      `🕠 <b>05:30 PM:</b> ${dayObj.slot_1730}\n\n` +
      `🎯 <b>Daily Target:</b> ${dayObj.daily_qs} Questions (+1 / -0.25 Official NSC Marking)\n` +
      `🌾 <b>AGRI QUIZ WORLD · By Satyam Sir &amp; Team</b>`;
    const res = await tgCall(env, "sendMessage", { chat_id: env.TELEGRAM_CHAT_ID, text, parse_mode: "HTML", disable_web_page_preview: true });
    const msgId = res && res.result && res.result.message_id;
    if (msgId) {
      await tgCall(env, "pinChatMessage", { chat_id: env.TELEGRAM_CHAT_ID, message_id: msgId, disable_notification: true });
    }
    return res;
  }

  const dayTag = `day${String(dayNum).padStart(2, "0")}`;
  if (dayNum <= 30 && (slot === "0930" || slot === "1430")) {
    const noteId = slot === "0930" ? dayObj.note_1 : dayObj.note_2;
    const label = slot === "0930" ? dayObj.slot_0930 : dayObj.slot_1430;
    const nextT = slot === "0930" ? "10:30 AM" : "03:30 PM";
    const caption =
      `📘 <b>NSC 2026–27 STUDY NOTE — ${noteId}</b>\n` +
      `<b>${label}</b>\n` +
      `⏰ Live Test (+1 / -0.25) + Bilingual HTML Retest starts at <b>${nextT} IST</b>.\n\n` +
      (slot === "0930" && dayObj.youtube_url_p1 ? `🎬 <b>Part I Video Class:</b> <a href="${dayObj.youtube_url_p1}">Watch on Agri Learning Point</a>\n\n` : (slot === "1430" && dayObj.youtube_url_p2 ? `🎬 <b>Part II Video Class:</b> <a href="${dayObj.youtube_url_p2}">Watch on Agri Learning Point</a>\n\n` : (dayObj.youtube_url ? `🎬 <b>Today's Video Class:</b> <a href="${dayObj.youtube_url}">Watch on Agri Learning Point</a>\n\n` : ""))) +
      `🌾 <i>AGRI QUIZ WORLD · By Satyam Sir &amp; Team</i>`;
    return tgSendFileFromUrl(env, `${REPO_RAW_BASE}/content/pdfs/${noteId}.pdf`, `${noteId}_NSC_2026_AgriQuizWorld.pdf`, caption, "application/pdf");
  }

  let testKey = null;
  if (dayNum <= 30) testKey = { "1030": "test1", "1530": "test2", "1730": "test3" }[slot] || null;
  else if (dayNum <= 40) testKey = { "0930": "pyq1", "1430": "pyq2", "1730": "rapid3" }[slot] || null;
  else if (dayNum <= 50) testKey = { "0930": "sec1", "1030": "boost2", "1430": "sec3", "1730": "mix4" }[slot] || null;
  else testKey = { "0930": "mock1", "1430": "mock2" }[slot] || null;

  if (!testKey) return { ok: true, skipped: true };

  const testData = await (await fetch(`${REPO_RAW_BASE}/content/tests/${dayTag}_${testKey}.json`)).json();
  const qCount = testData.questions.length;
  const durMins = Math.round((testData.duration_seconds || qCount * 54) / 60);
  const htmlUrl = `${REPO_RAW_BASE}/content/html/${dayTag}_${testKey}.html`;

  if (qCount >= HTML_ONLY_THRESHOLD) {
    const cap =
      `💻 <b>NSC 2026–27 OFFLINE CBT TEST (ENGLISH + HINDI)</b>\n` +
      `<b>${testData.title}</b>\n` +
      `📝 <b>Questions:</b> ${qCount} | ⏱️ <b>Duration:</b> ${durMins} Min | 🎯 <b>Marking:</b> +1 / -0.25\n` +
      `🌐 Instant English/Hindi Toggle + Detailed Bilingual Solutions.\n\n` +
      `🌾 <i>AGRI QUIZ WORLD · By Satyam Sir &amp; Team</i>`;
    return tgSendFileFromUrl(env, htmlUrl, `${dayTag}_${testKey}_NSC_CBT.html`, cap, "text/html");
  }

  await tgCall(env, "sendMessage", {
    chat_id: env.TELEGRAM_CHAT_ID,
    text: `📝 <b>NSC LIVE QUIZ — DAY ${dayNum}</b>\n<b>${testData.title}</b>\nQuestions: ${qCount} | Marking: +1 / -0.25 | No Poll Expiry\n\n🌾 <i>AGRI QUIZ WORLD · By Satyam Sir &amp; Team</i>`,
    parse_mode: "HTML",
  });
  for (let i = 0; i < qCount; i++) {
    const q = testData.questions[i];
    await tgCall(env, "sendPoll", {
      chat_id: env.TELEGRAM_CHAT_ID,
      question: `Q${i + 1}/${qCount}. ${q.qe}`.slice(0, 300),
      options: q.oe.map((o) => o.slice(0, 100)),
      type: "quiz",
      correct_option_id: q.a,
      explanation: (q.ee || "").slice(0, 200),
      is_anonymous: true,
    });
    if (i < qCount - 1) await new Promise((r) => setTimeout(r, 1600));
  }
  const reCap = `💻 <b>NSC OFFLINE CBT RETEST (EN + HINDI)</b>\n<b>${testData.title}</b>\nQuestions: ${qCount} | +1 / -0.25 | Re-attempt anytime.\n\n🌾 <i>AGRI QUIZ WORLD · By Satyam Sir &amp; Team</i>`;
  return tgSendFileFromUrl(env, htmlUrl, `${dayTag}_${testKey}_NSC_CBT.html`, reCap, "text/html");
}

export default {
  async scheduled(event, env, ctx) {
    const dayNum = getDayNumber(getIstDateString());
    if (dayNum < 1 || dayNum > TOTAL_DAYS) return;
    const slot = slotFromCron(event.cron, event.scheduledTime);
    if (slot) ctx.waitUntil(runSlot(env, dayNum, slot).catch((err) => console.error("NSC Scheduled Slot Error:", err)));
  },
  async fetch(request, env) {
    const url = new URL(request.url);
    const istDate = getIstDateString();
    const dayNum = getDayNumber(istDate);
    if (url.pathname === "/trigger") {
      const expected = env.TRIGGER_KEY || env.CBT_ACCESS_KEY || (env.TELEGRAM_BOT_TOKEN || "").slice(-10);
      const k = url.searchParams.get("k") || "";
      if (!expected || k !== expected) return Response.json({ ok: false, error: "Unauthorized" }, { status: 403 });
      const reqDay = parseInt(url.searchParams.get("day") || String(dayNum), 10);
      const reqSlot = url.searchParams.get("slot") || "";
      if (!reqSlot) return Response.json({ ok: false, error: "Missing slot param" }, { status: 400 });
      const result = await runSlot(env, reqDay, reqSlot);
      return Response.json({ ok: true, day: reqDay, slot: reqSlot, result });
    }
    return Response.json({
      service: "NSC 2026-27 Trainee Agriculture — 59-Day Automated CBT Worker",
      brand: "AGRI QUIZ WORLD · By Satyam Sir & Team",
      start_date_ist: START_DATE_IST,
      end_date_ist: "2027-02-18",
      today_ist: istDate,
      computed_day: dayNum,
      state: dayNum < 1 ? "ARMED_STANDBY" : dayNum <= TOTAL_DAYS ? "ACTIVE" : "COMPLETED",
    });
  },
};
