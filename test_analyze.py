"""Проверка расчёта загрузки слота: .venv/bin/python test_analyze.py"""
import pandas as pd

from analyze import slot_occupancy

# Понедельник 19:00–20:00 за три недели; в одну неделю в 19:15 сбой 100%.
rows = []
for day, v00, v15 in [("2026-11-16", 60, 50), ("2026-11-23", 70, 100), ("2026-11-30", 80, 54)]:
    rows += [(f"{day}T19:01:10+02:00", v00), (f"{day}T19:15:37+02:00", v15)]
d = pd.DataFrame(rows, columns=["timestamp", "occupancy_pct"])
d["timestamp"] = pd.to_datetime(d["timestamp"], utc=True).dt.tz_convert("Europe/Riga")
d["dow"] = d["timestamp"].dt.day_of_week
d["slot"] = d["timestamp"].dt.hour * 60 // 60 * 60

# 19:00 -> медиана(60,70,80)=70; 19:15 -> медиана(50,100,54)=54; среднее = 62
assert slot_occupancy(d).loc[(0, 19 * 60)] == 62
print("ok")
