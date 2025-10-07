"""
檔案說明：
generate_report.py
從歷年品管報告與客訴資料，生成簡易可視化報告，協助決策。
劇情比喻：龍哥像指揮官，根據地圖決定改善行動。
"""

import re
from collections import Counter

# 1️⃣ 載入歷年品管報告與客訴資料
reports = [
    "產品A尺寸偏差超過公差",
    "產品B表面刮痕頻繁",
    "客訴：產品C重量不足",
    "產品A再次出現尺寸偏差"
]

print("==== 載入歷年品管報告 ====")
for r in reports:
    print(r)

# 2️⃣ 文本清理與標準化
cleaned_reports = [re.sub(r"[^a-zA-Z0-9\u4e00-\u9fff ]","", r) for r in reports]

print("\n==== 清理後的報告文本 ====")
for r in cleaned_reports:
    print(r)

# 3️⃣ 提取關鍵詞並統計高頻缺陷
words = " ".join(cleaned_reports).split()
keyword_count = Counter(words)

print("\n==== 關鍵詞統計 ====")
for k, v in keyword_count.items():
    print(f"{k}: {v} 次")

# 4️⃣ 模擬簡單情感分析 (正向/負向)
sentiments = ["負面" if "偏差" in r or "刮痕" in r or "不足" in r else "中性" for r in cleaned_reports]

print("\n==== 報告情緒分析 ====")
for r, s in zip(cleaned_reports, sentiments):
    print(f"{r} -> 情緒: {s}")

# 5️⃣ 生成簡易可視化報告
print("\n==== 簡易可視化報告 ====")
for keyword, count in keyword_count.items():
    bar = "*" * count
    print(f"{keyword}: {bar}")

print("\n提示：AI 已整理趨勢，龍哥可據此決定改善措施。")
