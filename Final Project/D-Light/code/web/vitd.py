"""Vitamin D: a personal, rough estimate of how much a person got and how far they fall short.

Three sources a day: the sun (the badge's UV dose, scaled by the personal profile), food and a
supplement (both logged on jarvis or the web page). Compared with the daily target, over the
last 7 days, because vitamin D is stored in the body and a weekly average matters more than a
single day.

Every number here is an estimate for a wellness nudge, not a medical measurement. Only a blood
test (serum 25(OH)D) says whether someone is deficient.

Sources for the constants:
- Daily targets (RDA): 600 IU for ages 1-70, 800 IU over 70. NIH Office of Dietary
  Supplements, Vitamin D fact sheet for health professionals.
- Food values: the same fact sheet's table of selected food sources.
- 1 minimal erythema dose (MED) on the whole body makes about 10,000 IU or more (Holick);
  we use 10,000, the low end, so we never promise too much.
- MED by Fitzpatrick skin type: typical values (J/m², erythemally weighted).
- Little or no vitamin D is made when the noon sun is below about 45 degrees ("vitamin D
  winter"; by that rule, in New York from late October to mid-February).
"""

from __future__ import annotations

import datetime as dt
import math

LATITUDE = 40.71                     # New York (the same as sunflower/config.py)
FULL_BODY_MED_IU = 10000
MIN_SUN_ELEVATION = 45.0             # below this at noon: almost no UVB reaches the skin

SKIN_TYPES = {                       # Fitzpatrick type -> (MED in J/m², short description)
    1: (200, "Very fair, always burns"),
    2: (250, "Fair, usually burns"),
    3: (350, "Light brown, sometimes burns"),
    4: (450, "Moderate brown, rarely burns"),
    5: (600, "Dark brown, very rarely burns"),
    6: (1000, "Deeply pigmented, never burns"),
}
EXPOSURE = {                         # how much skin the sun reaches outdoors
    "face_hands": (0.10, "Face and hands"),
    "forearms": (0.20, "Face, hands and forearms"),
    "tshirt": (0.35, "T-shirt and shorts"),
}
AGES = {                             # (daily target IU, how well the skin makes vitamin D)
    "under18": (600, 1.0),           # RDA 600 IU from age 1 to 70
    "under70": (600, 1.0),           # 18 to 70 (key kept from the first profile version)
    "70plus": (800, 0.5),            # the skin makes about half as much at 70 (less 7-DHC)
}
AGE_LABELS = {"under18": "Under 18", "under70": "18 to 70", "70plus": "Over 70"}
SUNSCREEN_FACTOR = 0.5               # daily sunscreen: as people really apply it, roughly half
DIETS = {                            # which of FOODS each diet eats
    "all": None,                     # None = every food
    "pescatarian": None,
    "vegetarian": {"mushrooms", "milk", "plant_milk", "cereal", "egg"},
    "vegan": {"mushrooms", "plant_milk", "cereal"},
}
DIET_LABELS = {"all": "Everything", "pescatarian": "Pescatarian", "vegetarian": "Vegetarian", "vegan": "Vegan"}
SUPPLEMENT_DOSES = (0, 400, 1000, 2000)

