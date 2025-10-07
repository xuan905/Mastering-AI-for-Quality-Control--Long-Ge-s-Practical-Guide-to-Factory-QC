"""
檔案說明：
preprocess_text.py
清理文本，去除無關字詞與標點，標準化文字。
劇情比喻：龍哥整理資料夾，把重要訊息分類整理。
"""

# 模擬文本清理
import re
# 模擬報告文字資料
reports = [
    "產品A尺寸偏差超過公差",
    "產品B表面刮痕頻繁",
    "客訴：產品C重量不足",
    "產品A再次出現尺寸偏差"
]

cleaned_reports = [re.sub(r"[^a-zA-Z0-9\u4e00-\u9fff ]","", r) for r in reports]

print("==== 清理後的報告文本 ====")
for r in cleaned_reports:
    print(r)
