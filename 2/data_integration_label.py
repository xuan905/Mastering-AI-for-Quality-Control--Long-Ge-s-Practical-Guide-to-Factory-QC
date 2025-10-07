"""
檔案說明：
data_integration_label.py
整合零件檢測資料、製程參數與客訴紀錄，標註瑕疵與良品。
劇情比喻：龍哥像拼圖高手，把散落資料拼成完整畫面給 AI。
"""

# 模擬整合資料
integrated_data = [
    {"id": 1, "size": 10.0, "weight": 100.0, "defect": False},
    {"id": 2, "size": 10.02, "weight": 101.2, "defect": True},
    {"id": 3, "size": 9.98, "weight": 99.8, "defect": True},
]

print("==== 整合與標註資料 ====")
for d in integrated_data:
    status = "瑕疵" if d["defect"] else "良品"
    print(f"零件 {d['id']}: {status}, 尺寸 {d['size']:.2f}, 重量 {d['weight']:.1f}")
print("提示：AI 現在可以看到完整的標註資料，準備訓練模型")
