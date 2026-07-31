I plan for the csv to store each post, minus the like posts:
Post: PostID, User, Post Type, Post contents, Date of Post
Reaction: PostID, Reaction(emoji), Reaction(user)

Post type: Attachment, Photo, Video, Message

This allows us to know who liked who's posts.
We can get rates of each user's reactions by just looking at last three columns for rows that have non 0 result.
We can look at row [0] and [3] to look at who liked who's posts the most and so on. 

Image: <a class="_a6_o _3-96"> 
video: <video ... class="_a6_o _3-96">
Attachment: only differentiated by first non empty div containing attachment. at the end.
Message is just none of those.
Method:
Assume message, check for image and video classes, then set assignment if that's the case.




The html is set up, each post is on the 4th indent
The following classes:
"pam _3-95 _2ph- _a6-g uiBoxWhite noborder" - encapsulates a post
"_3-95 _2pim _a6-h _a6-i" - is followed by the user
"_3-95 _a6-p" - contents of post
"_a6-q" - contains reactions
"_3-94 _a6-o" - date

Each post includes:
<h2 class="_3-95 _2pim _a6-h _a6-i">___</h2>
<div class="_3-95 _a6-p">
    <div>
        <div></div>
        <div>___ sent a ___ {or} the message</div>
        <div></div>
    </div>
    <div class="_3-94 _a6-o">Mon DD, YYYY T:TT am</div>
</div>
If a post includes '___ liked a message' it means the person double tapped to react
Done.

Next:
- Make sure vid`eo and photos are showing up
- implement reaction data frame and its features
- code information that we want from it:
    - make function to convert to csv to graph - show data`

Questions:
Graph: Reactions in each month given by each user.
    Each user has a list for reactions per month, go through each total, if reaction is not empty:  
        Increment variable, then when month value changes, add variable to list, reset variable
Graph: Reactions in each month received by each user
    
Graph: Reactions in each month total
Graph: Posts in each month by each user
Graph: Posts in each month total

Leaderboard: Reactions given per user
Leaderboard: Reactions received per user
Leaderboard: Reaction emoji with top user beside
Leaderboard: Posts sent per user
Leaderboard: Post type with top user beside
