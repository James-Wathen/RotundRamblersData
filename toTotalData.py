import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import curve_fit
import scipy.stats as stats
from bs4 import BeautifulSoup
import datetime as dt

with open(r"C:\Users\jmaes\OneDrive\Documents\Data Analysis\Insta Total 24-07-2026\your_instagram_activity\messages\inbox\rotundramblers_4582895411780282\message_2.html", "r", encoding="utf-8") as f:
    soup = BeautifulSoup(f, features="html.parser") #Make a beautiful soup of the file

def hasText(div):
    return div.get_text(strip=True)# returns true if has text

postTypeList = ["Video", "Image", "Attachment", "Message", "Like"]

main = soup.find("main", class_="_a706")
posts = main.find_all("div", class_="pam _3-95 _2ph- _a6-g uiBoxWhite noborder")# all posts
PostID = 0
postRows = []
reactRows = []
for post in posts:# so post is the correct singular thing to use
    PostID += 1# increment ID for each post
    user = post.find("h2", class_="_3-95 _2pim _a6-h _a6-i").get_text(strip="True")# ," "
    if user == "ㅤ":
        user = "Tommaso Fabbri"
    postType = 3 #message
    publishDate = post.find("div", class_="_3-94 _a6-o").get_text(strip="True")#Form: Mon DD, YYYY T:TT am
    text = ""
    if post.find("video"):
        postType = 0#video
    elif post.find("img"):
        postType = 1#image

    #Contents of post
    Wrapper = post.find("div", class_="_3-95 _a6-p")# includes type, details, and reactions
    contents = Wrapper.find("div")
    allParts = contents.find_all("div")# every section in the post
    for part in allParts:#looks at first div to have text contents
        if hasText(part):# has contents
            text = part.get_text(strip=True)
            if text[-11:] == "attachment.":
                postType = 2
            elif text[-7:] == "message":# from 'liked a message'
                postType = 4
            #else is a message
            break #only care about first text - rest is irrelevant

    #Reactions of post
    uls = post.find_all("ul", class_="_a6-q")
    for ul in uls:
        for li in ul.find_all("li"):#looks through first span of every 'li'
            span = li.find("span")
            reaction = next(span.stripped_strings, "")
            reacEmoji = reaction[0:1]
            reacUser = reaction[1:]
            if reacUser == "ㅤ":
                reacUser = "Tommaso Fabbri"
            reactRows.append([PostID, reacEmoji, reacUser])# add new reaction
    postRows.append([PostID, user, postTypeList[postType], text, dt.datetime.strptime(publishDate, "%b %d, %Y %I:%M %p")])

PostDF=pd.DataFrame(postRows, columns=["PostID", "User", "postType", "postContents", "Date"] )
#postMixture = PostDF[PostDF["Date"].dt.date==pd.to_datetime("2026-3-22").date()]
#print(postMixture)
ReactionsDF=pd.DataFrame(reactRows, columns=["PostID", "reacEmoji", "reacUser"])
# print(ReactionsDF)
Total1 = pd.merge(PostDF, ReactionsDF, on="PostID", how="left")
PostDF.to_csv(r"1s2s\Post2.csv", index=False)
ReactionsDF.to_csv(r"1s2s\Reactions2.csv", index=False)
Total1.to_csv(r"1s2s\Total2.csv", index = False)

# Pdf1 = pd.read_csv(r"1s2s\Post1.csv")
# Pdf2 = pd.read_csv(r"1s2s\Post2.csv")
# Post = pd.concat([Pdf1, Pdf2], ignore_index=True)
# Post.to_csv("Post.csv", index=False)

# Rdf1 = pd.read_csv(r"1s2s\Reactions1.csv")
# Rdf2 = pd.read_csv(r"1s2s\Reactions2.csv")
# Reactions = pd.concat([Rdf1, Rdf2], ignore_index=True)
# Reactions.to_csv("Reactions.csv", index=False)

# Tdf1 = pd.read_csv(r"1s2s\Total1.csv")
# Tdf2 = pd.read_csv(r"1s2s\Total2.csv")
# Total = pd.concat([Tdf1, Tdf2], ignore_index=True)
# Total.to_csv("Total.csv", index=False)




#https://beautiful-soup-4.readthedocs.io/en/latest/#making-the-soup