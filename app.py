from flask import Flask, render_template, request
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///sql.db'

db = SQLAlchemy(app)

@app.route('/', methods=['GET','POST'])
def show_profile():
    current_user = User.query.first()

    if not current_user:
        current_user = User(id=123,username="muaz",status="Setting up the db",post_count= 100)
        db.session.add(current_user)
        db.session.commit()
    if request.method == 'POST':
        updated_status = request.form.get('new_status')
        current_user.status = updated_status
        db.session.commit()
    return render_template('profile.html', user=current_user)


class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), nullable=False)
    status = db.Column(db.String(120), default="Active")
    post_count = db.Column(db.Integer, default=0)

with app.app_context():
    db.create_all()

if __name__ == '__main__':
    app.run(debug=True)