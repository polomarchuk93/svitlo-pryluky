import base64
import json
import os
import re
import time
from datetime import datetime, timedelta, timezone
from pathlib import Path

import requests
from bs4 import BeautifulSoup

CHANNEL_URL = "https://t.me/s/chernigivoblenergo"
OUT_FILE = Path("schedule.json")
STATE_FILE = Path(".last_post_id.txt")
GEMINI_API_KEY = os.environ.get("GEMINI_API_KEY", "").strip()
GEMINI_MODEL = os.environ.get("GEMINI_MODEL", "gemini-3.5-flash-lite").strip()

KYIV_TZ = timezone(timedelta(hours=2))
try:
    from zoneinfo import ZoneInfo
    KYIV_TZ = ZoneInfo("Europe/Kyiv")
except Exception:
    pass

URGENT_RE = re.compile(
    r"аварійн|змін|термінов|додатков|скасован|перенесен|увага|оновлен|гав|сгав",
    re.IGNORECASE,
)


def fmt_dt(dt: datetime) -> str:
    return dt.strftime("%d.%m %H:%M")


def normalize_range(raw: str) -> str | None:
    s = str(raw).replace("–", "-").replace("—", "-").replace(" ", "")
    m = re.match(r"^(\d{1,2}:\d{2})-(\d{1,2}:\d{2})$", s)
    if not m:
        return None
    start, end = m.group(1), m.group(2)
    if len(start) == 4:
        start = "0" + start
    if len(end) == 4:
        end = "0" + end
    if end == "00:00":
        end = "24:00"
    return f"{start}-{end}"


def to_minutes(hhmm: str) -> int:
    h, m = map(int, hhmm.split(":"))
    return h * 60 + m


def from_minutes(total: int) -> str:
    if total >= 1440:
        return "24:00"
    return f"{total // 60:02d}:{total % 60:02d}"


def parse_intervals(ranges: list[str]) -> list[tuple[int, int]]:
    result = []
    for r in ranges:
        norm = normalize_range(r)
        if not norm:
            continue
        start_s, end_s = norm.split("-")
        s, e = to_minutes(start_s), to_minutes(end_s)
        if 0 <= s < e <= 1440:
            result.append((s, e))
    return result


def merge_intervals(ranges: list[str]) -> list[str]:
    intervals = sorted(parse_intervals(ranges))
    if not intervals:
        return []
    merged = [intervals[0]]
    for s, e in intervals[1:]:
        ps, pe = merged[-1]
        if s <= pe:
            merged[-1] = (ps, max(pe, e))
        else:
            merged.append((s, e))
    return [f"{from_minutes(s)}-{from_minutes(e)}" for s, e in merged]


def subtract_intervals(base_ranges: list[str], remove_ranges: list[str]) -> list[str]:
    current = sorted(parse_intervals(base_ranges))
    to_remove = sorted(parse_intervals(remove_ranges))
    for rs, re_ in to_remove:
        updated = []
        for s, e in current:
            if re_ <= s or rs >= e:
                updated.append((s, e))
            else:
                if s < rs:
                    updated.append((s, rs))
                if e > re_:
                    updated.append((re_, e))
        current = updated
    return [f"{from_minutes(s)}-{from_minutes(e)}" for s, e in current]


def load_existing(now_dt: datetime) -> dict:
    if OUT_FILE.exists():
        try:
            return json.loads(OUT_FILE.read_text(encoding="utf-8"))
        except Exception:
            pass
    return {
        "date": now_dt.strftime("%Y-%m-%d"),
        "updated": fmt_dt(now_dt),
        "today": {},
        "tomorrow": {},
        "messages": [],
    }


def rollover_midnight(existing: dict, now_dt: datetime) -> bool:
    today_iso = now_dt.strftime("%Y-%m-%d")
    saved_date = existing.get("date")

    if not saved_date:
        m = re.match(r"^(\d{1,2})\.(\d{1,2})", str(existing.get("updated", "")).strip())
        if m:
            day_i, month_i = int(m.group(1)), int(m.group(2))
            year_i = now_dt.year
            try:
                upd_dt = datetime(year_i, month_i, day_i, tzinfo=KYIV_TZ)
                if upd_dt.date() > now_dt.date():
                    upd_dt = datetime(year_i - 1, month_i, day_i, tzinfo=KYIV_TZ)
                saved_date = upd_dt.strftime("%Y-%m-%d")
            except ValueError:
                saved_date = today_iso
        else:
            saved_date = today_iso

    if saved_date < today_iso:
        existing["today"] = existing["tomorrow"] if existing.get("tomorrow") else {}
        existing["tomorrow"] = {}
        existing["date"] = today_iso
        print(f"Зміна доби ({saved_date} -> {today_iso}): tomorrow перенесено в today, tomorrow очищено.")
        return True

    if existing.get("date") != today_iso:
        existing["date"] = today_iso
        return True

    return False


