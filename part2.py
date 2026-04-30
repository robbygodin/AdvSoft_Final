import pandas as pd

def comp_mean_std(closes):
    mean_val = closes["close"].mean()
    std_val = closes["close"].std()

    return mean_val, std_val