# NIH ODS table of selected food sources (IU per serving).
FOODS = [  # group, the vitamin D form, and one practical note for the food card
    {"key": "salmon", "name": "Salmon", "serving": "3 oz, cooked", "iu": 570, "group": "Oily fish", "form": "D3",
     "note": "Sockeye. Also rich in omega-3 fats."},
    {"key": "trout", "name": "Rainbow trout", "serving": "3 oz, cooked", "iu": 645, "group": "Oily fish", "form": "D3",
     "note": "Farmed rainbow trout: the richest common food."},
    {"key": "mushrooms", "name": "UV mushrooms", "serving": "1/2 cup", "iu": 366, "group": "Plant", "form": "D2",
     "note": "Only mushrooms exposed to UV light: check the label."},
    {"key": "milk", "name": "Fortified milk", "serving": "1 cup", "iu": 120, "group": "Dairy", "form": "D3",
     "note": "Most US milk is fortified, whatever the fat level."},
    {"key": "plant_milk", "name": "Plant milk", "serving": "1 cup soy/oat, fortified", "iu": 120, "group": "Fortified", "form": "D2 or D3",
     "note": "Not every brand is fortified: check the label."},
    {"key": "cereal", "name": "Fortified cereal", "serving": "1 serving", "iu": 80, "group": "Fortified", "form": "D2 or D3",
     "note": "Amounts vary by brand; the label lists it."},
    {"key": "sardines", "name": "Sardines", "serving": "2 fish, canned in oil", "iu": 46, "group": "Oily fish", "form": "D3",
     "note": "Eat the soft bones for calcium too."},
    {"key": "egg", "name": "Egg", "serving": "1 large", "iu": 44, "group": "Egg", "form": "D3",
     "note": "The vitamin D is in the yolk."},
    {"key": "tuna", "name": "Tuna, canned", "serving": "3 oz, light, in water", "iu": 40, "group": "Fish", "form": "D3",
     "note": "Small amount, but an easy pantry add."},
]
FOOD_BY_KEY = {f["key"]: f for f in FOODS}
for _f in FOODS:      # the diets each food fits (DIETS is defined above)
    _f["diets"] = [d for d, keep in DIETS.items() if keep is None or _f["key"] in keep]

DEFAULT_PROFILE = {"skin": 3, "exposure": "face_hands", "age": "under70", "supplement_iu": 0,
                   "sunscreen": False, "diet": "all", "bmi30": False, "absorption": False, "set": False}


def foods_for(diet: str) -> list[dict]:
    keep = DIETS.get(diet)
    return [f for f in FOODS if keep is None or f["key"] in keep]


def clean_profile(p: dict | None) -> dict:
    """A complete, valid profile (bad or missing fields fall back to the defaults)."""
    out = dict(DEFAULT_PROFILE)
    p = p or {}
    try:
        if int(p.get("skin")) in SKIN_TYPES:
            out["skin"] = int(p["skin"])
    except (TypeError, ValueError):
        pass
    if p.get("exposure") in EXPOSURE:
        out["exposure"] = p["exposure"]
    if p.get("age") in AGES:
        out["age"] = p["age"]
    try:
        if int(p.get("supplement_iu")) in SUPPLEMENT_DOSES:
            out["supplement_iu"] = int(p["supplement_iu"])
    except (TypeError, ValueError):
        pass
    for k in ("sunscreen", "bmi30", "absorption"):
        if isinstance(p.get(k), bool):
            out[k] = p[k]
    if p.get("diet") in DIETS:
        out["diet"] = p["diet"]
    out["set"] = bool(p.get("set", out["set"]))
    return out


def noon_elevation(day: dt.date, lat: float = LATITUDE) -> float:
    """The sun's height at solar noon, in degrees (declination by the usual cosine formula)."""
    n = day.timetuple().tm_yday
    decl = 23.44 * math.sin(math.radians(360.0 * (284 + n) / 365.0))
    return 90.0 - abs(lat - decl)


def vitd_winter(day: dt.date, lat: float = LATITUDE) -> bool:
    return noon_elevation(day, lat) < MIN_SUN_ELEVATION


def target_iu(profile: dict) -> int:
    return AGES[clean_profile(profile)["age"]][0]


def sun_iu(uv_dose_j_m2: float, profile: dict, day: dt.date | None = None) -> float:
    """Vitamin D the skin could make from this UV dose, for this person. With `day` in the
    vitamin D winter it is 0: the badge's UV sensor still sees light, but too little UVB."""
    p = clean_profile(profile)
    if day is not None and vitd_winter(day):
        return 0.0
    med = SKIN_TYPES[p["skin"]][0]
    skin = EXPOSURE[p["exposure"]][0]
    age_k = AGES[p["age"]][1]
    screen = SUNSCREEN_FACTOR if p["sunscreen"] else 1.0
    return max(0.0, uv_dose_j_m2) / med * skin * FULL_BODY_MED_IU * age_k * screen


