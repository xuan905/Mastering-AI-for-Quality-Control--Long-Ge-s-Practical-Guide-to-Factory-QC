"""
檔案說明：
feature_selection.py
示範如何挑選與缺陷相關的製程參數。
劇情比喻：龍哥尋寶，找出最重要線索。
"""

# 模擬製程參數
data = {
    "temperature": [200, 210, 190, 205],
    "pressure": [50, 55, 48, 52],
    "speed": [100, 102, 98, 101]
}
# 模擬特徵重要性分析
feature_importance = {"temperature": 0.5, "pressure": 0.4, "speed": 0.1}

print("==== 特徵重要性 ====")
for feat, imp in feature_importance.items():
    print(f"{feat}: {imp*100:.0f}%")
print("提示：龍哥找出關鍵參數，AI 將重點學習")
