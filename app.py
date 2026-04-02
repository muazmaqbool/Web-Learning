from flask import Flask, render_template, request, redirect, url_for
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///sql.db'

db = SQLAlchemy(app)

@app.route('/update/<int:id>', methods=['GET','POST'])
def update_user(id):
    user_to_update = User.query.get_or_404(id)

    if request.method == 'POST':
        status_to_update = request.form.get('update_status')
        post_to_update = request.form.get('update_posts')

        user_to_update.status = status_to_update
        user_to_update.post_count = post_to_update

        db.session.commit()

        return redirect(url_for('show_profile'))
    
    return render_template('update.html', user=user_to_update)

@app.route('/delete/<int:id>')
def delete_user(id):
    user_to_delete = User.query.get_or_404(id)

    db.session.delete(user_to_delete)
    db.session.commit()

    return redirect(url_for('show_profile'))

@app.route('/', methods=['GET','POST'])
def show_profile():
    current_user = User.query.first()

    if not current_user:
        current_user = User(id=123,username="muaz",status="Setting up the db",post_count= 100)
        db.session.add(current_user)
        db.session.commit()
    if request.method == 'POST':
        form_username = request.form.get('new_username')
        new_user = User(username=form_username,status='Active',post_count=0)
        db.session.add(new_user)
        db.session.commit()
    
    all_users = User.query.all()
    return render_template('profile.html', users=all_users)


class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), nullable=False)
    status = db.Column(db.String(120), default="Active")
    post_count = db.Column(db.Integer, default=0)

with app.app_context():
    db.create_all()

if __name__ == '__main__':
    app.run(debug=True)