def day_report(day: dt.date, uv_dose_j_m2: float, log: list[dict], profile: dict) -> dict:
    """One day: sun, food and supplement IU against the target."""
    p = clean_profile(profile)
    entries = [e for e in log if e.get("date") == day.isoformat()]
    food = sum(e["iu"] for e in entries if e.get("food") != "supplement")
    supp = sum(e["iu"] for e in entries if e.get("food") == "supplement")
    sun = sun_iu(uv_dose_j_m2, p, day)
    total = sun + food + supp
    tgt = target_iu(p)
    return {"date": day.isoformat(), "sun_iu": round(sun), "food_iu": round(food), "supplement_iu": round(supp),
            "total_iu": round(total), "target_iu": tgt, "pct": round(min(1.0, total / tgt), 3),
            "sun_iu_if_summer": round(sun_iu(uv_dose_j_m2, p)),     # what this UV would give out of winter
            "uv_dose_j_m2": round(uv_dose_j_m2, 1), "entries": entries}


def report(today: dt.date, days: dict, log: list[dict], profile: dict, sun_minutes: dict | None = None) -> dict:
    """Today, the last 7 days and the risk of falling short.
    days: {date: {"uv_dose_j_m2": ...}} (sunflower_data day summaries); log: food/supplement
    entries [{date, food, iu, at}]; sun_minutes: {date: minutes} for the outdoor light."""
    p = clean_profile(profile)
    week = []
    for i in range(6, -1, -1):
        d = today - dt.timedelta(days=i)
        dose = (days.get(d.isoformat()) or {}).get("uv_dose_j_m2") or 0.0
        week.append(day_report(d, dose, log, p))
    tgt = target_iu(p)
    avg = sum(w["total_iu"] for w in week) / 7.0
    supp_days = sum(1 for w in week if w["supplement_iu"] > 0)
    mins = [(sun_minutes or {}).get(w["date"]) for w in week]
    known = [m for m in mins if m is not None]
    avg_min = sum(known) / len(known) if known else None
    elev = noon_elevation(today)
    winter = elev < MIN_SUN_ELEVATION

    factors = risk_factors(p, elev, winter, avg, tgt, avg_min, supp_days)
    points = sum(f["points"] for f in factors)
    reasons = [f["text"] for f in factors if f["points"]]
    level = "high" if points >= 5 else "moderate" if points >= 3 else "low"

    t = week[-1]
    return {"profile": p, "today": t, "week": week, "target_iu": tgt,
            "week_avg_iu": round(avg), "week_gap_iu": round(max(0.0, tgt - avg)),
            "supplement_days": supp_days, "sun_min_avg": None if avg_min is None else round(avg_min, 1),
            "noon_elevation": round(elev, 1), "vitd_winter": winter,
            "risk": {"level": level, "points": points, "reasons": reasons, "factors": factors},
            "skin_compare": skin_compare(p), "calendar": sun_calendar(today),
            "indicators": indicators(week, days, tgt),
            "suggestion": suggestion(tgt - t["total_iu"], max(0.0, tgt - avg), winter, p),
            "foods": foods_for(p["diet"]), "skin_types": {k: v[1] for k, v in SKIN_TYPES.items()},
            "exposure": {k: v[1] for k, v in EXPOSURE.items()},
            "ages": AGE_LABELS, "diets": DIET_LABELS,
            "sun_minutes_today": round((sun_minutes or {}).get(today.isoformat()) or 0, 1),
            "note": "Estimate only, not a medical measurement. A blood test (25(OH)D) tells for sure."}


