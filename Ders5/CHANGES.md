# Ders 5: Changes (Profile Page and Avatars)

> This file uses ASD-STE100 Simplified Technical English.

## 1. Scope

This file gives the changes in Ders 5.
Ders 5 adds a user profile page, user avatars and a profile editor.

## 2. Origin

Ders 5 is a copy of Uygulama 4.
Ders 4 used the same method: it started as a copy of Uygulama 3.
Thus, all the pages and routes of Uygulama 4 are also in Ders 5.

## 3. Summary of the changes

| File | Change |
|------|--------|
| `app/models.py` | Added the `about_me` and `last_seen` columns to `User`. Added the `avatar()` method to `User`. |
| `app/forms.py` | Added the `EditProfileForm` class. Added `TextAreaField` and `Length` to the imports. |
| `app/routes.py` | Added the `before_request()` function. Added the `/user/<username>` route and the `/edit_profile` route. |
| `app/templates/base.html` | Added a "Profile" link to the menu. The menu shows this link only to a logged-in user. |
| `app/templates/index.html` | Removed the post markup. The page now uses `_post.html` for each post. |
| `app/templates/_post.html` | New sub-template. It shows one post with a small avatar of its author. |
| `app/templates/user.html` | New page. It shows the profile and the posts of one user. |
| `app/templates/edit_profile.html` | New page. It shows the profile editor form. |
| `migrations/versions/46aa5182705e_new_fields_in_user_model.py` | New migration. It adds the `about_me` and `last_seen` columns to the `user` table. |
| `populate_db.py` | The `show` argument now also shows `about_me` and `last_seen` for each user. |

## 4. Database changes

The `User` model has two new columns:

| Column | Type | Description |
|--------|------|-------------|
| `about_me` | `String(140)`, optional | A short text that the user writes about himself or herself. |
| `last_seen` | `DateTime`, optional | The UTC time of the last request from the user. The default value is the current UTC time. |

The migration `46aa5182705e` adds these two columns.
The command `flask db migrate -m "new fields in user model"` made this migration.
The two columns are optional, thus the rows that you have now stay valid.

## 5. User profile page

The new route `/user/<username>` shows the profile of one user.
Only a logged-in user can open this page.

The route uses `db.first_or_404()` to find the user.
If the user does not exist, the application sends a "404 Not Found" error.

The profile page shows these items:

- The avatar of the user, 128 x 128 pixels.
- The username.
- The `about_me` text, if the user wrote one.
- The `last_seen` time, with the label "Son görülme".
- The posts of the user, newest first.
- The link "Profili Düzenle". The page shows this link only on the profile of the logged-in user.

## 6. User avatars

The application does not keep avatar images.
It uses the Gravatar service.

The `User.avatar(size)` method makes the Gravatar URL for a user:

1. The method changes the email address to lowercase letters.
2. The method calculates the MD5 hash of the lowercase address.
3. The method adds the hash to `https://www.gravatar.com/avatar/`.
4. The method adds `d=identicon` and `s=<size>` to the URL.

The `d=identicon` value gives a pattern image to a user that has no Gravatar account.
The `s=<size>` value sets the width and the height of the image in pixels.

> **CAUTION:** The avatar URL contains the MD5 hash of the email address of the user. The browser sends this URL to the Gravatar service when it loads the image.

All the templates get the avatar URL from `User.avatar()`.
If you replace Gravatar with a different service, change only this method.

## 7. Jinja sub-template

The profile page and the home page show posts in the same layout.
The new file `_post.html` contains this layout.
Thus, you change the post layout in one file only.

The file `_post.html` shows these items for one post:

- The avatar of the author, 36 x 36 pixels.
- The username of the author, as a link to the profile of the author.
- The text of the post.

The pages `index.html` and `user.html` use `{% include '_post.html' %}` in their post loop.

## 8. Last seen time

The new function `before_request()` uses the `@app.before_request` decorator.
Flask runs this function before each view function.

If the user is logged in, the function sets `current_user.last_seen` to the current UTC time.
Then the function writes the change to the database.

The function uses UTC time.
UTC time is the same on all servers, thus the stored values agree.

## 9. Profile editor

The new route `/edit_profile` lets a logged-in user change his or her profile.

The `EditProfileForm` class has these fields:

| Field | Rule |
|-------|------|
| Username | Necessary. A different user must not have the same username. |
| About me | Optional. The maximum length is 140 characters. This is the length of the `about_me` column. |

The form uses a `TextAreaField` for "About me".
This field lets the user type text on more than one line.

The route operates as follows:

- On a GET request, the route puts the current username and `about_me` text into the form.
- On a valid POST request, the route saves the two values.
  Then it shows the message "Değişiklikler kayıt edildi" and opens the editor again.
- On a POST request that is not valid, the route shows the form again with the errors in red.

## 10. Differences from the slides

Ders 5 follows the lecture slides, with these three differences:

1. **Real posts on the profile page.** The slides use two sample posts in a list. Ders 5 gets the posts of the user from the database. Ders 4 used the same method on the home page.
2. **Username check in `EditProfileForm`.** The slides do not have this check. Without it, a username that a different user has causes a database error. Then the application shows a "500 Internal Server Error" page. The `validate_username()` method stops this error. It shows "Please use a different username." The method accepts the current username of the user.
3. **Author link in `_post.html`.** The username of the author is a link to the profile of the author. This link makes all the profiles easy to find.

## 11. Procedure: Prepare the database

Do these steps one time. Do them in the `Ders5` directory.

1. Type `flask db upgrade`.
   This command makes the database and all the tables, with the two new columns.
2. Type `python populate_db.py`.
   This command adds the sample users, posts and bookmarks.
3. Type `flask run`.

> **NOTE:** If you copied an `app.db` file from Ders 4 or Uygulama 4, do step 1 also. The command adds the two new columns to the `user` table. The data in the file stays.

## 12. Procedure: Do a check of the changes

1. Open `http://127.0.0.1:5000/register` in a browser.
2. Register a new user.
3. Log in with this user.
4. On the home page, make sure that each post shows a small avatar.
5. Click "Profile" in the menu.
6. Make sure that the page shows a large avatar, "Merhaba" with your username and the "Son görülme" time.
7. Click "Profili Düzenle".
8. Type a short text in "About me".
9. Click "Submit".
10. Make sure that the page shows "Değişiklikler kayıt edildi".
11. Click "Profile" in the menu.
12. Make sure that the profile shows the "About me" text.
13. Click the username of a different author on the home page.
14. Make sure that the profile of that author does not show "Profili Düzenle".
15. Open `http://127.0.0.1:5000/user/nobody`.
16. Make sure that the application shows "404 Not Found".
