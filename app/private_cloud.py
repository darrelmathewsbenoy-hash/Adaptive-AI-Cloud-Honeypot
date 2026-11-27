from pathlib import Path
import re
from flask import Blueprint, session, redirect, url_for, request, render_template, abort, send_from_directory
from werkzeug.utils import secure_filename

cloud = Blueprint("cloud", __name__)
ROOT = Path(__file__).resolve().parent.parent / "private_user_storage"
LIMIT = 10 * 1024 * 1024
QUOTA = 50 * 1024 * 1024

def storage():
    uid = str(session.get("user_id", ""))
    if not re.fullmatch(r"[0-9]+", uid):
        abort(403)
    folder = ROOT / uid
    folder.mkdir(parents=True, exist_ok=True)
    return folder

@cloud.before_request
def require_user():
    if "user_id" not in session:
        return redirect(url_for("login"))
    if session.get("role") != "user":
        abort(403)

@cloud.get("/cloud")
def index():
    files = [{"name": p.name, "size": p.stat().st_size} for p in sorted(storage().iterdir()) if p.is_file() and not p.is_symlink()]
    return render_template("cloud.html", files=files, used=sum(f["size"] for f in files), quota=QUOTA)

@cloud.post("/cloud/upload")
def upload():
    if request.content_length is None or request.content_length > LIMIT + 65536:
        abort(413)
    item = request.files.get("file")
    name = secure_filename(item.filename or "") if item else ""
    if not name or len(name) > 180:
        abort(400)
    data = item.stream.read(LIMIT + 1)
    if len(data) > LIMIT:
        abort(413)
    folder = storage()
    if sum(p.stat().st_size for p in folder.iterdir() if p.is_file()) + len(data) > QUOTA:
        abort(413)
    try:
        with (folder / name).open("xb") as out:
            out.write(data)
    except FileExistsError:
        abort(409, "A file with this name already exists.")
    return redirect(url_for("cloud.index"))

@cloud.get("/cloud/download/<name>")
def download(name):
    if not name or secure_filename(name) != name or (storage() / name).is_symlink():
        abort(404)
    response = send_from_directory(storage(), name, as_attachment=True, mimetype="application/octet-stream")
    response.headers["X-Content-Type-Options"] = "nosniff"
    response.headers["Cache-Control"] = "no-store"
    return response

@cloud.post("/cloud/delete/<name>")
def delete(name):
    if not name or secure_filename(name) != name:
        abort(404)
    path = storage() / name
    if not path.is_file() or path.is_symlink():
        abort(404)
    path.unlink()
    return redirect(url_for("cloud.index"))
