<<<<<<< HEAD
from flask import Flask, render_template, request
import pickle
import numpy as np

popular_df = pickle.load(open('popular.pkl', 'rb'))
pt = pickle.load(open('pt.pkl', 'rb'))
books = pickle.load(open('book.pkl', 'rb'))
similarity_scores = pickle.load(open('cosine_sim.pkl', 'rb'))

app = Flask(__name__) #create my flask app
@app.route('/') #adress of the home page

def index():
    return render_template('index.html',
                           book_name = list(popular_df['Book-Title'].values),
                           author = list(popular_df['Book-Author'].values),
                           image = list(popular_df['Image-URL-M'].values),
                           votes = list(popular_df['num_ratings'].values),
                           rating = list(popular_df['avg_ratings'].values)
                           )

@app.route('/recommend') #address of the recommend page
def recommend_ui():
    return render_template('recommend.html',
                           book_name = list(popular_df['Book-Title'].values),  #index = 0
                           image = list(popular_df['Image-URL-M'].values), #index = 2
                           author = list(popular_df['Book-Author'].values) #index = 1
                           )

@app.route('/recommend_books', methods = ['POST']) #address of the recommend_books page
def recommend():
    user_input = request.form.get('user_input')
    index = np.where(pt.index == user_input)[0][0]
    similar_items = sorted(list(enumerate(similarity_scores[index])), key=lambda x: x[1], reverse=True)[1:6]

    data = []
    for i in similar_items:
        item = []
        temp_df = books[books['Book-Title'] == pt.index[i[0]]]
        item.extend(list(temp_df.drop_duplicates('Book-Title')['Book-Title'].values))
        item.extend(list(temp_df.drop_duplicates('Book-Title')['Book-Author'].values))
        item.extend(list(temp_df.drop_duplicates('Book-Title')['Image-URL-M'].values))

        data.append(item)
    print(data)

    return render_template('recommend.html', data = data,
                        book_name = list(popular_df['Book-Title'].values),
                        author = list(popular_df['Book-Author'].values))

if __name__ == '__main__':
=======
from flask import Flask, render_template, request
import pickle
import numpy as np

popular_df = pickle.load(open('popular.pkl', 'rb'))
pt = pickle.load(open('pt.pkl', 'rb'))
books = pickle.load(open('book.pkl', 'rb'))
similarity_scores = pickle.load(open('cosine_sim.pkl', 'rb'))

app = Flask(__name__) #create my flask app
@app.route('/') #adress of the home page

def index():
    return render_template('index.html',
                           book_name = list(popular_df['Book-Title'].values),
                           author = list(popular_df['Book-Author'].values),
                           image = list(popular_df['Image-URL-M'].values),
                           votes = list(popular_df['num_ratings'].values),
                           rating = list(popular_df['avg_ratings'].values)
                           )

@app.route('/recommend') #address of the recommend page
def recommend_ui():
    return render_template('recommend.html',
                           book_name = list(popular_df['Book-Title'].values),  #index = 0
                           image = list(popular_df['Image-URL-M'].values), #index = 2
                           author = list(popular_df['Book-Author'].values) #index = 1
                           )

@app.route('/recommend_books', methods = ['POST']) #address of the recommend_books page
def recommend():
    user_input = request.form.get('user_input')
    index = np.where(pt.index == user_input)[0][0]
    similar_items = sorted(list(enumerate(similarity_scores[index])), key=lambda x: x[1], reverse=True)[1:6]

    data = []
    for i in similar_items:
        item = []
        temp_df = books[books['Book-Title'] == pt.index[i[0]]]
        item.extend(list(temp_df.drop_duplicates('Book-Title')['Book-Title'].values))
        item.extend(list(temp_df.drop_duplicates('Book-Title')['Book-Author'].values))
        item.extend(list(temp_df.drop_duplicates('Book-Title')['Image-URL-M'].values))

        data.append(item)
    print(data)

    return render_template('recommend.html', data = data,
                        book_name = list(popular_df['Book-Title'].values),
                        author = list(popular_df['Book-Author'].values))

if __name__ == '__main__':
>>>>>>> 815093e0baa75abf2452f68377327f2f643d9f96
    app.run(debug = True)  