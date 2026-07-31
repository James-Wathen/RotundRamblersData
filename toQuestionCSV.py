import pandas as pd
import numpy as np
import csv
import re
import matplotlib.pyplot as plt
from scipy.optimize import curve_fit
import scipy.stats as stats
from datetime import datetime

#Reactions = np.loadtxt('Total.csv', delimiter = ',', skiprows = 1, unpack = False)
#make csv of reactions given: 
#Month, user, user, user, user, user
#26/7 ,    3,   23,   12,    3,   12

#James Wathen, Euan Clark, xxTentCationlvr_bigfAnxx3, Ben Lea, Oliver Perry, Tommaso Fabbri
#Rows of 2d list contain each monthly count to keep months consistent
#Go through list, if non emtpy reactUser then:
#   Put name in next element of row 0 if not already there
#   If month value is different then make new row with that new value on column 0 on next row
#   Increment same element of current month's row
def clean_username(raw):# this solves issue with taking first character not working for some emojis
    raw = raw.strip()
    match = re.search(r'\w', raw, flags=re.UNICODE)  # first letter/digit/underscore
    return raw[match.start():].strip() if match else raw

Table = [["Month"]]
totalDF = pd.read_csv("Total.csv", delimiter = ',')
reactionsDF = pd.read_csv("Reactions.csv", delimiter=',')
Month = datetime(1, 1, 1)
rowInd = 0
for index, row in totalDF.iterrows():
    #This is the user who is being incremented for being there
    User = clean_username(str(row["User"]))
    if pd.notna(User):# only do stuff if there is a user
        #Just making the table:
        Date = pd.to_datetime(row["Date"]).date()
        Date = datetime(Date.year, Date.month, 1)# Date is from Row, Month is from previous Row
        if Date != Month:# moved to a new month
            Month = Date
            rowInd += 1# new things are now added onto the next row
            Table.append([Month])# this row is created
            #reactionsGiven[rowInd][0] = Month id first element in row
        if User not in Table[0] :# user must be added
            Table[0].append(User)#append a column for them
            for r in Table[1:]:
                r.append(0)
        colIdx = Table[0].index(User) # position of name of new person on row 0
        while len(Table[rowInd]) <= colIdx:  # while current row is less than new row 0, append another 0
            Table[rowInd].append(0)    
        #Actual Data:  
        #Table[rowInd][Table[0].index(User)] += 1 #increment this persons count for this month
        #Increment for number of reactions on post
        Table[rowInd][Table[0].index(User)] += (reactionsDF["PostID"]==row["PostID"]).sum()
# Make sure all NaN is filled with 0s:
width = len(Table[0])
for r in Table[1:]:
    while len(r) < width:
        r.append(0)

with open("reactionsReceived.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerows(Table)
reactions = pd.DataFrame(Table[1:], columns=Table[0])# skips column title row, and puts that in columns for df

#Go through total, 
# Month, poster: (reactions received, posts sent), poster, poster
# Month, poster: (reactions received, posts sent), poster, poster


# go throught each post to count
# each person has a leaderboard of who they like the most