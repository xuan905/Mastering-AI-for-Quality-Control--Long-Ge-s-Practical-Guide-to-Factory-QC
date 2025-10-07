"""
檔案說明：
simulate_environment.py
建立虛擬生產線模擬環境，定義設備參數與流程順序。
劇情比喻：龍哥在沙盤上擺放工廠模型，提前看到潛在問題。
"""

# 模擬生產線設備參數
machines = {
    "Oven": {"temperature": 200, "pressure": 5},
    "Press": {"force": 100},
    "Assembler": {"speed": 50}
}

print("==== 模擬生產線環境 ====")
for m, params in machines.items():
    print(f"{m}: {params}")