def risk_factors(p, elev, winter, avg, tgt, avg_min, supp_days) -> list[dict]:
    """The risk, one factor at a time. kind: "habit" (you can change it), "body" (you can't, but
    it is worth knowing), "season", "helps" (lowers the risk). Each has one concrete action."""
    out = []

    def add(kind, points, text, action, why=""):
        out.append({"kind": kind, "points": points, "text": text, "action": action, "why": why})

    if winter:
        add("season", 2, f"Noon sun only {elev:.0f}°: too low for the skin to make vitamin D",
            "Through the winter, vitamin D has to come from food (or a supplement, if a doctor agrees).",
            "When the sun is low, the atmosphere filters out the UVB that makes vitamin D. In New York this lasts from about October to February.")
    if p["skin"] >= 5:
        add("body", 1, "Darker skin needs much more sun for the same vitamin D",
            "Count on food every day; in summer you need longer outside than most general advice says.",
            "Melanin absorbs UVB. It protects against sunburn, but the skin makes less vitamin D from the same sun.")
    if p["age"] == "70plus":
        add("body", 1, "After 70 the skin makes about half as much",
            "Your daily need is 800 IU; a doctor can check your level with a blood test.",
            "Older skin has less of the substance (7-dehydrocholesterol) that UVB turns into vitamin D.")
    if p["bmi30"]:
        add("body", 1, "A BMI of 30 or more holds vitamin D in body fat, so more is needed",
            "Ask a doctor whether you need more than the usual amount.",
            "Vitamin D dissolves in fat: more of it is stored in body fat and less circulates in the blood.")
    if p["absorption"]:
        add("body", 1, "A digestive condition can absorb less from food: worth asking a doctor",
            "Ask your doctor about a 25(OH)D blood test.",
            "Vitamin D from food is absorbed in the gut together with fat; these conditions reduce that.")
    if p["sunscreen"]:
        add("body", 0, "Daily sunscreen protects your skin and roughly halves the vitamin D it makes",
            "Keep the sunscreen: get vitamin D from food instead.",
            "Sunscreen blocks the UVB that makes vitamin D, and it still matters for preventing skin cancer.")
    if p["diet"] == "vegan":
        add("habit", 1, "Few vegan foods have vitamin D (UV mushrooms and fortified foods do)",
            "Have UV mushrooms or fortified plant milk every day.",
            "Most vitamin D in food is in fish, eggs and dairy.")
    if avg < 0.5 * tgt:
        add("habit", 2, f"7-day average {avg:.0f} IU, under half of {tgt} IU",
            "Add one vitamin D food a day; oily fish twice a week covers a lot.",
            "Vitamin D is stored for weeks, so the weekly average matters more than any one day.")
    elif avg < tgt:
        add("habit", 1, f"7-day average {avg:.0f} IU, below {tgt} IU",
            "One more vitamin D food on a few days would close the gap.",
            "Vitamin D is stored for weeks, so the weekly average matters more than any one day.")
    if avg_min is not None and avg_min < 15:
        add("habit", 1, f"Little time outside this week ({avg_min:.0f} sun min a day)",
            "A walk around midday most days: good for mood and sleep too.",
            "Daylight is also the strongest signal for your body clock, so it helps mood and sleep even in winter.")
    if supp_days >= 5:
        add("helps", -2, f"Supplement taken {supp_days} of 7 days", "Keep it up.",
            "In winter a daily supplement is the most reliable source.")
    return out


def _mins(hhmm):
    h, m = hhmm.split(":")
    return int(h) * 60 + int(m)


def indicators(week: list[dict], days: dict, tgt: int) -> dict:
    """The week's health numbers for the doctor's page: vitamin D intake and adherence, and
    daylight (amount, timing, UV) from the badge. Light numbers are None on days with no data."""
    tot = {k: sum(w[k] for w in week) for k in ("sun_iu", "food_iu", "supplement_iu", "total_iu")}
    low = min(week, key=lambda w: w["total_iu"])
    foods = {}
    for w in week:
        for e in w["entries"]:
            if e["food"] != "supplement":
                f = foods.setdefault(e["food"], {"name": e["name"], "iu": 0, "times": 0})
                f["iu"] += e["iu"]
                f["times"] += 1
    light = [days.get(w["date"]) or {} for w in week]
    worn = [d for d in light if d.get("samples")]
    firsts = [_mins(d["first_sun"]) for d in worn if d.get("first_sun")]
    avg = lambda xs: round(sum(xs) / len(xs), 1) if xs else None
    first_avg = None
    if firsts:
        m = round(sum(firsts) / len(firsts))
        first_avg = f"{m // 60:02d}:{m % 60:02d}"
    return {
        "days_need_met": sum(1 for w in week if w["total_iu"] >= tgt),
        "lowest_day": {"date": low["date"], "iu": low["total_iu"]},
        "share": {k: (round(100 * tot[k] / tot["total_iu"]) if tot["total_iu"] else 0)
                  for k in ("sun_iu", "food_iu", "supplement_iu")},
        "top_foods": sorted(foods.values(), key=lambda f: -f["iu"])[:3],
        "logged_days": sum(1 for w in week if w["entries"]),
        "days_worn": len(worn),
        "sun_min_avg": avg([d.get("sun_minutes", 0) for d in worn]),
        "morning_min_avg": avg([d.get("morning_sun_minutes", 0) for d in worn]),
        "days_outside_15": sum(1 for d in worn if d.get("sun_minutes", 0) >= 15),
        "first_light_avg": first_avg,
        "max_uvi": round(max([d.get("max_uvi", 0) or 0 for d in worn] or [0]), 1),
        "uv_dose_week": round(sum(d.get("uv_dose_j_m2", 0) or 0 for d in worn)),
        "daily": [{"date": w["date"], "total_iu": w["total_iu"],
                   "sun_min": round((days.get(w["date"]) or {}).get("sun_minutes", 0), 1),
                   "morning_min": round((days.get(w["date"]) or {}).get("morning_sun_minutes", 0), 1)}
                  for w in week],
    }


