"""Session helpers.

    from auth import current_user, login_required, admin_required

    @app.route("/photos")
    @login_required                 # not logged in? go to the login page
    def photos(): ...

    @app.route("/admin")
    @admin_required                 # not an admin? 403 Forbidden
    def admin(): ...

When a user logs in, save what you need in the session, for example:
    session["user"] = {"id": user["u_ID"], "fname": user["u_FName"], "is_admin": bool(user["u_isAdmin"])}
Log out with session.clear().

Jinja escapes every {{ value }} for you (the same job as htmlspecialchars in PHP).
Never add |safe to anything a user typed.
"""
from functools import wraps

from flask import abort, redirect, request, session, url_for


def current_user():
    """The logged-in user's session dictionary, or None."""
    return session.get("user")


def login_required(view):
    @wraps(view)
    def wrapped(*args, **kwargs):
        if current_user() is None:
            if request.accept_mimetypes.best == "application/json" or request.headers.get("X-Requested-With") == "XMLHttpRequest":
                abort(401)                     # an AJAX call: answer with an error, not a page
            return redirect(url_for("login"))
        return view(*args, **kwargs)
    return wrapped


def admin_required(view):
    @wraps(view)
    @login_required
    def wrapped(*args, **kwargs):
        if not current_user().get("is_admin"):
            abort(403)                         # Forbidden: admins only
        return view(*args, **kwargs)
    return wrapped
