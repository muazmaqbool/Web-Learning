from flask import Flask

app = Flask(__name__)

@app.route('/')
def show_profile():
    new_user = {
        'username': "Muaz",
        'status': "Banned",
        'post_count': 100
    }
    return f"<h1>{new_user['username']}</h1><p>Status: {new_user['status']}</p><p>Post Count: {new_user['post_count']}</p>"

if __name__ == '__main__':
    app.run(debug=True)