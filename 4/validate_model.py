"""
檔案說明：
validate_model.py
驗證 CNN 模型準確率與錯誤。
劇情比喻：龍哥檢查 AI 是否能正確判斷。
"""

# 模擬驗證結果
predictions = ["good", "defect", "good", "defect"]
labels =      ["good", "defect", "defect", "defect"]

correct = sum(p==l for p,l in zip(predictions, labels))
accuracy = correct / len(labels) * 100

print("==== 模型驗證結果 ====")
for i, (p, l) in enumerate(zip(predictions, labels), 1):
    status = "✅" if p==l else "❌"
    print(f"影像{i}: 預測={p}, 真實={l} {status}")

print(f"\n整體準確率: {accuracy:.2f}%")
