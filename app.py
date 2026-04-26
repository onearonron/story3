import sqlite3
from pathlib import Path

from flask import Flask, abort, g, redirect, render_template, request, url_for


BASE_DIR = Path(__file__).resolve().parent
DATABASE_PATH = BASE_DIR / "board.db"

app = Flask(__name__)


def get_db() -> sqlite3.Connection:
    if "db" not in g:
        g.db = sqlite3.connect(DATABASE_PATH)
        g.db.row_factory = sqlite3.Row
    return g.db


@app.teardown_appcontext
def close_db(_exception: BaseException | None) -> None:
    db = g.pop("db", None)
    if db is not None:
        db.close()


def init_db() -> None:
    db = sqlite3.connect(DATABASE_PATH)
    db.execute(
        """
        CREATE TABLE IF NOT EXISTS post (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            content TEXT NOT NULL,
            created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
        )
        """
    )
    db.commit()
    db.close()


@app.route("/")
def home():
    return redirect(url_for("post_list"))


@app.route("/posts")
def post_list():
    posts = get_db().execute(
        "SELECT id, title, content, created_at FROM post ORDER BY id DESC"
    ).fetchall()
    return render_template("post_list.html", posts=posts)


@app.route("/posts/<int:post_id>")
def post_detail(post_id: int):
    post = get_db().execute(
        "SELECT id, title, content, created_at FROM post WHERE id = ?",
        (post_id,),
    ).fetchone()
    if post is None:
        abort(404)
    return render_template("post_detail.html", post=post)


@app.route("/posts/new", methods=["GET", "POST"])
def post_create():
    error_message = ""

    if request.method == "POST":
        title = request.form.get("title", "").strip()
        content = request.form.get("content", "").strip()

        if not title or not content:
            error_message = "제목과 내용을 모두 입력해주세요."
        else:
            db = get_db()
            cursor = db.execute(
                "INSERT INTO post (title, content) VALUES (?, ?)",
                (title, content),
            )
            db.commit()
            return redirect(url_for("post_detail", post_id=cursor.lastrowid))

    return render_template("post_write.html", error_message=error_message)


init_db()


if __name__ == "__main__":
    app.run(debug=True)
