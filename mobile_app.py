from flask import Flask, render_template_string, request, session, redirect, jsonify
import sqlite3
import os
import random
from datetime import datetime, timedelta

app = Flask(__name__)
app.config['SECRET_KEY'] = 'mobile-sovereign-2026'

DB_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'takedown_security.db')

# ─────────────────────────────────────────────────────────────────────────────
# JSON API  (used by the native desktop app)
# ─────────────────────────────────────────────────────────────────────────────

def get_db():
    db = sqlite3.connect(DB_PATH)
    db.row_factory = sqlite3.Row
    return db

@app.route('/')
def status():
    return jsonify({'status': 'Kerala Swift Mobile API Online', 'port': 5002, 'endpoints': ['/api/login', '/api/stats', '/api/simulate', '/api/ban/<ip>', '/api/unban/<ip>', '/api/unblock_all']})

def now_ist():
    return (datetime.utcnow() + timedelta(hours=5, minutes=30)).strftime('%d %b %H:%M IST')

@app.route('/api/login', methods=['POST'])
def api_login():
    data = request.get_json()
    if data and data.get('id') == 'adithyantu' and data.get('password') == '1234':
        return jsonify({'status': 'ok'})
    return jsonify({'status': 'fail'}), 401

@app.route('/api/stats')
def api_stats():
    with get_db() as db:
        total  = db.execute("SELECT COUNT(*) FROM threats").fetchone()[0]
        unique = db.execute("SELECT COUNT(DISTINCT ip_address) FROM threats").fetchone()[0]
        logs   = [dict(r) for r in db.execute(
            "SELECT timestamp,threat_type,ip_address,source_type FROM threats ORDER BY id DESC LIMIT 30"
        ).fetchall()]
        quarantine = [dict(r) for r in db.execute("""
            SELECT ip_address, COUNT(*) as hit_count,
                   MAX(threat_type) as threat_type, MAX(timestamp) as last_seen
            FROM threats WHERE ip_address IN (SELECT ip_address FROM blacklist)
            GROUP BY ip_address ORDER BY hit_count DESC""").fetchall()]
        latest = db.execute("SELECT threat_type, ip_address, timestamp FROM threats ORDER BY id DESC LIMIT 1").fetchone()
    
    return jsonify({
        'total': total, 
        'unique': unique, 
        'logs': logs, 
        'quarantine': quarantine,
        'latest_attack': dict(latest) if latest else None
    })

@app.route('/api/simulate', methods=['POST'])
def api_simulate():
    data = request.get_json()
    payload = data.get('payload', "' OR 1=1")
    dummy_ip = f"{random.randint(1,254)}.{random.randint(1,254)}.{random.randint(1,254)}.{random.randint(1,254)}"
    with get_db() as db:
        db.execute(
            "INSERT INTO threats (timestamp,threat_type,ip_address,payload_data,source_type) VALUES(?,?,?,?,?)",
            (now_ist(), "Simulation Probe", dummy_ip, payload, "NATIVE_APP_SIM"))
        db.commit()
    return jsonify({'status': 'logged'})

@app.route('/api/ban/<ip>', methods=['POST'])
def api_ban(ip):
    with get_db() as db:
        db.execute("INSERT OR IGNORE INTO blacklist VALUES(?,?)", (ip, now_ist()))
        db.commit()
    return jsonify({'status': 'banned'})

@app.route('/api/unban/<ip>', methods=['POST'])
def api_unban(ip):
    with get_db() as db:
        db.execute("DELETE FROM blacklist WHERE ip_address=?", (ip,))
        db.commit()
    return jsonify({'status': 'released'})

@app.route('/api/unblock_all', methods=['POST'])
def api_unblock_all():
    with get_db() as db:
        db.execute("DELETE FROM blacklist")
        db.commit()
    return jsonify({'status': 'cleared'})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5002, debug=True)