def fetch_channel_posts(limit: int = 12) -> list[dict]:
    headers = {
        "User-Agent": (
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
            "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36"
        )
    }
    resp = requests.get(CHANNEL_URL, headers=headers, timeout=20)
    resp.raise_for_status()
    soup = BeautifulSoup(resp.text, "html.parser")

    posts = []
    for msg in soup.select(".tgme_widget_message_wrap .tgme_widget_message"):
        post_attr = msg.get("data-post", "")
        post_id = 0
        if "/" in post_attr:
            try:
                post_id = int(post_attr.split("/")[-1])
            except ValueError:
                post_id = 0

        text_el = msg.select_one(".tgme_widget_message_text")
        text = text_el.get_text("\n", strip=True) if text_el else ""

        time_el = msg.select_one("time.time")
        time_display = ""
        if time_el and time_el.get("datetime"):
            try:
                dt = datetime.fromisoformat(time_el["datetime"].replace("Z", "+00:00"))
                time_display = dt.astimezone(KYIV_TZ).strftime("%d.%m %H:%M")
            except Exception:
                time_display = time_el.get_text(strip=True)

        photos = []
        for photo_el in msg.select(".tgme_widget_message_photo_wrap"):
            style = photo_el.get("style", "")
            m = re.search(r"url\(['\"]?(https?://[^'\")]+)['\"]?\)", style)
            if m:
                photos.append(m.group(1))

        if post_id and (text or photos):
            posts.append(
                {
                    "id": post_id,
                    "text": text,
                    "time": time_display,
                    "photos": photos,
                }
            )

    posts.sort(key=lambda x: x["id"], reverse=True)
    return posts[:limit]


def parse_with_gemini(post_text: str, image_urls: list[str], target_date_hint: str) -> dict | None:
    parts = []
    prompt = f"""Проаналізуй це повідомлення та зображення з Telegram-каналу АТ «Чернігівобленерго».
Поточна дата/час (Київ): {target_date_hint}.

Якщо це графік погодинних відключень (ГПВ) або точкові зміни/оновлення до нього, витягни інтервали відсутності світла для черг (1.1, 1.2, 2.1, 2.2, 3.1, 3.2, 4.1, 4.2, 5.1, 5.2, 6.1, 6.2).
Особливо уважно перевір черги 1.1 та 2.1.

Поверни ЛИШЕ валідний JSON без markdown-обгорток у форматі:
{{
  "is_schedule": true або false,
  "day": "today" або "tomorrow" або "unknown",
  "action": "replace" або "add" або "remove",
  "queues": {{
    "1.1": ["08:00-11:30", "16:00-19:00"],
    "2.1": ["11:00-14:30"]
  }}
}}

Правила для "action":
- "replace" — якщо це ПОВНА таблиця/картинка графіка на весь день для черг або повне оновлення розкладу.
- "add" — якщо це точкове ДОДАВАННЯ або продовження відключення ("додатково відключається", "продовжується відключення", "з ... до ... буде відключено").
- "remove" — якщо це точкове СКАСУВАННЯ відключення ("скасовано", "світло буде з ... до ...", "не буде відключатися", "раніше заживлено").

Загальні правила:
- УВАЖНО перевір дату в тексті або на картинці та порівняй її з поточною датою ({target_date_hint}). Якщо пост/графік стосується МИНУЛОЇ (вчорашньої) дати, обов'язково поверни {{"is_schedule": false, "day": "unknown", "action": "replace", "queues": {{}}}}.
- Включай лише ті черги, які реально видно на картинці або згадано в тексті.
- Якщо для черги в повній таблиці немає відключень, постав порожній масив [].
- Формат часу строго HH:MM-HH:MM без пробілів (24-годинний, кінець доби 24:00).
- Якщо це НЕ графік відключень і не зміни до нього, поверни {{"is_schedule": false, "day": "unknown", "action": "replace", "queues": {{}}}}.

Текст поста:
{post_text}
"""
    parts.append({"text": prompt})

    for img_url in image_urls[:2]:
        try:
            r = requests.get(img_url, timeout=20)
            r.raise_for_status()
            mime = r.headers.get("Content-Type", "image/jpeg").split(";")[0].strip()
            if not mime.startswith("image/"):
                mime = "image/jpeg"
            b64 = base64.b64encode(r.content).decode("ascii")
            parts.append({"inline_data": {"mime_type": mime, "data": b64}})
        except Exception as e:
            print(f"Не вдалося завантажити фото {img_url}: {e}")

    url = (
        f"https://generativelanguage.googleapis.com/v1beta/models/"
        f"{GEMINI_MODEL}:generateContent"
    )
    payload = {
        "contents": [{"parts": parts}],
        "generationConfig": {
            "temperature": 0.1,
            "responseMimeType": "application/json",
        },
    }
    headers = {
        "Content-Type": "application/json",
        "x-goog-api-key": GEMINI_API_KEY,
    }

    for attempt in range(3):
        try:
            resp = requests.post(url, headers=headers, json=payload, timeout=120)
            if resp.status_code in (429, 500, 503, 504) and attempt < 2:
                print(
                    f"Тимчасова помилка Gemini API ({resp.status_code}), "
                    f"повтор {attempt + 2}/3..."
                )
                time.sleep(5)
                continue
            resp.raise_for_status()
            data = resp.json()
            raw_text = (
                data.get("candidates", [{}])[0]
                .get("content", {})
                .get("parts", [{}])[0]
                .get("text", "")
                .strip()
            )
            raw_text = re.sub(r"^```json\s*|\s*```$", "", raw_text, flags=re.IGNORECASE).strip()
            return json.loads(raw_text)
        except Exception as e:
            if attempt < 2:
                print(f"Помилка Gemini API ({e}), повтор {attempt + 2}/3...")
                time.sleep(5)
                continue
            print(f"Помилка Gemini API: {e}")
            return None


