"""
檔案說明：
collect_customer_feedback.py
蒐集客訴與退貨資料並整理，標註問題類型。
劇情比喻：龍哥分析線索，像偵探破解瑕疵案件。
"""

# 模擬客訴資料
feedbacks = [
    {"order": 1001, "issue": "尺寸偏差"},
    {"order": 1002, "issue": "包裝破損"},
    {"order": 1003, "issue": "重量不足"},
]

print("==== 客訴與退貨資料整理 ====")
for f in feedbacks:
    print(f"訂單 {f['order']}: 問題 - {f['issue']}")
print("提示：龍哥找到歷史問題來源，為 AI 提供學習資料")
