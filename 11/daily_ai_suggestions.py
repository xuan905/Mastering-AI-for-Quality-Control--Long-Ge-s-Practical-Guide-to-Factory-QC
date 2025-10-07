"""
檔案說明：
daily_ai_suggestions.py
根據昨日生產數據生成每日製程建議。
劇情比喻：AI 是副將，提供策略建議給龍哥。
"""

# 模擬昨日生產數據
yesterday_data = {"Oven_temp": 202, "Press_force": 98, "defects": 3}

# AI 建議
suggestions = {
    "Oven_temp": yesterday_data["Oven_temp"] - 2,
    "Press_force": yesterday_data["Press_force"],
    "Note": "烘烤溫度稍微降低，可降低缺陷率"
}

print("==== 今日 AI 製程建議 ====")
for k, v in suggestions.items():
    print(f"{k}: {v}")
