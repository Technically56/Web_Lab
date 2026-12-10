import os
from datetime import UTC, datetime
from urllib.parse import urlsplit

import sqlalchemy as sa
from flask import flash, redirect, render_template, request, url_for
from flask_login import current_user, login_required, login_user, logout_user

from app import app, db
from app.forms import (
    ChangePasswordForm,
    EditProfileForm,
    ForgetPasswordForm,
    LoginFeedbackForm,
    LoginForm,
    RegistrationForm,
)
from app.models import Post, User


@app.before_request
def before_request():
    if current_user.is_authenticated:
        current_user.last_seen = datetime.now(UTC)
        db.session.commit()


@app.route("/")
@app.route("/index")
@login_required
def index():
    posts = db.session.scalars(sa.select(Post).order_by(Post.timestamp.desc())).all()
    return render_template("index.html", title="Home", posts=posts)


@app.route("/login", methods=["GET", "POST"])
def login():
    if current_user.is_authenticated:
        return redirect(url_for("index"))
    form = LoginForm()
    if form.validate_on_submit():
        user = db.session.scalar(
            sa.select(User).where(User.username == form.username.data)
        )
        if user is None or not user.check_password(form.password.data):
            flash("Invalid username or password")
            return redirect(url_for("login"))
        login_user(user, remember=form.remember_me.data)
        next_page = request.args.get("next")
        if not next_page or urlsplit(next_page).netloc != "":
            next_page = url_for("index")
        return redirect(next_page)
    return render_template("login.html", title="Sign In", form=form)


@app.route("/logout")
def logout():
    logout_user()
    return redirect(url_for("index"))


@app.route("/forget_password", methods=["GET", "POST"])
def forget_password():
    form = ForgetPasswordForm()
    if form.validate_on_submit():
        return redirect(url_for("login"))
    return render_template("forget_password.html", title="Forget Password", form=form)


@app.route("/about")
def about():
    return render_template("about.html", title="About")


@app.route("/login_feedback", methods=["GET", "POST"])
def login_feedback():
    form = LoginFeedbackForm()
    if form.validate_on_submit():
        flash(f"Feedback submitted by {form.name.data}, email={form.email.data}")
        feedback_path = os.path.join(app.root_path, "feedback.txt")
        with open(feedback_path, "a", encoding="utf-8") as f:
            f.write(
                f"Feedback: {form.feedback.data}\nName: {form.name.data}\nEmail: {form.email.data}\n\n"
            )
        return redirect(url_for("index"))

    return render_template("feedback.html", title="Feedback", form=form)


@app.route("/register", methods=["GET", "POST"])
def register():
    if current_user.is_authenticated:
        return redirect(url_for("index"))
    form = RegistrationForm()
    if form.validate_on_submit():
        user = User(username=form.username.data, email=form.email.data)
        user.set_password(form.password.data)
        db.session.add(user)
        db.session.commit()
        flash("Congratulations, you are now a registered user!")
        return redirect(url_for("login"))
    return render_template("register.html", title="Register", form=form)


@app.route("/change_password", methods=["GET", "POST"])
@login_required
def change_password():
    form = ChangePasswordForm()
    if form.validate_on_submit():
        if not current_user.check_password(form.current_password.data):
            form.current_password.errors.append("Current password is incorrect.")
        else:
            current_user.set_password(form.new_password.data)
            db.session.commit()
            flash("Your password has been changed.")
            return redirect(url_for("index"))
    return render_template("change_password.html", title="Change Password", form=form)


@app.route("/user/<username>")
@login_required
def user(username):
    user = db.first_or_404(sa.select(User).where(User.username == username))
    posts = db.session.scalars(
        user.posts.select().order_by(Post.timestamp.desc())
    ).all()
    return render_template("user.html", title=user.username, user=user, posts=posts)


@app.route("/edit_profile", methods=["GET", "POST"])
@login_required
def edit_profile():
    form = EditProfileForm(current_user.username)
    if form.validate_on_submit():
        current_user.username = form.username.data
        current_user.about_me = form.about_me.data
        current_user.department = form.department.data
        db.session.commit()
        flash("Değişiklikler kayıt edildi")
        return redirect(url_for("edit_profile"))
    elif request.method == "GET":
        form.username.data = current_user.username
        form.about_me.data = current_user.about_me
        form.department.data = current_user.department
    return render_template("edit_profile.html", title="Edit Profile", form=form)