REF_UVI, REF_MIN = 6.0, 30          # the comparison: 30 minutes of a summer noon (UV index 6)


def skin_compare(profile: dict) -> dict:
    """Same sun, different skin: for each skin colour, with this profile's exposure, age and
    sunscreen, the vitamin D from REF_MIN minutes of summer noon sun and the minutes it takes
    to make the daily need."""
    p = clean_profile(profile)
    dose = REF_UVI * 0.025 * REF_MIN * 60          # J/m² (the badge's UVI_TO_W_M2 = 0.025)
    rows = []
    for k in SKIN_TYPES:
        iu = sun_iu(dose, {**p, "skin": k}, None)
        per_min = iu / REF_MIN
        rows.append({"skin": k, "iu": round(iu), "minutes_for_need": round(target_iu(p) / per_min) if per_min else None})
    return {"uvi": REF_UVI, "minutes": REF_MIN, "you": p["skin"], "target_iu": target_iu(p), "rows": rows}


def sun_calendar(today: dt.date, lat: float = LATITUDE) -> dict:
    """The noon sun through the year (the 15th of each month) and when vitamin D winter ends."""
    months = [{"month": m, "elevation": round(noon_elevation(dt.date(today.year, m, 15), lat), 1)}
              for m in range(1, 13)]
    for m in months:
        m["winter"] = m["elevation"] < MIN_SUN_ELEVATION
    back = None
    if vitd_winter(today, lat):
        d = today
        for _ in range(366):
            d += dt.timedelta(days=1)
            if not vitd_winter(d, lat):
                back = d.isoformat()
                break
    return {"threshold": MIN_SUN_ELEVATION, "months": months, "sun_back": back,
            "days_left": (dt.date.fromisoformat(back) - today).days if back else 0}


def suggestion(today_short: float, week_gap: float, winter: bool, profile: dict) -> str:
    """One concrete, food-first line about what is left today."""
    short = max(today_short, 0.0)
    if short <= 0:
        if week_gap <= 0:
            return "On track: today's vitamin D is covered."
        return (f"Today is covered. This week still averages about {week_gap:.0f} IU a day short; "
                "a couple more days like today will fix it.")
    need = short
    menu = sorted(foods_for(profile.get("diet", "all")), key=lambda f: f["iu"])
    pick = next((f for f in menu if f["iu"] >= need), None)
    if pick:
        food = f"one serving of {pick['name'].lower()} ({pick['iu']} IU) would cover it"
    else:
        best = menu[-1]
        n = math.ceil(need / best["iu"])
        food = f"{n} servings of {best['name'].lower()} would cover it"
    sun = " The sun can't help much this time of year." if winter else ""
    supp = "" if profile.get("supplement_iu") else " Ask a doctor whether a supplement makes sense for you."
    return f"{need:.0f} IU to go today: {food}.{sun}{supp}"


def add_entry(log: list[dict], day: dt.date, food: str, supplement_iu: int, now: float) -> dict | None:
    """A new log entry for `food` (a FOODS key or "supplement"), or None if unknown."""
    if food == "supplement":
        iu = int(supplement_iu) or 1000
        name = f"Vitamin D supplement ({iu} IU)"
    elif food in FOOD_BY_KEY:
        iu, name = FOOD_BY_KEY[food]["iu"], FOOD_BY_KEY[food]["name"]
    else:
        return None
    return {"date": day.isoformat(), "food": food, "name": name, "iu": iu, "at": now}
