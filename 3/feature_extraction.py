"""
檔案說明：
feature_extraction.py
示範如何從原始資料提取關鍵特徵，如瑕疵率、尺寸偏差。
劇情比喻：龍哥像金礦開採者，挑選最珍貴的礦石給 AI。
"""

# 模擬零件檢測資料
parts = [
    {"id": 1, "size": 10.0, "defect": False},
    {"id": 2, "size": 10.02, "defect": True},
    {"id": 3, "size": 9.98, "defect": True},
    {"id": 4, "size": 10.05, "defect": False},
]

# 計算瑕疵率
defect_rate = sum(1 for p in parts if p["defect"]) / len(parts) * 100
# 計算尺寸偏差 (與理想尺寸10mm)
size_deviation = [p["size"] - 10.0 for p in parts]

print("==== 提取特徵 ====")
print(f"瑕疵率: {defect_rate:.2f}%")
print(f"尺寸偏差: {size_deviation}")
