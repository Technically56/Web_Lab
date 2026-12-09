# Web_Lab

Web programming laboratory exercises and practices built with Python and Flask.

## 📂 Project Structure

```text
Web_Lab/
├── Ders1/                  # Lesson 1: Introduction to Flask
│   ├── app/
│   │   ├── templates/      # Jinja2 templates (base.html, index.html)
│   │   ├── __init__.py     # Flask app initialization
│   │   └── routes.py       # Route handlers and URL parameter examples
│   └── web_lab.py          # Application entry point
├── Uygulama1/              # Practice 1: Library Application
│   ├── app/
│   │   ├── templates/      # Templates with inheritance and conditionals
│   │   ├── __init__.py     # Flask app initialization
│   │   └── routes.py       # Library routes and data passing
│   └── main.py             # Application entry point
├── Ders2/                  # Lesson 2: Web Forms
│   ├── app/
│   │   ├── templates/      # Login, forgot password and about pages
│   │   ├── __init__.py     # Flask app initialization
│   │   ├── forms.py        # Flask-WTF form classes
│   │   └── routes.py       # Page and form handling routes
│   ├── config.py           # Application configuration
│   └── web_lab.py          # Application entry point
├── Uygulama2/              # Practice 2: Login Feedback Form
│   ├── app/
│   │   ├── templates/      # Ders2 pages plus the feedback page
│   │   ├── __init__.py     # Flask app initialization
│   │   ├── feedback.txt    # Saved feedback submissions
│   │   ├── forms.py        # Ders2 forms plus the feedback form
│   │   └── routes.py       # Ders2 routes plus the feedback route
│   ├── config.py           # Application configuration
│   └── web_lab.py          # Application entry point
├── Ders3/                  # Lesson 3: Databases and Migrations
│   ├── app/
│   │   ├── templates/      # Pages carried over from Uygulama2
│   │   ├── __init__.py     # Flask app, database and migration setup
│   │   ├── forms.py        # Flask-WTF form classes
│   │   ├── models.py       # User and Post database models
│   │   └── routes.py       # Page and form handling routes
│   ├── migrations/         # Flask-Migrate migration scripts
│   ├── .flaskenv           # Sets FLASK_APP for the flask command
│   ├── config.py           # Application and database configuration
│   ├── populate_db.py      # Adds sample users and posts
│   └── web_lab.py          # Application entry point and flask shell setup
├── Uygulama3/              # Practice 3: Post Bookmarks
│   ├── app/
│   │   ├── templates/      # Pages carried over from Ders3
│   │   ├── __init__.py     # Flask app, database and migration setup
│   │   ├── forms.py        # Flask-WTF form classes
│   │   ├── models.py       # User, Post and Bookmark database models
│   │   └── routes.py       # Page and form handling routes
│   ├── migrations/         # Flask-Migrate migration scripts
│   ├── .flaskenv           # Sets FLASK_APP for the flask command
│   ├── config.py           # Application and database configuration
│   ├── populate_db.py      # Seeds sample data; also supports `show` and `wipe`
│   └── web_lab.py          # Application entry point and flask shell setup
├── Ders4/                  # Lesson 4: User Logins
│   ├── app/
│   │   ├── templates/      # Pages carried over from Uygulama3, plus register.html
│   │   ├── __init__.py     # Flask app, database, migration and Flask-Login setup
│   │   ├── forms.py        # Flask-WTF form classes, including RegistrationForm
│   │   ├── models.py       # User (password hashing, UserMixin), Post and Bookmark models
│   │   └── routes.py       # Login, logout, register and protected page routes
│   ├── migrations/         # Flask-Migrate migration scripts
│   ├── .flaskenv           # Sets FLASK_APP for the flask command
│   ├── config.py           # Application and database configuration
│   ├── LECTURE_NOTES.md    # Short explanation of the lesson and what was added
│   ├── populate_db.py      # Seeds sample data; also supports `show` and `wipe`
│   └── web_lab.py          # Application entry point and flask shell setup
├── Uygulama4/              # Practice 4: Change Password
│   ├── app/
│   │   ├── templates/      # Pages carried over from Ders4, plus change_password.html
│   │   ├── __init__.py     # Flask app, database, migration and Flask-Login setup
│   │   ├── forms.py        # Ders4 forms plus ChangePasswordForm
│   │   ├── models.py       # User (password hashing, UserMixin), Post and Bookmark models
│   │   └── routes.py       # Ders4 routes plus /change_password
│   ├── migrations/         # Flask-Migrate migration scripts
│   ├── .flaskenv           # Sets FLASK_APP for the flask command
│   ├── config.py           # Application and database configuration
│   ├── populate_db.py      # Seeds sample data; also supports `show` and `wipe`
│   └── web_lab.py          # Application entry point and flask shell setup
├── Ders5/                  # Lesson 5: Profile Page and Avatars
│   ├── app/
│   │   ├── templates/      # Pages carried over from Uygulama4, plus user.html, _post.html and edit_profile.html
│   │   ├── __init__.py     # Flask app, database, migration and Flask-Login setup
│   │   ├── forms.py        # Uygulama4 forms plus EditProfileForm
│   │   ├── models.py       # User (avatar(), about_me, last_seen), Post and Bookmark models
│   │   └── routes.py       # Uygulama4 routes plus before_request, /user/<username> and /edit_profile
│   ├── migrations/         # Flask-Migrate migration scripts, including the new user fields
│   ├── .flaskenv           # Sets FLASK_APP for the flask command
│   ├── CHANGES.md          # What changed in Ders5, written in ASD-STE100 Simplified Technical English
│   ├── config.py           # Application and database configuration
│   ├── populate_db.py      # Seeds sample data; also supports `show` and `wipe`
│   └── web_lab.py          # Application entry point and flask shell setup
├── .gitignore              # Files left out of version control
├── requirements.txt        # Pinned Python dependencies
└── LICENSE                 # MIT License
```

