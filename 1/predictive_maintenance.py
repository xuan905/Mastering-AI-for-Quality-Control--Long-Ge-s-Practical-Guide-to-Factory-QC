"""
檔案說明：
predictive_maintenance.py
模擬簡單設備故障預測。
劇情比喻：AI 像守護神提醒設備可能故障。
"""

# 模擬設備運行天數
machine_days = [100, 150, 200, 250, 300]
# 簡單預測：超過 220 天設備有故障風險
for i, days in enumerate(machine_days, 1):
    risk = "⚠️ 高風險" if days > 220 else "安全"
    print(f"設備 {i}: 運行 {days} 天 → {risk}")

print("提示：龍哥可提前安排維護，避免停機")
