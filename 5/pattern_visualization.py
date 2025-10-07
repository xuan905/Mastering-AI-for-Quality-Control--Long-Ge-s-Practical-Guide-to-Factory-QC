"""
檔案說明：
pattern_visualization.py
示範如何將製程參數與缺陷關聯視覺化。
劇情比喻：龍哥畫地圖，看到危險地帶與安全區域。
"""

import matplotlib.pyplot as plt

# 模擬資料
temperature = [200, 210, 190, 205]
pressure = [50, 55, 48, 52]
labels = ["good", "defect", "good", "defect"]

colors = ['green' if l=='good' else 'red' for l in labels]

plt.scatter(temperature, pressure, c=colors)
plt.xlabel("溫度")
plt.ylabel("壓力")
plt.title("製程參數 vs 缺陷")
plt.show()

print("提示：紅色點代表缺陷，龍哥快速掌握危險區")
