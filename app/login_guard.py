"""Local demonstration of login throttling and synthetic workspace."""
import sqlite3
import time
import sys
from pathlib import Path
from flask import Blueprint, session, redirect, url_for, render_template, request

guard = Blueprint("login_guard", __name__)
DB = Path(__file__).resolve().parent.parent / "login_security.sqlite3"
sys.path.insert(0, str(DB.parent / "ai_engine"))
from desktop_alerts import notify_security

WINDOW = 60
LIMIT = 5

def connect():
    db = sqlite3.connect(DB)
    db.execute("CREATE TABLE IF NOT EXISTS failures (ip TEXT, ts REAL)")
    db.execute("CREATE INDEX IF NOT EXISTS failures_ip ON failures(ip, ts)")
    db.execute("CREATE TABLE IF NOT EXISTS alerts (ip TEXT, ts REAL, attempts INTEGER)")
    return db

def count_failures(ip):
    with connect() as db:
        return db.execute("SELECT count(*) FROM failures WHERE ip=? AND ts>?", (ip, time.time()-WINDOW)).fetchone()[0]

def record_failure(ip):
    now = time.time()
    with connect() as db:
        db.execute("DELETE FROM failures WHERE ts<=?", (now-WINDOW,))
        db.execute("INSERT INTO failures VALUES (?,?)", (ip, now))
        count = db.execute("SELECT count(*) FROM failures WHERE ip=?", (ip,)).fetchone()[0]
        if count == LIMIT:
            db.execute("INSERT INTO alerts VALUES (?,?,?)", (ip, now, count))
    if count == LIMIT:
        notify_security("Repeated failed web logins detected. Check the security dashboard.")
    return count

def recent_alerts():
    with connect() as db:
        return db.execute("SELECT ip, datetime(ts,'unixepoch'), attempts FROM alerts ORDER BY ts DESC LIMIT 20").fetchall()

def activate():
    session.clear()
    session["simulation_until"] = time.time() + WINDOW
    return redirect(url_for("login_guard.workspace"))

@guard.get("/simulation")
def workspace():
    if session.get("simulation_until", 0) <= time.time():
        session.pop("simulation_until", None)
        return redirect(url_for("login"))
    return render_template("simulation.html")
