# Ders 4: Simple Notes (User Logins)

## What the lecture covers

### 1. Password Hashing

- The `User` model already has a `password_hash` column (added in Ders 3).
  It stores a **scrambled (hashed) version** of the password, never the real password.
- **Werkzeug** already ships with Flask, so you don't need to install anything. It gives you:
  - `generate_password_hash("foobar")` turns a password into a hash like
    `'scrypt:32768:8:1$DdbIPADqKg2nniws$4ab051ebb6767a...'`
  - `check_password_hash(hash, "foobar")` returns `True` if the password matches the hash
- The same password gives a different hash each time (because of the random "salt"),
  so nobody can recover the password or tell that two users share one.
- Both functions are wrapped in two `User` methods: `set_password()` and `check_password()`.

### 2. Flask-Login

- `pip install flask-login`. It remembers who is logged in while they move between pages,
  and with "Remember Me" even after the browser is closed.
- Set up in `app/__init__.py`: `login = LoginManager(app)` and `login.login_view = "login"`.
- `User` inherits from `UserMixin`, which adds `is_authenticated`, `is_active`,
  `is_anonymous` and `get_id()`.
- A **user loader** (`@login.user_loader`) turns the id stored in the session back into a
  `User`. The id arrives as a string, so it is converted with `int(id)`.

### 3. Logging in and out

- `/login` now really checks the user: it looks up the username in the database and calls
  `check_password()`. Wrong → flash "Invalid username or password". Right → `login_user()`.
- A logged-in user who opens `/login` is sent straight to the home page.
- `/logout` calls `logout_user()`.
- `base.html` shows **Login** or **Logout** depending on `current_user.is_anonymous`.

### 4. Requiring a login

- `@login_required` on a view makes it available only to logged-in users.
- An anonymous user is sent to `/login?next=/index`. After logging in, the `next` value says
  where to go back to:
  - no `next` → home page
  - a relative path like `/index` → that page
  - a full URL with a domain → home page (for safety; checked with `urlsplit(...).netloc`)
- `index.html` greets `current_user.username` instead of the old fake user,
  and the view no longer passes a `user` argument.

### 5. Kullanıcı Kaydı (User Registration)

| Field           | Rule                                                              |
|-----------------|-------------------------------------------------------------------|
| Username        | Required. Must not already exist → "Please use a different username." |
| Email           | Required, must look like an email (`Email()`, needs `pip install email-validator`). Must not already exist → "Please use a different email address." |
| Password        | Required                                                          |
| Repeat Password | Required. Must equal Password → "Field must be equal to password." |

- The login page has a "New User? Kayıt için tıkla!" link to `/register`.
- `/register` only works for anonymous users. A valid form creates the user with a hashed
  password and redirects to `/login`.

---

## What was added to Ders 4

Ders 4 started as a copy of **Uygulama 3** (the same way Ders 3 started from Uygulama 2).

| File | What changed |
|------|--------------|
| `app/__init__.py` | Creates the `LoginManager` and sets `login_view`. |
| `app/models.py` | `User` inherits `UserMixin` and got `set_password()` / `check_password()`. New `load_user()` user loader. |
| `app/forms.py` | New `RegistrationForm` with `Email()`, `EqualTo("password")`, `validate_username` and `validate_email`. |
| `app/routes.py` | `/login` checks the database and handles `next`. New `/logout` and `/register`. `/` and `/index` need a login and show the posts from the database. The old `/index/<username>` route was removed. |
| `app/templates/base.html` | Login / Logout switch. |
| `app/templates/index.html` | Uses `current_user.username`. |
| `app/templates/login.html` | Link to the register page. |
| `app/templates/register.html` | New page that shows the form and its errors in red. |

**No database migration was needed**, because `password_hash` already existed in the `User` table.

### Things to remember for the lab

- **Never save `form.password.data` directly.** Always go through `user.set_password(...)`.
- **Custom validators:** in WTForms, any method named `validate_<fieldname>` runs automatically
  for that field. Raising `ValidationError("message")` shows the message under the field.
- The sample users from `populate_db.py` have hashed passwords that aren't written down anywhere,
  so to log in, register a new user at `/register` or add one in `flask shell`:
  ```python
  u = User(username="can", email="can@mail.com")
  u.set_password("kedi")
  db.session.add(u)
  db.session.commit()
  ```
