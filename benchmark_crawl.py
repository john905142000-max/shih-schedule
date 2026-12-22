import sys
sys.stdout.reconfigure(encoding='utf-8')
import time
from crawler import SchoolCrawler

crawler = SchoolCrawler()

# 1. 測試登入 + 抓取單週課表時間
t0 = time.time()
crawler.login()
t_login = time.time() - t0

t1 = time.time()
single_week = crawler.fetch_week('2026-10-03')
t_single = time.time() - t1

# 2. 測試抓取全學期 30 週課表時間
t2 = time.time()
all_sem = crawler.fetch_current_semester('2026-09-19')
t_all = time.time() - t2

print(f"👉 登入學校系統花費時間: {t_login:.2f} 秒")
print(f"👉 抓取當週（單週）課表花費時間: {t_single:.2f} 秒")
print(f"👉 抓取【全學期 30 週（545 堂課）】完整課表花費時間: {t_all:.2f} 秒")
