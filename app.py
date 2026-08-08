from flask import Flask, render_template, request
import pandas as pd

app = Flask(__name__)
books_df = pd.read_csv('books.csv')

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/recommend', methods=['POST'])
def recommend():
    book_input = request.form['book_name'].lower()
    result = books_df[books_df['genre'].str.lower().str.contains(book_input)]

    if result.empty:
        result = books_df.sample(3)

    recommendations = []
    for i in range(len(result)):
        recommendations.append(result.iloc[i]['title'] + " by " + result.iloc[i]['author'])

    return render_template('index.html', recommendations=recommendations)

if __name__ == '__main__':
    app.run(debug=True)
