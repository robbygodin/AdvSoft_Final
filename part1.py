from Appendix1 import export_daily_close_onecol
import pandas as pd


def get_daily(ticker):
    # Get daily close of DIS
    daily = export_daily_close_onecol(
        csv_path="SP500.min.2023Jan.bars.csv",
        out_txt_path=f"{ticker}_close.txt",
        ticker=ticker,
        start_date="2023-01-01",
        end_date="2023-01-31",
    )


    # Read close data into df
    return pd.read_csv(f"{ticker}_close.txt", header=None, names=["close"])