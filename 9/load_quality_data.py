"""
檔案說明：
load_quality_data.py
載入各生產線品質檢測數據。
劇情比喻：龍哥收集戰場情報，AI 開始分析各生產線狀況。
"""

# 模擬生產線數據
quality_data = {
    "Line_1": [0, 1, 0, 2, 1],  # 缺陷數
    "Line_2": [1, 0, 1, 0, 2],
    "Line_3": [0, 0, 0, 1, 0]
}

print("==== 各生產線品質數據 ====")
for line, defects in quality_data.items():
    print(f"{line}: {defects}")
