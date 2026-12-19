#!/usr/bin/env python3
"""
GitHub Actions Automated Coaching Runner — NSC 2026-27 Trainee Agriculture
AGRI QUIZ WORLD · By Satyam Sir & Team

Armed for auto-start on 2026-12-22 (Day 1) through 2027-02-18 (Day 59).
Mirrors cloudflare_worker/worker.js 1-to-1 with Telegram 429 flood-wait retry:
  - 100% English in all Telegram group messages, captions, and live polls.
  - Zero Google Drive links in the Telegram group.
  - Silent auto-pin on 08:30 AM IST Daily Target Plan.
  - Evergreen no-timer live polls (< 50 Qs) + Bilingual EN+HI HTML CBT.
  - HTML CBT ONLY + English summary caption (>= 50 Qs).
"""

import argparse
import datetime
import json
import os
import sys
import time
import urllib.error
import urllib.request
import uuid
from pathlib import Path
from typing import Any, Dict, Optional

START_DATE_IST = "2026-12-22"
TOTAL_DAYS = 59
HTML_ONLY_THRESHOLD = 50
REPO_ROOT = Path(__file__).resolve().parent.parent
UA = "Mozilla/5.0 (compatible; Google-Agent; +https://developers.google.com/crawling/docs/crawlers-fetchers/google-agent)"

CRON_TO_SLOT = {
    "0 3 * * *": "0830",
    "0 4 * * *": "0930",
    "0 5 * * *": "1030",
    "0 9 * * *": "1430",
    "0 10 * * *": "1530",
    "0 12 * * *": "1730",
}


def get_ist_now() -> datetime.datetime:
    return datetime.datetime.now(datetime.timezone.utc) + datetime.timedelta(hours=5, minutes=30)


def compute_day_number(ist_date_str: str) -> int:
    start = datetime.date.fromisoformat(START_DATE_IST)
    cur = datetime.date.fromisoformat(ist_date_str)
    return (cur - start).days + 1


def load_schedule() -> Dict[str, Any]:
    with open(REPO_ROOT / "schedule" / "59_day_nsc_master_schedule.json", encoding="utf-8") as f:
        return json.load(f)


def tg_json(token: str, method: str, payload: Dict[str, Any]) -> Dict[str, Any]:
    url = f"https://api.telegram.org/bot{token}/{method}"
    body = json.dumps(payload).encode("utf-8")
    for attempt in range(5):
        req = urllib.request.Request(url, data=body, headers={"Content-Type": "application/json", "User-Agent": UA})
        try:
            with urllib.request.urlopen(req, timeout=30) as resp:
                return json.loads(resp.read().decode("utf-8"))
        except urllib.error.HTTPError as e:
            err_body = e.read().decode("utf-8", errors="ignore")
            if e.code == 429:
                try:
                    retry_after = json.loads(err_body).get("parameters", {}).get("retry_after", 5)
                except Exception:
                    retry_after = 5
                time.sleep(min(int(retry_after) + 1, 60))
                continue
            raise RuntimeError(f"Telegram {method} HTTP {e.code}: {err_body}") from e
    raise RuntimeError(f"Telegram {method} exceeded retry attempts")


def tg_send_document(token: str, chat_id: str, file_path: Path, filename: str, caption: str, mime: str) -> Dict[str, Any]:
    boundary = f"----AgriQuizNSC{uuid.uuid4().hex}"
    file_bytes = file_path.read_bytes()
    parts = []
    for name, val in [("chat_id", chat_id), ("caption", caption), ("parse_mode", "HTML")]:
        parts.append(f"--{boundary}\r\nContent-Disposition: form-data; name=\"{name}\"\r\n\r\n{val}\r\n".encode("utf-8"))
    parts.append(
        f"--{boundary}\r\nContent-Disposition: form-data; name=\"document\"; filename=\"{filename}\"\r\nContent-Type: {mime}\r\n\r\n".encode("utf-8")
        + file_bytes
        + f"\r\n--{boundary}--\r\n".encode("utf-8")
    )
    body = b"".join(parts)
    url = f"https://api.telegram.org/bot{token}/sendDocument"
    for attempt in range(5):
        req = urllib.request.Request(
            url, data=body, headers={"Content-Type": f"multipart/form-data; boundary={boundary}", "User-Agent": UA}
        )
        try:
            with urllib.request.urlopen(req, timeout=60) as resp:
                return json.loads(resp.read().decode("utf-8"))
        except urllib.error.HTTPError as e:
            err_body = e.read().decode("utf-8", errors="ignore")
            if e.code == 429:
                time.sleep(6)
                continue
            raise RuntimeError(f"sendDocument HTTP {e.code}: {err_body}") from e
    raise RuntimeError("sendDocument exceeded retries")


