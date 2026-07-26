import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import curve_fit
import scipy.stats as stats
from bs4 import BeautifulSoup
import datetime as dt

with open(r"C:\Users\jmaes\OneDrive\Documents\Data Analysis\Insta Total 24-07-2026\your_instagram_activity\messages\inbox\rotundramblers_4582895411780282\message_1.html", "r", encoding="utf-8") as f:
    soup = BeautifulSoup(f, features="html.parser") #Make a beautiful soup of the file

def hasText(div):
    return div.get_text(strip=True)# returns true if has text

postTypeList = ["Video", "Image", "Attachment", "Messagge", "Like"]

main = soup.find("main", class_="_a706")
posts = main.find_all("div", class_="pam _3-95 _2ph- _a6-g uiBoxWhite noborder")# all posts
PostID = 0
postRows = []
for post in posts:# so post is the correct singular thing to use
    PostID += 1# increment ID for each post
    user = post.find("h2", class_="_3-95 _2pim _a6-h _a6-i").get_text(strip="True")# ," "
    postType = 3 #message
    publishDate = post.find("div", class_="_3-94 _a6-o").get_text(strip="True")#Form: Mon DD, YYYY T:TT am
    text = ""
    if post.find(class_="_a6_o _3-96") and post.find("video"):
        postType = 1#video
    elif post.find(class_="_a6_o _3-96"):
        postType = 2#image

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

    reactions = [span.get_text() for span in post.find_all("span")]# all reactions on this post into list of strings
    # if reactions:
    #     #add the respective reaction to each user's list of reactions - and who they have reacted to
    #     0
    # else:
    #     #no reactions
    #     0
    postRows.append([PostID, user, postTypeList[postType], text, dt.datetime.strptime(publishDate, "%b %d, %Y %I:%M %p")])

PostDF=pd.DataFrame(postRows, columns=["PostID", "User", "postType", "postContents", "Date"] )
print(PostDF)
ReactionsDF=pd.DataFrame(columns=["PostID", "reacEmoji", "reacUser"])




#https://beautiful-soup-4.readthedocs.io/en/latest/#making-the-soup