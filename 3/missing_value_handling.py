"""
檔案說明：
missing_value_handling.py
示範如何偵測與處理缺失資料。
劇情比喻：龍哥像醫生補全病歷，避免 AI 誤判。
"""

# 模擬零件尺寸資料 (部分缺失)
sizes = [10.0, None, 9.98, 10.05, None]

# 偵測缺失值
print("==== 偵測缺失值 ====")
for i, s in enumerate(sizes, 1):
    if s is None:
        print(f"零件 {i}: ❌ 缺失值")
    else:
        print(f"零件 {i}: ✅ {s} mm")

# 填補缺失值 (使用平均值)
mean_size = sum(s for s in sizes if s is not None) / sum(1 for s in sizes if s is not None)
sizes_filled = [s if s is not None else mean_size for s in sizes]
print("\n==== 填補缺失值後 ====")
print(sizes_filled)
