import matplotlib.pyplot as plt
import pandas as pd


def create_graph(closes):
    # Create x-axis: 1 to N
    x = range(1, len(closes) + 1)

    y = pd.to_numeric(closes["close"], errors="coerce").to_numpy()
    x = range(1, len(y) + 1)

    # Plot
    plt.figure()
    plt.plot(x, y)

    # Labels and title
    plt.title("DIS Closing Price")
    plt.xlabel("Trading Day (January)")
    plt.ylabel("Closing Price")
    plt.show()  