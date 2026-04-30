import pandas as pd


def max_profit(closes):
    max_profit_val = 0
    current_max_val = float("-inf")

    buy_day = sell_day = -1
    temp_sell_day = len(closes) - 1

    # Traverse backwards
    for i in range(len(closes) - 1, -1, -1):
        price = closes[i]

        if price > current_max_val:
            current_max_val = price
            temp_sell_day = i

        potential_profit = current_max_val - price

        if potential_profit > max_profit_val:
            max_profit_val = potential_profit
            buy_day = i
            sell_day = temp_sell_day

    return max_profit_val, buy_day + 1, sell_day + 1



def compute_max_profit(closes):
    closes = pd.to_numeric(closes["close"], errors="coerce").tolist()

    return max_profit(closes)