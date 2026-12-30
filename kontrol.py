import time
from datetime import datetime

import requests

siteler = ["https://google.com", "https://github.com"]


def kontrol_et(site):
    try:
        cevap = requests.get(site, timeout=5)
        sure = cevap.elapsed.total_seconds()
        if cevap.ok:
            print(f"{site} çalışıyor ({sure:.2f} sn)")
        else:
            print(f"{site} hata verdi: {cevap.status_code}")
    except requests.RequestException:
        print(f"{site} adresine ulaşılamadı")


while True:
    print("\n---", datetime.now().strftime("%H:%M:%S"), "---")
    for site in siteler:
        kontrol_et(site)
    time.sleep(60)
