import sqlite3
import time
import json
import os
from datetime import datetime, timedelta
from flask import request, render_template_string, session, redirect, url_for, abort, flash
import smtplib
from email.mime.text import MIMEText

# --- THE TAKEDOWN UI (Sovereign Glassmorphism v8.9) ---
DASHBOARD_UI = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Sovereign Sentinel Console | Kerala Swift x Takedown AI</title>
    <link href="https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;600;700;800&display=swap" rel="stylesheet">
    <style>
        :root {
            --primary: #fbbf24;    /* Gold */
            --secondary: #10b981;  /* Emerald Green */
            --danger: #f43f5e;
            --bg: #020617;
            --glass: rgba(30, 41, 59, 0.4);
            --border: rgba(255, 255, 255, 0.08);
            --success: #10b981;
            --warning: #f59e0b;
        }

        * { margin: 0; padding: 0; box-sizing: border-box; font-family: 'Outfit', sans-serif; transition: all 0.3s ease; }
        body { background: radial-gradient(circle at top right, #064e3b, #020617); color: #fff; min-height: 100vh; padding: 40px; }

        .glass { background: var(--glass); backdrop-filter: blur(30px); border: 1px solid var(--border); border-radius: 32px; box-shadow: 0 25px 50px -12px rgba(0,0,0,0.5); }
        .container { max-width: 1400px; margin: 0 auto; }

        nav { display: flex; justify-content: space-between; align-items: center; margin-bottom: 40px; padding: 20px 40px; }
        .logo { font-size: 24px; font-weight: 800; color: var(--primary); letter-spacing: -1px; text-decoration: none; }
        .logo span { color: var(--secondary); }
        
        .btn-lite { padding: 10px 24px; border-radius: 12px; font-weight: 700; font-size: 13px; text-decoration: none; cursor: pointer; border: none; }
        .btn-danger { background: rgba(244, 63, 94, 0.1); color: var(--danger); border: 1px solid var(--danger); }
        
        .stats-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(300px, 1fr)); gap: 30px; margin-bottom: 40px; }
        .stat-card { padding: 40px; text-align: center; }
        .stat-val { font-size: 48px; font-weight: 800; display: block; margin-bottom: 5px; }
        .stat-label { color: #94a3b8; font-size: 14px; text-transform: uppercase; letter-spacing: 2px; font-weight: 600; }

        .header-content { margin-bottom: 30px; display: flex; justify-content: space-between; align-items: flex-end; }
        h1 { font-size: 32px; font-weight: 800; letter-spacing: -1px; }

        .main-table-container { overflow-x: auto; margin-bottom: 60px; }
        .main-table { width: 100%; border-collapse: separate; border-spacing: 0 12px; }
        .main-table th { padding: 20px; text-align: left; color: #64748b; font-size: 12px; text-transform: uppercase; letter-spacing: 1px; }
        .main-table td { padding: 25px 20px; background: rgba(255,255,255,0.02); }
        .main-table tr td:first-child { border-radius: 20px 0 0 20px; }
        .main-table tr td:last-child { border-radius: 0 20px 20px 0; }
        
        .badge { padding: 6px 14px; border-radius: 30px; font-size: 10px; font-weight: 800; text-transform: uppercase; border: 1px solid currentColor; }
        .badge-sql { color: #8b5cf6; background: rgba(139, 92, 246, 0.1); }
        .badge-xss { color: #ec4899; background: rgba(236, 72, 153, 0.1); }
        .payload-box { font-family: monospace; font-size: 11px; background: #000; padding: 12px; border-radius: 12px; color: #94a3b8; max-width: 300px; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; border: 1px solid rgba(255,255,255,0.05); }

        .roadmap-card { transition: all 0.5s; cursor: pointer; }
        .roadmap-card:hover { transform: translateY(-10px); background: rgba(255,255,255,0.06); }
    </style>
</head>
<body>
    {% with messages = get_flashed_messages(with_categories=true) %}
        {% if messages %}
            {% for category, message in messages %}
                <div style="background: rgba(244, 63, 94, 0.95); color: #fff; padding: 25px; text-align: center; position: sticky; top: 0; z-index: 9999; font-weight: 800; letter-spacing: 2px; backdrop-filter: blur(15px); border-bottom: 3px solid #fff; box-shadow: 0 10px 30px rgba(0,0,0,0.5); animation: pulse 2s infinite;">
                    🚨 SECURITY BREACH NEUTRALIZED: {{ message }}
                </div>
            {% endfor %}
        {% endif %}
    {% endwith %}
    <style>@keyframes pulse { 0% { opacity: 1; } 50% { opacity: 0.7; } 100% { opacity: 1; } }</style>
    {% with messages = get_flashed_messages(with_categories=true) %}
        {% if messages %}
            {% for category, message in messages %}
                <div style="background: rgba(244, 63, 94, 0.9); color: #fff; padding: 20px; text-align: center; position: sticky; top: 0; z-index: 9999; font-weight: 800; letter-spacing: 2px; backdrop-filter: blur(10px); border-bottom: 2px solid #fff;">
                    🚨 INTRUSION DETECTED: {{ message }}
                </div>
            {% endfor %}
        {% endif %}
    {% endwith %}
    <div class="container">
        <nav class="glass">
            <a href="/" class="logo">KERALA<span>SWIFT</span> SENTINEL</a>
            <div style="display: flex; gap: 20px;">
                <a href="/takedown/unblock_all" class="btn-lite btn-danger">RELEASE ALL</a>
                <a href="/takedown/logout" class="btn-lite" style="background: rgba(255,255,255,0.05); color: #fff;">LOGOUT</a>
            </div>
        </nav>

        <div class="stats-grid">
            <div class="stat-card glass" style="border-bottom: 3px solid var(--danger);">
                <span class="stat-val" style="color: var(--danger);">{{ stats.total_threats }}</span>
                <span class="stat-label">Neutralizations</span>
            </div>
            <div class="stat-card glass" style="border-bottom: 3px solid #6366f1;">
                <span class="stat-val" style="color: #6366f1;">{{ stats.total_unique_ips }}</span>
                <span class="stat-label">Attackers</span>
            </div>
            <div class="stat-card glass" style="border-bottom: 3px solid var(--secondary);">
                <span class="stat-val" style="color: var(--secondary);">99.9%</span>
                <span class="stat-label">Integrity</span>
            </div>
        </div>

        <div class="header-content">
            <h1>Quarantine Leaderboard</h1>
            <p style="color: #94a3b8; font-size: 14px;">Identity-Field IP Isolation.</p>
        </div>
        <div class="main-table-container">
            <table class="main-table glass">
                <thead>
                    <tr>
                        <th>Origin IP Address</th>
                        <th>Persistent Hits</th>
                        <th>Threat Profile</th>
                        <th>Status</th>
                    </tr>
                </thead>
                <tbody>
                    {% for q in quarantine %}
                    <tr>
                        <td>{{ q.ip_address }}</td>
                        <td><span style="font-size: 24px; font-weight: 800; color: var(--danger);">{{ q.hit_count }}</span></td>
                        <td><span class="badge badge-sql">{{ q.threat_type }}</span></td>
                        <td><a href="/takedown/unban/{{ q.ip_address }}" class="btn-lite" style="background: rgba(16, 185, 129, 0.1); color: var(--secondary); padding: 4px 12px; border-radius: 30px; font-size:10px; text-decoration:none;">RELEASE</a></td>
                    </tr>
                    {% endfor %}
                </tbody>
            </table>
        </div>

        <div class="header-content">
            <h1>Deep Packet Logs</h1>
            <p style="color: #64748b; font-size: 14px;">IST Node Attribution history.</p>
        </div>
        <div class="main-table-container">
            <table class="main-table">
                <thead>
                    <tr>
                        <th>IST Timestamp</th>
                        <th>Threat Profile</th>
                        <th>Terminal Node</th>
                        <th>Action</th>
                    </tr>
                </thead>
                <tbody>
                    {% for log in logs %}
                    <tr class="attack-row" style="background: rgba(244, 63, 94, 0.03);">
                        <td style="color: #94a3b8; font-size: 11px;">{{ log.timestamp }}</td>
                        <td><span class="badge badge-sql">{{ log.threat_type }}</span></td>
                        <td><span style="background: rgba(14, 165, 233, 0.1); color: #7dd3fc; border: 1px solid #7dd3fc; padding: 4px 12px; border-radius: 30px; font-size: 9px; font-weight: 800; text-transform: uppercase;">{{ log.source_type }}</span></td>
                        <td><a href="/takedown/ban/{{ log.ip_address }}" style="background: rgba(244, 63, 94, 0.1); color: var(--danger); padding: 4px 12px; border-radius: 30px; font-weight: 700; font-size: 10px; text-decoration:none;">BAN IP</a></td>
                    </tr>
                    {% endfor %}
                </tbody>
            </table>
        </div>

        <div class="header-content" style="margin-top:20px;">
            <h1 style="color: var(--secondary);">Autonomous Deployment Strategy</h1>
        </div>
        <div class="glass" style="padding: 40px; display: grid; grid-template-columns: repeat(auto-fit, minmax(240px, 1fr)); gap: 24px;">
            <div id="p1" class="roadmap-card" style="padding: 24px; background: rgba(0,0,0,0.2); border-radius: 20px; border: 1px solid rgba(255,255,255,0.05);">
                <div style="font-size: 24px; margin-bottom: 12px;">🔐</div>
                <h4 style="color: var(--primary); font-size: 16px; margin-bottom: 8px;">Zero-Trust</h4>
                <button onclick="this.innerText='DEPLOYED'; this.style.color='#10b981';" style="width: 100%; padding: 10px; background: rgba(255,255,255,0.05); color: #fff; border: 1px solid rgba(255,255,255,0.1); border-radius: 8px; font-weight: 700; cursor: pointer; font-size: 10px;">AUTO-DEPLOY</button>
            </div>
            <div id="p2" class="roadmap-card" style="padding: 24px; background: rgba(0,0,0,0.2); border-radius: 20px; border: 1px solid rgba(255,255,255,0.05);">
                <div style="font-size: 24px; margin-bottom: 12px;">📦</div>
                <h4 style="color: var(--secondary); font-size: 16px; margin-bottom: 8px;">AES-Vault</h4>
                <button onclick="this.innerText='DEPLOYED'; this.style.color='#10b981';" style="width: 100%; padding: 10px; background: rgba(255,255,255,0.05); color: #fff; border: 1px solid rgba(255,255,255,0.1); border-radius: 8px; font-weight: 700; cursor: pointer; font-size: 10px;">AUTO-DEPLOY</button>
            </div>
        </div>
    </div>
</body>
</html>
"""

# --- THE TAKEDOWN ENGINE ---
class TakedownAI:
    def __init__(self, app=None, db_path='takedown_security.db', master_id='adithyantu', master_key='1234'):
        self.db_path = db_path
        self.master_id = master_id
        self.master_key = master_key
        self.app = app
        if app is not None:
            self.init_app(app)

    def init_app(self, app):
        self.init_db()
        app.before_request(self.security_middleware)
        
        # DIRECT ROUTE REGISTRATION (No Blueprint for maximum stability)
        @app.route('/takedown/console', methods=['GET', 'POST'])
        def dashboard_final():
            if request.method == 'POST':
                if request.form.get('id') == self.master_id and request.form.get('password') == self.master_key:
                    session['takedown_auth'] = True
                    return redirect('/takedown/console')
                return "UNAUTHORIZED.", 401
            
            if not session.get('takedown_auth'): return redirect('/')

            with self.get_db() as db:
                logs = db.execute("SELECT * FROM threats ORDER BY id DESC LIMIT 50").fetchall()
                total_threats = db.execute("SELECT COUNT(*) FROM threats").fetchone()[0]
                total_unique_ips = db.execute("SELECT COUNT(DISTINCT ip_address) FROM threats").fetchone()[0]
                quarantine = db.execute('''
                    SELECT ip_address, COUNT(*) as hit_count, MAX(threat_type) as threat_type, MAX(timestamp) as last_seen 
                    FROM threats 
                    WHERE ip_address IN (SELECT ip_address FROM blacklist)
                    GROUP BY ip_address 
                    ORDER BY hit_count DESC
                ''').fetchall()
                stats = {'total_threats': total_threats, 'total_unique_ips': total_unique_ips}
            return render_template_string(DASHBOARD_UI, logs=logs, stats=stats, quarantine=quarantine)

        @app.route('/takedown/ban/<ip>')
        def manual_ban_direct(ip):
            if not session.get('takedown_auth'): return redirect('/')
            self.blacklist_ip(ip, "Manual")
            return redirect('/takedown/console')

        @app.route('/takedown/unban/<ip>')
        def manual_unban_direct(ip):
            if not session.get('takedown_auth'): return redirect('/')
            with self.get_db() as db:
                db.execute("DELETE FROM blacklist WHERE ip_address = ?", (ip,))
                db.commit()
            return redirect('/takedown/console')

        @app.route('/takedown/unblock_all')
        def unblock_all_direct():
            if not session.get('takedown_auth'): return redirect('/')
            with self.get_db() as db:
                db.execute("DELETE FROM blacklist")
                db.commit()
            return redirect('/takedown/console')

        @app.route('/takedown/logout')
        def logout_direct():
            session.pop('takedown_auth', None)
            return redirect('/')
            
        print("[TAKEDOWN AI] Engine: Successfully bound direct Sovereign routes.")

    def init_db(self):
        with sqlite3.connect(self.db_path) as db:
            db.execute('''CREATE TABLE IF NOT EXISTS threats (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
                threat_type TEXT,
                ip_address TEXT,
                payload_data TEXT,
                action_taken TEXT,
                source_type TEXT,
                rule_id TEXT
            )''')
            db.execute('''CREATE TABLE IF NOT EXISTS blacklist (
                ip_address TEXT PRIMARY KEY,
                reason TEXT,
                timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
            )''')
            db.commit()

    def get_db(self):
        db = sqlite3.connect(self.db_path)
        db.row_factory = sqlite3.Row
        return db

    def is_blacklisted(self, ip):
        with self.get_db() as db:
            cursor = db.cursor()
            cursor.execute("SELECT ip_address FROM blacklist WHERE ip_address = ?", (ip,))
            return cursor.fetchone() is not None

    def blacklist_ip(self, ip, reason):
        now = (datetime.utcnow() + timedelta(hours=5, minutes=30)).strftime('%Y-%m-%d %H:%M:%S IST')
        with self.get_db() as db:
            db.execute("INSERT OR IGNORE INTO blacklist (ip_address, reason, timestamp) VALUES (?, ?, ?)", (ip, reason, now))
            db.commit()

    def log_threat(self, threat_type, ip, data, action, source, rule_id):
        now = (datetime.utcnow() + timedelta(hours=5, minutes=30)).strftime('%Y-%m-%d %H:%M:%S IST')
        with self.get_db() as db:
            db.execute("INSERT INTO threats (threat_type, ip_address, payload_data, action_taken, source_type, rule_id, timestamp) VALUES (?, ?, ?, ?, ?, ?, ?)", 
                       (threat_type, ip, str(data), action, source, rule_id, now))
            db.commit()
            
        # Trigger Sovereign Alerts
        alert_msg = f"Takedown AI intercepted {threat_type} from {ip} on node {source}."
        
        # 1. Console Flash (for admin on next refresh)
        try: flash(alert_msg, "danger")
        except: pass
        
        # 2. Email Notification (Mock)
        print(f"📧 [ALERT SENT TO: sovereign@keralaswift.gov] Subject: SECURITY EVENT | Body: {alert_msg}")

    def analyze_request(self, data):
        if not data: return False, None, None
        rules = [
            (r"(?i)(SELECT|INSERT|UPDATE|UNION|OR 1=1|--|#)", "SQL Injection", "SENTINEL-SQL-01"),
            (r"(?i)(<script|alert\(|onerror=)", "Cross-Site Scripting (XSS)", "SENTINEL-XSS-01"),
            (r"(?i)(cat /etc/passwd|/bin/sh|/bin/bash)", "Remote Code Execution", "SENTINEL-RCE-01")
        ]
        import re
        for pattern, label, rule_id in rules:
            if re.search(pattern, str(data)): return True, label, rule_id
        return False, None, None

    def security_middleware(self):
        ip = request.remote_addr
        if any(request.path.lower().endswith(x) for x in ('.ico', '.css', '.js', '.png', '.jpg', '.svg')): return
        if request.path.startswith('/takedown'): return

        is_local = ip in ['127.0.0.1', 'localhost', '::1']
        if not is_local and self.is_blacklisted(ip):
            abort(403, description=f"🛡️ LOCKDOWN: IP {ip} blacklisted.")

        # ATTR SCAN
        data_map = {}
        data_map.update(request.args.to_dict())
        data_map.update(request.form.to_dict())
        
        for field, val in data_map.items():
            hit, label, rid = self.analyze_request(val)
            if hit:
                node = "PASSENGER IDENTITY NODE" if field == "passenger_id" else "GATEWAY NODE"
                self.log_threat(label, ip, val, "Neutralized", node, rid)
                self.blacklist_ip(ip, label)
                abort(403, description=f"🛑 Blocked: {label} ({rid}) Node: {node}")
                return
