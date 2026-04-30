import pandas as pd
import part1, part2, part3, part4


closes = part1.get_daily("DIS")
mean, std = part2.comp_mean_std(closes)
part3.create_graph(closes)
profit, buy_day, sell_day = part4.compute_max_profit(closes)

print(f"Mean: {mean}\nStandard Deviation: {std}")
print(f"Max Profit: {profit}, Buy on: {buy_day}, Sell on: {sell_day}")


