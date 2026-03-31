from flask import Flask, render_template, request

app = Flask(__name__)

current_user = {
    'username': "Muaz",
    'status': "Banned",
    'post_count': 100
}

@app.route('/', methods=['GET','POST'])
def show_profile():
    if request.method == 'POST':
        current_user['status'] = request.form.get('new_status')
    return render_template('profile.html', user=current_user)

if __name__ == '__main__':
    app.run(debug=True)