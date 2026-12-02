import json
import sys
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo


def read_schedule(path):
    with path.open("r", encoding="utf-8") as file:
        return json.load(file)


def filter_by_date(events, date_text):
    return sorted(
        (event for event in events if datetime.fromisoformat(event["start"]).strftime("%Y-%m-%d") == date_text),
        key=lambda event: datetime.fromisoformat(event["start"]),
    )


def format_event(event):
    start = datetime.fromisoformat(event["start"])
    end = datetime.fromisoformat(event["end"])
    line = f"{start.strftime('%H:%M')}-{end.strftime('%H:%M')} {event['title']}"
    location = event.get("location")
    if location:
        line += f" @{location}"
    else:
        line += " ＠（場所無し）"
    return line


def main():
    schedule_path = Path(__file__).resolve().parent / "schedule.json"
    if not schedule_path.exists():
        print(f"schedule.json が見つかりません。パス: {schedule_path}")
        return

    if len(sys.argv) > 1:
        date_text = sys.argv[1]
        try:
            datetime.strptime(date_text, "%Y-%m-%d")
        except ValueError:
            print("日付は 2026-10-02 の形式で指定してください。")
            return
    else:
        date_text = datetime.now(ZoneInfo("Asia/Tokyo")).strftime("%Y-%m-%d")

    try:
        events = read_schedule(schedule_path)
        selected = filter_by_date(events, date_text)
    except json.JSONDecodeError:
        print("schedule.json のJSON形式が正しくありません。")
        return
    except (KeyError, TypeError, ValueError) as error:
        print(f"schedule.json の予定データが正しくありません: {error}")
        return

    print(f"{date_text} の予定 {len(selected)} 件")
    for event in selected:
        print(format_event(event))


if __name__ == "__main__":
    main()
