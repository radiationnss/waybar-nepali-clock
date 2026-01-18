#!/usr/bin/env python3
import sys
import json
import os
import datetime
import calendar

STATE_FILE = os.path.expanduser("~/.cache/waybar-clock-mode")

BS_MONTH_DAYS = {
    2080: [31, 32, 31, 32, 31, 30, 30, 30, 29, 29, 30, 30],
    2081: [31, 32, 31, 32, 31, 30, 30, 30, 29, 30, 29, 31],
    2082: [31, 32, 31, 32, 31, 30, 30, 30, 29, 29, 30, 30],
    2083: [31, 32, 31, 32, 31, 30, 30, 30, 29, 30, 29, 31],
    2084: [31, 32, 31, 32, 31, 30, 30, 30, 29, 29, 30, 30],
    2085: [31, 32, 31, 32, 31, 30, 30, 30, 29, 30, 29, 31],
}

BS_MONTH_NAMES = [
    "वैशाख", "जेठ", "असार", "साउन", "भदौ", "असोज",
    "कार्तिक", "मंसिर", "पुस", "माघ", "फागुन", "चैत"
]

def to_devanagari(num_str):
    mapping = {
        '0': '०', '1': '१', '2': '२', '3': '३', '4': '४',
        '5': '५', '6': '६', '7': '७', '8': '८', '9': '९'
    }
    return "".join(mapping.get(c, c) for c in str(num_str))

BS_NEW_YEAR_AD_MAPPING = {
    2080: datetime.date(2023, 4, 14),
    2081: datetime.date(2024, 4, 13),
    2082: datetime.date(2025, 4, 14),
    2083: datetime.date(2026, 4, 14),
    2084: datetime.date(2027, 4, 14),
    2085: datetime.date(2028, 4, 13),
}

def convert_ad_to_bs(ad_date):
    sorted_years = sorted(BS_NEW_YEAR_AD_MAPPING.keys())
    bs_year = None
    
    for year in sorted_years:
        start_date = BS_NEW_YEAR_AD_MAPPING[year]
        if start_date <= ad_date:
            bs_year = year
        else:
            break
            
    if bs_year is None:
        return None
        
    start_date = BS_NEW_YEAR_AD_MAPPING[bs_year]
    delta = (ad_date - start_date).days
    
    month_counts = BS_MONTH_DAYS.get(bs_year)
    if not month_counts:
        return None
        
    bs_month = 0
    bs_day = 0
    
    for i, md in enumerate(month_counts):
        if delta < md:
            bs_month = i + 1
            bs_day = delta + 1
            break
        delta -= md
        
    return bs_year, bs_month, bs_day

def load_mode():
    if os.path.exists(STATE_FILE):
        with open(STATE_FILE, 'r') as f:
            return f.read().strip()
    return "ad"

def save_mode(mode):
    os.makedirs(os.path.dirname(STATE_FILE), exist_ok=True)
    with open(STATE_FILE, 'w') as f:
        f.write(mode)

def main():
    mode = load_mode()
    
    if len(sys.argv) > 1 and sys.argv[1] == 'toggle':
        mode = "bs" if mode == "ad" else "ad"
        save_mode(mode)
        os.system("pkill -RTMIN+1 waybar")
        return

    now = datetime.datetime.now()
    output_text = ""
    tooltip_text = ""
    
    if mode == "bs":
        bs_date = convert_ad_to_bs(now.date())
        if bs_date:
            y, m, d = bs_date
            month_name = BS_MONTH_NAMES[m-1]
            bs_day_str = to_devanagari(f"{d:02d}")
            bs_year_str = to_devanagari(str(y))
            
            days_ne = ["आइतबार", "सोमबार", "मंगलबार", "बुधबार", "बिहीबार", "शुक्रबार", "शनिबार"]
            wd_idx = int(now.strftime("%w"))
            bs_weekday = days_ne[wd_idx]
            
            time_str = now.strftime("%I:%M %p")
            output_text = f"{bs_day_str} {month_name}, {bs_weekday}  {time_str}"
            tooltip_text = f"BS: {bs_year_str}-{to_devanagari(f'{m:02d}')}-{bs_day_str}"
        else:
            output_text = "BS Date Error"
            tooltip_text = "Out of range"
    else:
        output_text = now.strftime("%a %d %b %I:%M %p")
        tooltip_text = now.strftime("%Y-%m-%d")

    data = {
        "text": output_text,
        "tooltip": tooltip_text,
        "class": mode
    }
    
    print(json.dumps(data))

if __name__ == "__main__":
    main()
