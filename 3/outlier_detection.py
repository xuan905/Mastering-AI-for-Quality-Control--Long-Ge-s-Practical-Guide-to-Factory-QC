"""
檔案說明：
outlier_detection.py
示範如何偵測並處理異常數據。
劇情比喻：龍哥像警察排查異常事件。
"""

# 模擬重量資料 (g)
weights = [100, 101, 150, 99, 102]  # 150g 異常

# 偵測異常值 (簡單方法：大於平均 ± 2*標準差)
mean_w = sum(weights)/len(weights)
std_w = (sum((w - mean_w)**2 for w in weights)/len(weights))**0.5

print("==== 偵測異常值 ====")
for i, w in enumerate(weights, 1):
    if abs(w - mean_w) > 2*std_w:
        print(f"零件 {i}: ❌ 異常重量 {w}g")
    else:
        print(f"零件 {i}: ✅ {w}g")

# 替換異常值為平均
weights_cleaned = [w if abs(w - mean_w) <= 2*std_w else mean_w for w in weights]
print("\n==== 處理異常值後 ====")
print(weights_cleaned)
