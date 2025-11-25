from fastapi import FastAPI
import json
from pathlib import Path

app = FastAPI()

DATA_PATH = Path("MData.json")  # مسیر فایل

# تبدیل تایم‌استمپ (می‌تونی اصلاحش کنی)
def normalize_timestamp(ts: str):
    return ts.strip()

@app.get("/")
def root():
    return {"message": "Well data API is live. Try /well/101/daily"}

@app.get("/well/{well_id}/daily")
def get_daily_data(well_id: int):
    if not DATA_PATH.exists():
        return {"error": "MData.json not found"}

    raw_data = json.loads(DATA_PATH.read_text())

    points = []

    # فقط ۴ نقطه برای تست نمایش می‌ده
    for row in raw_data[:4]:
        points.append({
            "name": normalize_timestamp(row["Timesteap"]),
            "value": {
                "p_pdg": row["P-PDG"],
                "p_tpt": row["P-TPT"],
                "t_tpt": row["T-TPT"],
                "p_mon_ckp": row["P-MON-CKP"],
                "t_jus_ckp": row["T-JUS-CKP"],
                "p_jus_ckgl": row["P-JUS-CKGL"],
                "t_jus_ckgl": row["T-JUS-CKGL"],
                "qgl": row["QGL"]
            }
        })

    return {
        "well_id": well_id,
        "granularity": "day",
        "points": points
    }
