import sqlite3
import re
import uuid
import io
from pathlib import Path

from flask import Flask, abort, g, redirect, render_template, request, url_for
from markupsafe import Markup, escape
from PIL import Image, UnidentifiedImageError
from werkzeug.utils import secure_filename


BASE_DIR = Path(__file__).resolve().parent
DATABASE_PATH = BASE_DIR / "board.db"
UPLOAD_DIR = BASE_DIR / "static" / "uploads"
ALLOWED_IMAGE_EXTENSIONS = {"png", "jpg", "jpeg", "gif", "webp"}
MAX_UPLOAD_IMAGE_BYTES = 5 * 1024 * 1024
MAX_IMAGE_WIDTH = 4000
MAX_IMAGE_HEIGHT = 4000

app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 10 * 1024 * 1024


@app.template_filter("highlight")
def highlight_text(text: str, query: str) -> Markup:
    if not text:
        return Markup("")
    escaped_text = str(escape(text))
    if not query:
        return Markup(escaped_text)

    pattern = re.compile(re.escape(query), re.IGNORECASE)

    def replacer(match: re.Match[str]) -> str:
        return (
            '<mark class="bg-red-100 text-red-900 border border-red-300 px-1">'
            f"{match.group(0)}"
            "</mark>"
        )

    return Markup(pattern.sub(replacer, escaped_text))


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
            image_path TEXT,
            created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
        )
        """
    )

    # Lightweight migration for existing databases created before image support.
    columns = db.execute("PRAGMA table_info(post)").fetchall()
    column_names = {column[1] for column in columns}
    if "image_path" not in column_names:
        db.execute("ALTER TABLE post ADD COLUMN image_path TEXT")

    db.commit()
    db.close()


def allowed_image_file(filename: str) -> bool:
    if "." not in filename:
        return False
    ext = filename.rsplit(".", 1)[1].lower()
    return ext in ALLOWED_IMAGE_EXTENSIONS


def save_uploaded_image(file_storage) -> tuple[str | None, str | None]:
    filename = file_storage.filename or ""
    if not filename:
        return None, None
    if not allowed_image_file(filename):
        return None, "이미지는 png, jpg, jpeg, gif, webp 형식만 업로드할 수 있습니다."

    file_bytes = file_storage.read()
    if not file_bytes:
        return None, "비어있는 이미지 파일은 업로드할 수 없습니다."
    if len(file_bytes) > MAX_UPLOAD_IMAGE_BYTES:
        return None, "이미지 용량은 5MB 이하만 업로드할 수 있습니다."

    try:
        with Image.open(io.BytesIO(file_bytes)) as image:
            image.verify()
        with Image.open(io.BytesIO(file_bytes)) as image:
            width, height = image.size
    except (UnidentifiedImageError, OSError):
        return None, "유효한 이미지 파일이 아닙니다."

    if width > MAX_IMAGE_WIDTH or height > MAX_IMAGE_HEIGHT:
        return None, "이미지 해상도는 4000x4000 이하만 업로드할 수 있습니다."

    safe_name = secure_filename(filename)
    ext = safe_name.rsplit(".", 1)[1].lower()
    generated_name = f"{uuid.uuid4().hex}.{ext}"
    destination = UPLOAD_DIR / generated_name
    destination.write_bytes(file_bytes)
    return f"uploads/{generated_name}", None


def delete_uploaded_image(image_path: str | None) -> None:
    if not image_path:
        return

    static_root = (BASE_DIR / "static").resolve()
    candidate = (static_root / image_path).resolve()
    if static_root not in candidate.parents:
        return
    if candidate.exists() and candidate.is_file():
        candidate.unlink()


@app.route("/")
def home():
    return redirect(url_for("post_list"))


@app.route("/posts")
def post_list():
    per_page = 10
    q = request.args.get("q", default="", type=str).strip()
    page = request.args.get("page", default=1, type=int) or 1
    if page < 1:
        page = 1

    db = get_db()
    if q:
        like_q = f"%{q}%"
        total_count = db.execute(
            "SELECT COUNT(*) FROM post WHERE title LIKE ? OR content LIKE ?",
            (like_q, like_q),
        ).fetchone()[0]
    else:
        total_count = db.execute("SELECT COUNT(*) FROM post").fetchone()[0]

    total_pages = max(1, (total_count + per_page - 1) // per_page)

    if page > total_pages:
        page = total_pages

    offset = (page - 1) * per_page
    if q:
        like_q = f"%{q}%"
        posts = db.execute(
            """
            SELECT id, title, content, image_path, created_at
            FROM post
            WHERE title LIKE ? OR content LIKE ?
            ORDER BY id DESC
            LIMIT ? OFFSET ?
            """,
            (like_q, like_q, per_page, offset),
        ).fetchall()
    else:
        posts = db.execute(
            "SELECT id, title, content, image_path, created_at FROM post ORDER BY id DESC LIMIT ? OFFSET ?",
            (per_page, offset),
        ).fetchall()

    return render_template(
        "post_list.html",
        posts=posts,
        q=q,
        page=page,
        total_pages=total_pages,
        has_prev=(page > 1),
        has_next=(page < total_pages),
    )


@app.route("/posts/<int:post_id>")
def post_detail(post_id: int):
    post = get_post_or_404(post_id)
    return render_template("post_detail.html", post=post)


def get_post_or_404(post_id: int) -> sqlite3.Row:
    post = get_db().execute(
        "SELECT id, title, content, image_path, created_at FROM post WHERE id = ?",
        (post_id,),
    ).fetchone()
    if post is None:
        abort(404)
    return post


@app.route("/posts/new", methods=["GET", "POST"])
def post_create():
    error_message = ""

    if request.method == "POST":
        title = request.form.get("title", "").strip()
        content = request.form.get("content", "").strip()
        image_file = request.files.get("image")
        image_path = None

        if not title or not content:
            error_message = "제목과 내용을 모두 입력해주세요."
        else:
            if image_file and image_file.filename:
                image_path, image_error = save_uploaded_image(image_file)
                if image_error:
                    error_message = image_error

            if error_message:
                return render_template(
                    "post_write.html",
                    error_message=error_message,
                    form_title="Create Post",
                    form_description="제목과 내용을 입력해 새 게시글을 발행하세요.",
                    submit_label="Publish",
                    cancel_url=url_for("post_list"),
                    post=None,
                )

            db = get_db()
            cursor = db.execute(
                "INSERT INTO post (title, content, image_path) VALUES (?, ?, ?)",
                (title, content, image_path),
            )
            db.commit()
            return redirect(url_for("post_detail", post_id=cursor.lastrowid))

    return render_template(
        "post_write.html",
        error_message=error_message,
        form_title="Create Post",
        form_description="제목과 내용을 입력해 새 게시글을 발행하세요.",
        submit_label="Publish",
        cancel_url=url_for("post_list"),
        post=None,
    )


@app.route("/posts/<int:post_id>/edit", methods=["GET", "POST"])
def post_edit(post_id: int):
    post = get_post_or_404(post_id)
    error_message = ""

    if request.method == "POST":
        title = request.form.get("title", "").strip()
        content = request.form.get("content", "").strip()
        remove_image = request.form.get("remove_image") == "on"
        image_file = request.files.get("image")
        current_image_path = post["image_path"]
        image_path = current_image_path
        old_image_to_delete = None

        if not title or not content:
            error_message = "제목과 내용을 모두 입력해주세요."
        else:
            if image_file and image_file.filename:
                saved, image_error = save_uploaded_image(image_file)
                if image_error:
                    error_message = image_error
                elif saved is not None:
                    if current_image_path and current_image_path != saved:
                        old_image_to_delete = current_image_path
                    image_path = saved
            elif remove_image and current_image_path:
                image_path = None
                old_image_to_delete = current_image_path

            if error_message:
                return render_template(
                    "post_write.html",
                    error_message=error_message,
                    form_title="Edit Post",
                    form_description="기존 내용을 수정하고 다시 저장하세요.",
                    submit_label="Update",
                    cancel_url=url_for("post_detail", post_id=post_id),
                    post=post,
                )

            db = get_db()
            db.execute(
                "UPDATE post SET title = ?, content = ?, image_path = ? WHERE id = ?",
                (title, content, image_path, post_id),
            )
            db.commit()
            if old_image_to_delete:
                delete_uploaded_image(old_image_to_delete)
            return redirect(url_for("post_detail", post_id=post_id))

    return render_template(
        "post_write.html",
        error_message=error_message,
        form_title="Edit Post",
        form_description="기존 내용을 수정하고 다시 저장하세요.",
        submit_label="Update",
        cancel_url=url_for("post_detail", post_id=post_id),
        post=post,
    )


@app.route("/posts/<int:post_id>/delete", methods=["POST"])
def post_delete(post_id: int):
    post = get_post_or_404(post_id)
    db = get_db()
    db.execute("DELETE FROM post WHERE id = ?", (post_id,))
    db.commit()
    delete_uploaded_image(post["image_path"])
    return redirect(url_for("post_list"))


UPLOAD_DIR.mkdir(parents=True, exist_ok=True)
init_db()


if __name__ == "__main__":
    app.run(debug=True)
