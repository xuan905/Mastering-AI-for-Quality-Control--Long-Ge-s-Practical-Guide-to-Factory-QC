"""
檔案說明：
visualize_defects.py
將缺陷趨勢可視化。
劇情比喻：龍哥像畫家，把枯燥數字變成清楚的地圖。
"""
# 模擬生產線數據
quality_data = {
    "Line_1": [0, 1, 0, 2, 1],  # 缺陷數
    "Line_2": [1, 0, 1, 0, 2],
    "Line_3": [0, 0, 0, 1, 0]
}
for line, defects in quality_data.items():
    trend = "->".join(str(d) for d in defects)
    print(f"{line} 缺陷趨勢: {trend}")
