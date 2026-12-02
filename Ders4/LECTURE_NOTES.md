# Ders 4: Simple Notes

## What the lecture covers

The slides cover two topics.

### 1. Password Hashing

- The `User` model already has a `password_hash` column (added in Ders 3).
  It stores a **scrambled (hashed) version** of the password, never the real password.
- Hashing is hard to get right yourself, so you use a trusted library instead.
- **Werkzeug** already ships with Flask, so you don't need to install anything. It gives you:
  - `generate_password_hash("foobar")` turns a password into a hash like
    `'scrypt:32768:8:1$DdbIPADqKg2nniws$4ab051ebb6767a...'`
  - `check_password_hash(hash, "foobar")` returns `True` if the password matches the hash

Why it matters: if someone steals the database, they only see hashes, not real passwords.
The same password gives a different hash each time (because of the random "salt"),
but `check_password_hash` can still verify it.

### 2. Kullanıcı Kaydı (User Registration)

The slide shows a **Register** page with four fields:

| Field           | Rule                                                              |
|-----------------|-------------------------------------------------------------------|
| Username        | Required. Must not already exist → "Please use a different username." |
| Email           | Required. Must not already exist → "Please use a different email address." |
| Password        | Required                                                          |
| Repeat Password | Required. Must equal Password → "Field must be equal to password." |

When the form is valid, the new user is saved to the database **with a hashed password**.

---

## What was added to Ders 4

Ders 4 started as a copy of **Uygulama 3** (the same way Ders 3 started from Uygulama 2).
Then only the lecture topics were added on top:

| File | What changed |
|------|--------------|
| `app/models.py` | `User` got two methods: `set_password(password)` (hashes and stores it) and `check_password(password)` (returns True or False). |
| `app/forms.py` | New `RegistrationForm` with the four fields. `EqualTo("password")` checks the repeat password. `validate_username` and `validate_email` check the database for duplicates. |
| `app/routes.py` | New `/register` route: if the form is valid, it creates the `User`, calls `set_password`, saves it, shows a flash message and redirects to `/login`. |
| `app/templates/register.html` | New page that shows the form and its errors in red, in the same style as `login.html`. |

**No database migration was needed**, because `password_hash` already existed in the `User` table.

### Things to remember for the lab

- **Custom validators:** in WTForms, any method named `validate_<fieldname>` runs automatically
  for that field. Raising `ValidationError("message")` shows the message under the field.
- **Never save `form.password.data` directly.** Always go through `user.set_password(...)`.
- **Test it in `flask shell`:**
  ```python
  u = User(username="susan", email="susan@example.com")
  u.set_password("mypassword")
  u.password_hash                 # 'scrypt:...'
  u.check_password("mypassword")  # True
  u.check_password("wrong")       # False
  ```

### Not covered by these slides (so not in Ders 4)

- The login page does **not** check the password yet. It still only shows a flash message.
- There is no "logged in" state (no Flask-Login), and no Register link in the menu.
  Open `http://127.0.0.1:5000/register` directly.
- The email field doesn't check the email format, only that it isn't empty and isn't already used.
