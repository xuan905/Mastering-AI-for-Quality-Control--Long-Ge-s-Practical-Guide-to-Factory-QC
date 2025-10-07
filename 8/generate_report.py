"""
檔案說明：
generate_report.py
生成簡易可視化報告，協助決策。
劇情比喻：龍哥像指揮官，根據地圖決定改善行動。
"""
import re
from collections import Counter

# 模擬報告文字資料
reports = [
    "產品A尺寸偏差超過公差",
    "產品B表面刮痕頻繁",
    "客訴：產品C重量不足",
    "產品A再次出現尺寸偏差"
]

cleaned_reports = [re.sub(r"[^a-zA-Z0-9\u4e00-\u9fff ]","", r) for r in reports]

words = " ".join(cleaned_reports).split()
keyword_count = Counter(words)

# 模擬統計圖表輸出
for keyword, count in keyword_count.items():
    bar = "*" * count
    print(f"{keyword}: {bar}")

print("\n提示：AI 已整理趨勢，龍哥可據此決定改善措施。")
