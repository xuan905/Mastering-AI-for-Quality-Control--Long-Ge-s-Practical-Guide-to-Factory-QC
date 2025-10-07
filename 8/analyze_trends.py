"""
檔案說明：
analyze_trends.py
分析客訴情緒與長期缺陷趨勢。
劇情比喻：龍哥像醫生診斷症狀，了解病程進展。
"""

import re

reports = [
    "產品A尺寸偏差超過公差",
    "產品B表面刮痕頻繁",
    "客訴：產品C重量不足",
    "產品A再次出現尺寸偏差"
]

cleaned_reports = [re.sub(r"[^a-zA-Z0-9\u4e00-\u9fff ]","", r) for r in reports]
# 模擬簡單情感分析 (正向/負向)
sentiments = ["負面" if "偏差" in r or "刮痕" in r or "不足" in r else "中性" for r in cleaned_reports]

print("==== 報告情緒分析 ====")
for r, s in zip(cleaned_reports, sentiments):
    print(f"{r} -> 情緒: {s}")
