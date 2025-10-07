"""
檔案說明：
train_cnn_model.py
示範簡單 CNN 模型訓練流程（模擬）。
劇情比喻：龍哥像教練訓練新手。
"""

# 模擬訓練過程
epochs = 5
for e in range(1, epochs+1):
    loss = round(1.0 / e, 2)
    acc = round(e * 0.2, 2)
    print(f"Epoch {e}: Loss={loss}, Accuracy={acc}")

print("提示：模型逐漸學會辨識瑕疵，精準度提升")