### Modules Overview

- **`Ders1`**: Introduction to basic Flask web development concepts:
  - Package-based application structure (`app/` package)
  - Routing and dynamic URL parameters (`/`, `/index`, `/<username>`)
  - Jinja2 template inheritance (`base.html`) and view rendering (`index.html`)

- **`Uygulama1`**: A simple library book management practice:
  - Passing structured collections (book records) to Jinja2 templates
  - Conditional rendering (reading status check)
  - Template navigation and URL generation (`url_for`)

- **`Ders2`**: Builds on `Ders1` with web forms:
  - Application configuration through a `Config` class
  - Login and forgot password forms with Flask-WTF, including validation and CSRF protection
  - Flash messages and redirects after form submission

- **`Uygulama2`**: Builds on `Ders2` with a login feedback form:
  - A new form class with its own route and template
  - Saving submitted feedback to `app/feedback.txt`

- **`Ders3`**: Builds on `Uygulama2` with a database:
  - `User` and `Post` SQLAlchemy models with a one-to-many relationship, stored in SQLite
  - Schema migrations with Flask-Migrate (`flask db`)
  - Sample data from `populate_db.py`, with passwords stored as scrypt hashes
  - A `flask shell` setup that provides `sa`, `so`, `db`, `User` and `Post`

- **`Uygulama3`**: Builds on `Ders3` with bookmarks:
  - A `Bookmark` model linking a `User` to a `Post` they bookmarked, with its own timestamp
  - `populate_db.py` seeds users, posts and bookmarks, and also takes a `show` argument to print them as tables or a `wipe` argument to delete all rows after confirmation

- **`Ders4`**: Builds on `Uygulama3` with user logins:
  - `User.set_password()` and `User.check_password()`, using Werkzeug's `generate_password_hash` and `check_password_hash`
  - Flask-Login: `User` inherits `UserMixin`, a user loader reads the logged-in user from the session, and `/login` checks the username and password against the database
  - A `/logout` route, and a menu that shows Login or Logout depending on `current_user`
  - `@login_required` on the home page, with a safe redirect back to the `next` page after login
  - A `RegistrationForm` with username, email (format checked with `Email()`), password and repeat password fields; it rejects a username or email that is already taken and a repeated password that doesn't match
  - A `/register` page, linked from the login page, that creates the user with a hashed password and redirects to the login page

- **`Uygulama4`**: Builds on `Ders4` with a change password page:
  - A `ChangePasswordForm` with current password, new password and repeat new password fields; it rejects a repeated password that doesn't match and a new password equal to the current one
  - A `/change_password` page, available only to logged-in users and linked from the menu, that checks the current password before saving the new one as a hash

- **`Ders5`**: Builds on `Uygulama4` with user profiles and avatars:
  - A `/user/<username>` profile page (login required) that uses `db.first_or_404()` and lists that user's posts, with a Profile link in the menu
  - `User.avatar(size)`, which builds a Gravatar URL from the MD5 hash of the lowercased email, with `d=identicon` for users without a Gravatar
  - A `_post.html` sub-template, shared by the home and profile pages with `{% include %}`, that shows each post with its author's avatar and a link to their profile
  - New `about_me` and `last_seen` columns on `User`, added by a Flask-Migrate migration
  - An `@app.before_request` handler that records `last_seen` in UTC on every request from a logged-in user
  - An `EditProfileForm` (username, and an `about_me` text area limited to 140 characters) and a `/edit_profile` page, linked from your own profile, that pre-fills the form and saves the changes
  - See [`Ders5/CHANGES.md`](Ders5/CHANGES.md) for the full list of changes and the places where Ders5 differs from the slides