def main():
    now_dt = datetime.now(KYIV_TZ)
    existing = load_existing(now_dt)
    rolled_over = rollover_midnight(existing, now_dt)

    posts = fetch_channel_posts(limit=12)
    if not posts:
        print("Не знайдено жодного поста на сторінці каналу.")
        if rolled_over:
            existing["updated"] = fmt_dt(now_dt)
            OUT_FILE.write_text(json.dumps(existing, ensure_ascii=False, indent=2), encoding="utf-8")
        return

    last_seen_id = 0
    if STATE_FILE.exists():
        try:
            last_seen_id = int(STATE_FILE.read_text(encoding="utf-8").strip())
        except Exception:
            last_seen_id = 0

    messages = []
    for p in posts:
        if not p["text"]:
            continue
        short_text = p["text"].strip()
        if len(short_text) > 500:
            short_text = short_text[:497].rstrip() + "..."
        messages.append(
            {
                "id": f"tg_{p['id']}",
                "text": short_text,
                "time": p["time"],
                "urgent": bool(URGENT_RE.search(short_text)),
            }
        )
        if len(messages) >= 8:
            break

    messages_changed = existing.get("messages") != messages
    if messages_changed:
        existing["messages"] = messages

    new_posts = [p for p in reversed(posts) if p["id"] > last_seen_id]
    hint = now_dt.strftime("%Y-%m-%d %H:%M")

    if last_seen_id == 0:
        with_photos = [p for p in posts if p["photos"]][:3]
        new_posts = list(reversed(with_photos))

    schedule_changed = False
    api_failed = False

    if not GEMINI_API_KEY:
        print("GEMINI_API_KEY не задано — оновлюю лише текстові повідомлення.")
    else:
        for p in new_posts:
            is_candidate = (
                bool(p["photos"])
                or bool(URGENT_RE.search(p["text"]))
                or "гпв" in p["text"].lower()
            )
            if not is_candidate:
                continue

            result = parse_with_gemini(p["text"], p["photos"], hint)
            if result is None:
                api_failed = True
                continue
            if not result.get("is_schedule"):
                continue

            day = result.get("day")
            if day not in ("today", "tomorrow"):
                print(f"Пропущено пост #{p['id']}: невизначений день ({day}).")
                continue

            action = str(result.get("action", "replace")).lower().strip()
            if action not in ("replace", "add", "remove"):
                action = "replace"

            queues = result.get("queues", {})
            if isinstance(queues, dict) and queues:
                if day not in existing or not isinstance(existing[day], dict):
                    existing[day] = {}
                for q_key, ranges in queues.items():
                    if not isinstance(ranges, list):
                        continue
                    q_str = str(q_key)
                    clean_new = [normalize_range(r) for r in ranges if r]
                    clean_new = [r for r in clean_new if r]

                    old_val = existing[day].get(q_str, [])
                    if action == "replace":
                        new_val = merge_intervals(clean_new)
                    elif action == "add":
                        new_val = merge_intervals(old_val + clean_new)
                    else:
                        new_val = subtract_intervals(old_val, clean_new)

                    if new_val != old_val:
                        existing[day][q_str] = new_val
                        schedule_changed = True

                print(
                    f"Оброблено графік ({day}, {action}) з поста #{p['id']}: "
                    f"{list(queues.keys())}"
                )

    if rolled_over or messages_changed or schedule_changed:
        existing["updated"] = fmt_dt(now_dt)
        OUT_FILE.write_text(json.dumps(existing, ensure_ascii=False, indent=2), encoding="utf-8")
        print(f"Збережено оновлення в {OUT_FILE}.")
    else:
        print("Змін немає — schedule.json не перезаписано.")

    if not api_failed and posts[0]["id"] > last_seen_id:
        STATE_FILE.write_text(str(posts[0]["id"]), encoding="utf-8")
        print(f"Оновлено {STATE_FILE}: #{posts[0]['id']}.")


if __name__ == "__main__":
    main()
