"""CITPics - CIT 313 Semester Project starter (Flask + SQLite + jQuery).

Bring in your Bootstrap Project: copy its templates/ and static/ folders over these,
then copy its routes below. Your templates work as they are.

Files:
  app.py      routes (one function per page or AJAX call)
  db.py       the Database class: every query goes through get_db()
  auth.py     current_user(), @login_required, @admin_required
  schema.sql  the tables and the admin user. Add your customer's tables at the bottom.
"""
import os

from flask import Flask, render_template

import db
from auth import current_user

app = Flask(__name__)
app.config.update(
    # Signs the session cookie. Fine for class; a real deployment sets SECRET_KEY outside the code.
    SECRET_KEY=os.environ.get("SECRET_KEY", "citpics-dev-only-change-me"),
    DATABASE=os.path.join(app.instance_path, "citpics.sqlite"),
    UPLOAD_FOLDER=os.path.join(app.root_path, "static", "uploads"),
    MAX_CONTENT_LENGTH=8 * 1024 * 1024,   # uploads over 8 MB get a 413 error
)
db.init_app(app)


@app.context_processor
def add_user_to_templates():
    # Lets every template use {{ user }} (None when nobody is logged in).
    return {"user": current_user()}


@app.route("/")
def home():
    # Quick check that Flask can reach the database. Replace with your real home page.
    count = db.get_db().query_one("SELECT COUNT(*) AS n FROM user")["n"]
    return render_template("index.html", user_count=count)


@app.route("/login", methods=["GET", "POST"])
def login():
    # TODO: on POST, look the user up by email, check the password with check_password_hash(),
    #       save the user in the session, and redirect (admins to /admin, everyone else to /photos).
    #       On a bad email or password, show the form again with one message for both cases.
    return render_template("login.html")


# TODO: the rest of CITPics (see the handout's core requirements):
#   /register  /logout  /photos  /upload  /photo/<int:p_id>  /admin
#   and the AJAX routes: add a comment, like a photo, a user's photos for the admin, delete a photo.


if __name__ == "__main__":
    # Codio serves the preview on port 3000, and the app must listen on 0.0.0.0
    app.run(debug=True, host="0.0.0.0", port=3000)