---

## 🚀 Getting Started

### Prerequisites

- Python 3.11+

### Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/Technically56/Web_Lab.git
   cd Web_Lab
   ```

2. (Optional) Create and activate a virtual environment:
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   # On Windows: .venv\Scripts\activate
   ```

3. Install required packages:
   ```bash
   pip install -r requirements.txt
   ```

### Configuration

`Ders2`, `Uygulama2`, `Ders3`, `Uygulama3`, `Ders4`, `Uygulama4` and `Ders5` read `SECRET_KEY` from the environment and fall back to a development value if it isn't set. Set your own value anywhere other than local development.

`Ders3`, `Uygulama3`, `Ders4`, `Uygulama4` and `Ders5` also read `DATABASE_URL` from the environment and otherwise fall back to a SQLite file, `app.db`, in their own directory.

---

## 💻 Running the Projects

Each directory is a standalone Flask application. Run the commands below from the repository root.

### Run Ders 1

```bash
cd Ders1
flask --app web_lab run
```
Visit `http://127.0.0.1:5000/` or `http://127.0.0.1:5000/YourName` in your browser.

### Run Uygulama 1

```bash
cd Uygulama1
flask --app main run
```
Visit `http://127.0.0.1:5000/` or `http://127.0.0.1:5000/mylibrary` in your browser.

### Run Ders 2

```bash
cd Ders2
flask --app web_lab run
```
Visit `http://127.0.0.1:5000/login`, `http://127.0.0.1:5000/forget_password` or `http://127.0.0.1:5000/about` in your browser.

### Run Uygulama 2

```bash
cd Uygulama2
flask --app web_lab run
```
Visit `http://127.0.0.1:5000/login_feedback` in your browser.

### Run Ders 3

```bash
cd Ders3
flask db upgrade
python populate_db.py
flask run
```
`flask db upgrade` creates the database and its tables, and `populate_db.py` adds the sample data. You only need these two commands the first time.

Visit `http://127.0.0.1:5000/` in your browser, or use `flask shell` to work with the models directly:

```python
db.session.scalars(sa.select(User)).all()
```

### Run Uygulama 3

```bash
cd Uygulama3
flask db upgrade
python populate_db.py
flask run
```
`flask db upgrade` creates the database and its tables, and `populate_db.py` adds the sample users, posts and bookmarks. You only need these two commands the first time.

Visit `http://127.0.0.1:5000/` in your browser.

Use `populate_db.py` to inspect or reset the sample data:

```bash
python populate_db.py show   # print users, posts and bookmarks as tables
python populate_db.py wipe   # delete all rows from the database (asks for confirmation)
```

### Run Ders 4

```bash
cd Ders4
flask db upgrade
python populate_db.py
flask run
```
`flask db upgrade` creates the database and its tables, and `populate_db.py` adds the sample users, posts and bookmarks. You only need these two commands the first time.

Visit `http://127.0.0.1:5000/` in your browser. The home page needs a login, so you are sent to the login page first. The sample users' passwords aren't published, so create an account at `http://127.0.0.1:5000/register` (or from the "Kayıt için tıkla!" link) and log in with it. You can also add a user in `flask shell`:

```python
u = User(username="can", email="can@mail.com")
u.set_password("kedi")
u.check_password("kedi")    # True
u.check_password("wrong")   # False
db.session.add(u)
db.session.commit()
```

### Run Uygulama 4

```bash
cd Uygulama4
flask db upgrade
python populate_db.py
flask run
```
Set up the database the same way as Ders 4, register a user and log in. Then use the Change Password link in the menu, or visit `http://127.0.0.1:5000/change_password`.

### Run Ders 5

```bash
cd Ders5
flask db upgrade
python populate_db.py
flask run
```
Set up the database the same way as Ders 4, register a user and log in. `flask db upgrade` also applies the migration that adds the `about_me` and `last_seen` columns.

Use the Profile link in the menu to open your profile at `http://127.0.0.1:5000/user/<username>`, then "Profili Düzenle" to change your username or add an "About me" text. Click any author's name on the home page to open their profile. Avatars come from Gravatar, so the images need an internet connection.

---

## 📄 License

This project is licensed under the [MIT License](LICENSE).
