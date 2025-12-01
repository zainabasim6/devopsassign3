from flask import Flask, request, render_template
from database import init_db, insert_user, get_users

app = Flask(__name__)
init_db()  # ensure DB exists

@app.route('/', methods=['GET', 'POST'])
def home():
    if request.method == "POST":
        name = request.form['name']
        insert_user(name)

    users = get_users()
    return render_template('index.html', users=users)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
