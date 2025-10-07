"""
檔案說明：
six_sigma_analysis.py
運用 DMAIC 方法分析製程缺陷原因。
劇情比喻：龍哥像工程師，用量尺精準調整每個細節。
"""

# 模擬缺陷數據
defects_data = [3, 5, 2, 4, 3]

# 計算平均缺陷數
avg_defects = sum(defects_data) / len(defects_data)
print(f"平均缺陷數: {avg_defects:.2f}")

# 提出改善建議
if avg_defects > 3:
    print("建議：檢查烘烤溫度與壓模壓力，優化流程")
else:
    print("製程穩定，繼續保持")
