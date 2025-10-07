"""
檔案說明：
control_chart.py
建立簡單控制圖，觀察製程變異。
劇情比喻：龍哥像船長看雷達，掌握航向與風險。
"""
# 模擬生產線數據
quality_data = {
    "Line_1": [0, 1, 0, 2, 1],  # 缺陷數
    "Line_2": [1, 0, 1, 0, 2],
    "Line_3": [0, 0, 0, 1, 0]
}
# 模擬控制圖顯示 (文字版)
for line, defects in quality_data.items():
    avg = sum(defects)/len(defects)
    print(f"{line} 平均缺陷數: {avg:.2f}")
    chart = "".join(["*"*d + " " for d in defects])
    print(f"{line} 控制圖: {chart}")
