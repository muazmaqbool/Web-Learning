from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def show_profile():
    new_user = {
        'username': "Muaz",
        'status': "Banned",
        'post_count': 100
    }
    return render_template('profile.html', user=new_user)

if __name__ == '__main__':
    app.run(debug=True)