"""
檔案說明：
supervised_learning.py
示範如何使用監督式學習預測零件缺陷。
劇情比喻：龍哥教學生，AI 學會分辨好壞零件。
"""

# 模擬製程資料
features = [[200, 50], [210, 55], [190, 48], [205, 52]]  # 例：溫度, 壓力
labels = ["good", "defect", "good", "defect"]

# 模擬模型訓練與預測
predictions = ["good", "defect", "good", "defect"]

# 顯示結果
for i, (feat, label, pred) in enumerate(zip(features, labels, predictions), 1):
    print(f"零件{i}: 製程={feat}, 實際={label}, AI預測={pred}")
