import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import curve_fit
import scipy.stats as stats
import datetime as dt
import matplotlib.dates as mdates # dates for graph axes ig

Data1 = pd.read_csv('reactionsGivenMonth.csv')
Data2 = pd.read_csv('postsSent.csv')
# Divide everything except the 'Month' column
Data = Data1.drop(columns='Month') / Data2.drop(columns='Month')
Data['Month'] = Data1['Month']  # bring Month back in

xData = pd.to_datetime(Data["Month"])
#xData = Data['Month']
Ben = Data['Ben Lea'] + Data['xxTentCationlvr_bigfAnxx3']
yDatas = [Data['Euan Clark'], Ben, Data['James Wathen'], Data['Oliver Perry'], Data['Tommaso Fabbri']]
Labels = ["Euan Clark", "Ben Lea", "James Wathen", "Oliver Perry", "Tommaso Fabbri"]
Colours = ["blue", "yellow", "green", "orange", "red"]

for y, labelo, colour in zip(yDatas, Labels, Colours):
    plt.plot(xData, y, color = colour, label = labelo)

# Since every date is the 1st of its month, this makes it shown as month year (%b %Y)
# plt.xaxis.set_major_formatter(mdates.DateFormatter("%b %Y"))
# plt.xaxis.set_major_locator(mdates.AutoDateLocator())
# plt.autofmt_xdate()  # rotates labels so they don't overlap
plt.title("Reactions Given / Posts sent")
plt.legend()
plt.show()