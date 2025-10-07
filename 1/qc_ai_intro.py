"""
檔案說明：
qc_ai_intro.py
本檔案示範如何導入工廠數據並做簡單統計分析。
劇情比喻：龍哥初次觀察數據，像翻閱工廠日誌。
"""

# 模擬工廠數據 (零件尺寸 mm)
sizes = [10.01, 9.98, 10.05, 9.95, 10.00, 10.03]

# 計算平均值與標準差
mean_size = sum(sizes) / len(sizes)
std_dev = (sum((x - mean_size)**2 for x in sizes)/len(sizes))**0.5

print("==== 工廠數據初探 ====")
print(f"零件平均尺寸: {mean_size:.2f} mm")
print(f"尺寸標準差: {std_dev:.3f} mm")
print("提示：龍哥開始了解製程變異，準備進一步分析")
