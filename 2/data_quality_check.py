"""
檔案說明：
data_quality_check.py
檢查資料完整性與正確性，避免 AI 訓練錯誤。
劇情比喻：龍哥如品管守門員，審核每筆資料，確保可靠。
"""

# 模擬資料檢查
integrated_data = [
    {"id": 1, "size": 10.0, "weight": 100.0},
    {"id": 2, "size": None, "weight": 101.2},
    {"id": 3, "size": 9.98, "weight": 99.8},
]

print("==== 資料品質檢查 ====")
for d in integrated_data:
    if d["size"] is None or d["weight"] is None:
        print(f"零件 {d['id']}: ❌ 資料缺失")
    else:
        print(f"零件 {d['id']}: ✅ 資料完整")
print("提示：龍哥確保資料可靠，為 AI 訓練做好準備")
