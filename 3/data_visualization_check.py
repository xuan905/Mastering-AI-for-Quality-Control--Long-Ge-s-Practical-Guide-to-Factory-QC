"""
檔案說明：
data_visualization_check.py
示範簡單資料可視化檢查清洗效果。
劇情比喻：龍哥像航海家查看地圖，確認每個資料點航向正確。
"""

import matplotlib.pyplot as plt

# 模擬尺寸資料
sizes = [10.0, 10.02, 9.98, 10.05, 10.01]

# 繪製箱型圖
plt.boxplot(sizes)
plt.title("零件尺寸分布")
plt.ylabel("尺寸 (mm)")
plt.show()

print("提示：透過箱型圖，龍哥可以快速檢查資料分布與異常值")