def resolve_test_key(day_num: int, slot: str) -> Optional[str]:
    if day_num <= 30:
        return {"1030": "test1", "1530": "test2", "1730": "test3"}.get(slot)
    if day_num <= 40:
        return {"0930": "pyq1", "1430": "pyq2", "1730": "rapid3"}.get(slot)
    if day_num <= 50:
        return {"0930": "sec1", "1030": "boost2", "1430": "sec3", "1730": "mix4"}.get(slot)
    return {"0930": "mock1", "1430": "mock2"}.get(slot)


def execute_slot(day_num: int, slot: str, dry_run: bool = False) -> str:
    sched = load_schedule()
    day_obj = next((d for d in sched["days"] if d["day"] == day_num), None)
    if not day_obj:
        raise ValueError(f"Day {day_num} not found in schedule")

    token = os.environ.get("TELEGRAM_BOT_TOKEN", "")
    chat_id = os.environ.get("TELEGRAM_CHAT_ID", "")
    if not dry_run and (not token or not chat_id):
        raise RuntimeError("Missing TELEGRAM_BOT_TOKEN or TELEGRAM_CHAT_ID")

    if slot == "0830":
        text = (
            f"🌿 <b>GOOD MORNING — NSC 2026–27 | DAY {day_num} OF {TOTAL_DAYS}</b>\n"
            f"📅 <b>{day_obj['date']} ({day_obj['weekday']})</b> | <b>{day_obj['phase']}</b>\n"
            f"━━━━━━━━━━━━━━━━━━━━━━\n"
            f"📋 <b>TODAY'S NSC CBT SCHEDULE (IST):</b>\n\n"
            f"🕤 <b>09:30 AM:</b> {day_obj['slot_0930']}\n"
            f"🕥 <b>10:30 AM:</b> {day_obj['slot_1030']}\n"
            f"🕝 <b>02:30 PM:</b> {day_obj['slot_1430']}\n"
            f"🕞 <b>03:30 PM:</b> {day_obj['slot_1530']}\n"
            f"🕠 <b>05:30 PM:</b> {day_obj['slot_1730']}\n\n"
            f"🎯 <b>Daily Target:</b> {day_obj['daily_qs']} Questions (+1 / -0.25 Official NSC Marking)\n"
            f"🌾 <b>AGRI QUIZ WORLD · By Satyam Sir &amp; Team</b>"
        )
        if dry_run:
            return f"PLAN Day {day_num} (auto-pin)"
        res = tg_json(token, "sendMessage", {"chat_id": chat_id, "text": text, "parse_mode": "HTML", "disable_web_page_preview": True})
        msg_id = (res.get("result") or {}).get("message_id")
        if msg_id:
            tg_json(token, "pinChatMessage", {"chat_id": chat_id, "message_id": msg_id, "disable_notification": True})
        return f"SENT+PINNED Morning Plan Day {day_num}"

    day_tag = f"day{day_num:02d}"
    if day_num <= 30 and slot in ("0930", "1430"):
        note_id = day_obj["note_1"] if slot == "0930" else day_obj["note_2"]
        label = day_obj["slot_0930"] if slot == "0930" else day_obj["slot_1430"]
        next_t = "10:30 AM" if slot == "0930" else "03:30 PM"
        pdf_path = REPO_ROOT / "content" / "pdfs" / f"{note_id}.pdf"
        if not pdf_path.exists() or pdf_path.stat().st_size < 10_000:
            raise FileNotFoundError(f"Missing or invalid PDF: {pdf_path}")
        if dry_run:
            return f"PDF {note_id}.pdf ({pdf_path.stat().st_size // 1024} KB)"
        caption = (
            f"📘 <b>NSC 2026–27 STUDY NOTE — {note_id}</b>\n"
            f"<b>{label}</b>\n"
            f"⏰ Live Test (+1 / -0.25) + Bilingual HTML Retest starts at <b>{next_t} IST</b>.\n\n"
            f"🌾 <i>AGRI QUIZ WORLD · By Satyam Sir &amp; Team</i>"
        )
        tg_send_document(token, chat_id, pdf_path, f"{note_id}_NSC_2026_AgriQuizWorld.pdf", caption, "application/pdf")
        return f"SENT PDF {note_id}.pdf"

    test_key = resolve_test_key(day_num, slot)
    if not test_key:
        return f"SKIP Day {day_num} slot {slot}"

    test_path = REPO_ROOT / "content" / "tests" / f"{day_tag}_{test_key}.json"
    html_path = REPO_ROOT / "content" / "html" / f"{day_tag}_{test_key}.html"
    if not test_path.exists():
        raise FileNotFoundError(f"Missing test JSON: {test_path}")
    if not html_path.exists():
        raise FileNotFoundError(f"Missing HTML CBT: {html_path}")

    with open(test_path, encoding="utf-8") as f:
        test_data = json.load(f)
    qs = test_data["questions"]
    q_count = len(qs)
    dur_mins = max(1, round((test_data.get("duration_seconds") or q_count * 54) / 60))

    if dry_run:
        mode = "HTML_ONLY" if q_count >= HTML_ONLY_THRESHOLD else "POLLS+HTML"
        return f"{mode} {day_tag}_{test_key} ({q_count} Qs)"

    if q_count >= HTML_ONLY_THRESHOLD:
        cap = (
            f"💻 <b>NSC 2026–27 OFFLINE CBT TEST (ENGLISH + HINDI)</b>\n"
            f"<b>{test_data['title']}</b>\n"
            f"📝 <b>Questions:</b> {q_count} | ⏱️ <b>Duration:</b> {dur_mins} Min | 🎯 <b>Marking:</b> +1 / -0.25\n"
            f"🌐 Instant English/Hindi Toggle + Detailed Bilingual Solutions.\n\n"
            f"🌾 <i>AGRI QUIZ WORLD · By Satyam Sir &amp; Team</i>"
        )
        tg_send_document(token, chat_id, html_path, f"{day_tag}_{test_key}_NSC_CBT.html", cap, "text/html")
        return f"SENT HTML_ONLY {day_tag}_{test_key} ({q_count} Qs)"

    tg_json(
        token,
        "sendMessage",
        {
            "chat_id": chat_id,
            "text": (
                f"📝 <b>NSC LIVE QUIZ — DAY {day_num}</b>\n"
                f"<b>{test_data['title']}</b>\n"
                f"Questions: {q_count} | Marking: +1 / -0.25 | No Poll Expiry\n\n"
                f"🌾 <i>AGRI QUIZ WORLD · By Satyam Sir &amp; Team</i>"
            ),
            "parse_mode": "HTML",
        },
    )
    for i, q in enumerate(qs):
        tg_json(
            token,
            "sendPoll",
            {
                "chat_id": chat_id,
                "question": f"Q{i+1}/{q_count}. {q['qe']}"[:300],
                "options": [o[:100] for o in q["oe"]],
                "type": "quiz",
                "correct_option_id": int(q["a"]),
                "explanation": (q.get("ee") or "")[:200],
                "is_anonymous": True,
            },
        )
        time.sleep(0.35)

    re_cap = (
        f"💻 <b>NSC OFFLINE CBT RETEST (EN + HINDI)</b>\n"
        f"<b>{test_data['title']}</b>\n"
        f"Questions: {q_count} | +1 / -0.25 | Re-attempt anytime.\n\n"
        f"🌾 <i>AGRI QUIZ WORLD · By Satyam Sir &amp; Team</i>"
    )
    tg_send_document(token, chat_id, html_path, f"{day_tag}_{test_key}_NSC_CBT.html", re_cap, "text/html")
    return f"SENT POLLS+HTML {day_tag}_{test_key} ({q_count} Qs)"


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--slot", help="IST slot: 0830, 0930, 1030, 1430, 1530, 1730")
    ap.add_argument("--cron", help="GitHub Actions cron expression")
    ap.add_argument("--day", type=int, help="Override batch day (1..59)")
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--dry-run-all", action="store_true")
    args = ap.parse_args()

    if args.dry_run_all:
        slots = ["0830", "0930", "1030", "1430", "1530", "1730"]
        active = skipped = 0
        for d in range(1, TOTAL_DAYS + 1):
            for s in slots:
                out = execute_slot(d, s, dry_run=True)
                if out.startswith("SKIP"):
                    skipped += 1
                else:
                    active += 1
        print(f"DRY_RUN_ALL_OK: total={TOTAL_DAYS*6}, active={active}, skipped={skipped}, errors=0")
        return 0

    slot = args.slot or CRON_TO_SLOT.get(args.cron or "", "")
    if not slot:
        print("No matching slot for cron; exiting cleanly.")
        return 0

    day_num = args.day if args.day is not None else compute_day_number(get_ist_now().strftime("%Y-%m-%d"))
    if day_num < 1 or day_num > TOTAL_DAYS:
        print(f"Standby: computed day={day_num} outside 1..{TOTAL_DAYS} (starts {START_DATE_IST} IST).")
        return 0

    print(execute_slot(day_num, slot, dry_run=args.dry_run))
    return 0


if __name__ == "__main__":
    sys.exit(main())
