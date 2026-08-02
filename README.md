# Recommendation Engine 2
## Popularity and Collaborative based book Recommendation System
## Project Overview
This project is a popularity and collaborative based recommendation system that recommends relevant Books based on a user's input. The user enters a book-title, and the system retrieves the most wanted books that rated by many users using pivot table and cosine similarity.
## Dataset Information
Source: Kaggle 
Total Rows and columns in Book Data : 271360 and 8
Total Rows and columns in Ratings Data : 1149780 and 3
Total Rows and columns in User Data : 278858 and 3
## Exploratory Data Analysis
No missing values
No duplicate records
Combined Ratings dataset with Book dataset
### Popularity Based Recommendation
found number of ratings and average ratings
filtered the books that have more than 500 number of ratings
### Collaborative Based Recommendation
#### To improve the quality of the user 
filtered the users who rated more than 500 books
#### To improve the quality of the books
filtered the books which have rated more than 60 number of ratings each
## Recommendation Workflow
Pivot Table across the books, user_id and the ratings
Calculate cosine similarity between the books in order to the users' ratings
Rank Books based on similarity scores
Retrieve the top matching recommendations
## Technologies Used
Python
Pandas
Scikit-learn
Flask
Render
## Future Improvements
Auto-suggestions while typing
Better handling of empty or irrelevant queries
Hybrid recommendation system
## Live Demo
![Book_Recommendation System](https://book-recommendation-3-1g0z.onrender.com/recommend)
## Author
Nubula H
Data Science & Machine Learning Learner
