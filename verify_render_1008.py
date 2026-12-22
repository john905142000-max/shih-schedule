import sys
sys.stdout.reconfigure(encoding='utf-8')
import urllib.request
import json
import time

print("正在檢查 Render 雲端伺服器最新部署狀態...")
for attempt in range(10):
    try:
        url = 'https://shih-schedule.onrender.com/api/courses'
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        with urllib.request.urlopen(req, timeout=15) as resp:
            data = json.loads(resp.read().decode('utf-8'))
            courses = data.get('courses', [])
            c_1008 = [c for c in courses if c.get('date') == '2026-10-08']
            print(f"[第 {attempt+1} 次查詢] 雲端課程總數: {len(courses)} 堂 | 10/8 當日課程: {len(c_1008)} 堂")
            if len(c_1008) >= 4:
                print("\n🎉 成功！Render 雲端伺服器已正式上線 10/8 全部課程：")
                for c in c_1008:
                    sub_str = "【代課 [自代]】" if c.get('is_substitute') else ""
                    print(f"  • 第 {c['period']} 節: {c['subject']} ({c['class_name']}班) {sub_str}")
                break
    except Exception as e:
        print(f"[第 {attempt+1} 次查詢] 等候部署中: {e}")
    time.sleep(4)
