from flask import Flask, render_template_string, request, session, redirect, url_for, abort
import sqlite3
import os
import random
from datetime import datetime, timedelta

app = Flask(__name__)
app.config['SECRET_KEY'] = 'sovereign-unified-pro-2026'

# Absolute DB path — works regardless of where script is launched from
DB_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'takedown_security.db')

# --- THE UNIFIED SOVEREIGN UI v9.4 ---
DASHBOARD_UI = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Sentinel Sovereign Pro | Kerala Swift x Takedown AI</title>
    <meta http-equiv="refresh" content="10">
    <link href="https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;600;700;800&display=swap" rel="stylesheet">
    <style>
        :root { --p: #fbbf24; --s: #10b981; --d: #f43f5e; --bg: #020617; --g: rgba(30, 32, 44, 0.6); --b: rgba(255, 255, 255, 0.08); --chart: #6366f1; }
        * { margin:0; padding:0; box-sizing:border-box; font-family:'Outfit'; transition:0.3s ease; }
        body { background: radial-gradient(circle at top right, #064e3b, #020617); color: #fff; min-height: 100vh; padding: 40px; }
        .glass { background: var(--g); backdrop-filter: blur(40px); border: 1px solid var(--b); border-radius: 40px; padding: 40px; margin-bottom: 30px; }
        nav { display: flex; justify-content: space-between; align-items: center; margin-bottom: 40px; }
        .logo { font-size: 28px; font-weight: 800; }
        .logo span { color: var(--s); }
        .btn-lite { padding: 8px 20px; border-radius: 12px; font-weight: 800; font-size: 11px; cursor: pointer; border: none; text-decoration:none; display:inline-block; }
        .btn-danger { background: rgba(244, 63, 94, 0.1); color: var(--d); border: 1px solid var(--d); }
        
        .stats { display: grid; grid-template-columns: repeat(auto-fit, minmax(280px, 1fr)); gap: 30px; margin: 40px 0; }
        .stat-card { text-align: center; border-bottom: 4px solid var(--p); transform-style: preserve-3d; }
        .stat-val { font-size: 50px; font-weight: 800; margin: 10px 0; }

        .section-header { display: flex; justify-content: space-between; align-items: flex-end; margin-bottom: 20px; margin-top: 50px; }
        h2 { font-size: 24px; font-weight: 800; letter-spacing: -1px; }

        table { width: 100%; border-collapse: separate; border-spacing: 0 10px; }
        td { padding: 25px 20px; background: rgba(255,255,255,0.02); border-radius: 20px; }
        th { text-align: left; padding: 10px 20px; color: #64748b; font-size: 11px; text-transform: uppercase; letter-spacing: 2px; }

        .badge { padding: 6px 14px; border-radius: 30px; font-size: 10px; font-weight: 800; text-transform: uppercase; background: rgba(139, 92, 246, 0.1); color: #8b5cf6; border: 1px solid #8b5cf6; }
        .ip-link { font-family: monospace; color: #fff; font-weight: 800; text-decoration:none; }

        /* Roadmap Hub */
        .roadmap-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(240px, 1fr)); gap: 24px; margin-top: 40px; }
        .roadmap-card { padding: 30px; background: rgba(0,0,0,0.3); border-radius: 32px; border: 1px solid var(--b); }
        #integrity-val { transition: 1s; }
    </style>
</head>
<body>
    <div style="max-width: 1400px; margin: 0 auto;">
        <nav class="glass">
            <div class="logo">SENTINEL<span>SOVEREIGN</span> UNIFIED</div>
            <div style="display: flex; gap: 15px; align-items:center;">
                <a href="/unblock_all" class="btn-lite btn-danger">RELEASE ALL QUARANTINES</a>
                <a href="/logout" class="btn-lite" style="background: rgba(255,255,255,0.05); color: #fff;">LOGOUT</a>
            </div>
        </nav>

        <div class="stats">
            <div class="glass stat-card">
                <div style="font-size: 11px; color:#64748b; letter-spacing:2px;">TOTAL NEUTRALIZATIONS</div>
                <div class="stat-val" style="color: var(--d);">{{ stats.total_threats }}</div>
            </div>
            <div class="glass stat-card" style="border-bottom-color: var(--chart);">
                <div style="font-size: 11px; color:#64748b; letter-spacing:2px;">UNIQUE ATTACKERS</div>
                <div class="stat-val" style="color: var(--chart);">{{ stats.total_unique_ips }}</div>
            </div>
            <div class="glass stat-card" style="border-bottom-color: var(--s);">
                <div style="font-size: 11px; color:#64748b; letter-spacing:2px;">PERIMETER INTEGRITY</div>
                <div id="integrity-val" class="stat-val" style="color: var(--s);">98.4%</div>
            </div>
        </div>

        <div class="glass" style="margin-bottom: 50px;">
            <h2 style="color: var(--p); margin-bottom: 20px;">Tactical Simulation Node</h2>
            <form action="/simulate_attack" method="POST">
                <input type="text" name="payload" value="Munnar' OR '1'='1" style="width:100%; padding:20px; border-radius:20px; border:none; background:#000; color:var(--p); font-family:monospace; font-size:18px; margin-bottom:20px;">
                <button type="submit" class="btn-lite" style="background:var(--p); color:#000; width:100%; padding:20px; font-size:14px;">NEUTRALIZE SIMULATED PROBE</button>
            </form>
        </div>

        <div class="section-header">
            <h2>Quarantine Intelligence Hub</h2>
            <p style="color: #64748b; font-size: 13px;">Persistent IP Isolation leaderboard.</p>
        </div>
        <div class="glass" style="padding: 0;">
            <table>
                <thead><tr><th>Origin IP Address</th><th>Persistent Hits</th><th>Threat Profile</th><th>Action</th></tr></thead>
                <tbody>
                    {% for q in quarantine %}
                    <tr>
                        <td><a href="#" class="ip-link">{{ q.ip_address }}</a></td>
                        <td><h2 style="color: var(--d);">{{ q.hit_count }}</h2></td>
                        <td><span class="badge">{{ q.threat_type }}</span></td>
                        <td><a href="/unban/{{ q.ip_address }}" class="btn-lite" style="background: rgba(16, 185, 129, 0.1); color: var(--s);">RELEASE</a></td>
                    </tr>
                    {% endfor %}
                </tbody>
            </table>
        </div>

        <div class="section-header">
            <h2>Deep Packet Terminal Logs</h2>
            <p style="color: #64748b; font-size: 13px;">IST Synchronized node attribution.</p>
        </div>
        <div class="glass" style="padding: 0;">
            <table>
                <thead><tr><th>IST Window</th><th>Profile</th><th>IP Origin</th><th>Target Node</th><th>Action</th></tr></thead>
                <tbody>
                    {% for l in logs %}
                    <tr>
                        <td style="color: #94a3b8; font-size: 11px;">{{ l.timestamp }}</td>
                        <td><span class="badge" style="background: rgba(244, 63, 94, 0.1); color: var(--d); border-color: var(--d);">{{ l.threat_type }}</span></td>
                        <td style="font-weight: 800;">{{ l.ip_address }}</td>
                        <td><span style="font-size: 10px; font-weight: 800; color:var(--p); text-transform:uppercase;">{{ l.source_type }}</span></td>
                        <td><a href="/ban/{{ l.ip_address }}" class="btn-lite" style="background: rgba(244, 63, 94, 0.1); color: var(--d);">BAN IP</a></td>
                    </tr>
                    {% endfor %}
                </tbody>
            </table>
        </div>

        <div class="section-header">
            <h2 style="color: var(--chart);">Perimeter Hardening Roadmap</h2>
        </div>
        <div class="roadmap-grid">
            <div class="roadmap-card" id="r1">
                <h4 style="color: var(--p);">Phase 1: Zero-Trust</h4>
                <p style="font-size: 10px; color: #64748b; margin-top: 5px;">Self-rotating JWT clusters.</p>
                <button onclick="deploy(1)" id="b1" style="width:100%; margin-top:20px; padding:10px; border-radius:10px; border:1px solid var(--p); background:transparent; color:var(--p); cursor:pointer; font-weight:800; font-size:10px;">AUTO-DEPLOY</button>
            </div>
            <div class="roadmap-card" id="r2">
                <h4 style="color: var(--s);">Phase 2: AES-Vault</h4>
                <p style="font-size: 10px; color: #64748b; margin-top: 5px;">AES-256 logistics encryption.</p>
                <button onclick="deploy(2)" id="b2" style="width:100%; margin-top:20px; padding:10px; border-radius:10px; border:1px solid var(--s); background:transparent; color:var(--s); cursor:pointer; font-weight:800; font-size:10px;">AUTO-DEPLOY</button>
            </div>
            <div class="roadmap-card" id="r3">
                <h4 style="color: #ec4899;">Phase 3: Edge-WASM</h4>
                <p style="font-size: 10px; color: #64748b; margin-top: 5px;">Latency-free neutralization.</p>
                <button onclick="deploy(3)" id="b3" style="width:100%; margin-top:20px; padding:10px; border-radius:10px; border:1px solid #ec4899; background:transparent; color:#ec4899; cursor:pointer; font-weight:800; font-size:10px;">AUTO-DEPLOY</button>
            </div>
        </div>
    </div>

    <script>
        let p = 0;
        function deploy(n) {
            const b = document.getElementById('b' + n);
            const r = document.getElementById('r' + n);
            b.innerText = 'DEPLOYING...';
            setTimeout(() => {
                b.innerText = 'OPERATIONAL';
                b.style.background = 'rgba(16, 185, 129, 0.2)';
                b.style.color = '#10b981';
                b.style.borderColor = '#10b981';
                r.style.borderColor = '#10b981';
                p++;
                document.getElementById('integrity-val').innerText = (98.4 + (p * 0.5)).toFixed(1) + '%';
            }, 2000);
        }
    </script>
</body>
</html>
"""

UNLOCK_UI = """
<!DOCTYPE html>
<html lang="en">
<head>
    <title>Sovereign Auth | Unified Pro</title>
    <link href="https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;600;700;800&display=swap" rel="stylesheet">
    <style>
        body { background: #020617; color: #fff; font-family: 'Outfit'; height: 100vh; display: flex; flex-direction: column; align-items: center; justify-content: center; overflow: hidden; }
        .fingerprint { width: 140px; height: 140px; cursor: pointer; position: relative; border: 1px solid rgba(255,255,255,0.05); border-radius: 40px; padding: 30px; }
        .fingerprint svg { fill: #10b981; filter: drop-shadow(0 0 10px #10b981); }
        .scan-line { position: absolute; top:0; left:0; width:100%; height:3px; background: #10b981; box-shadow: 0 0 15px #10b981; animation: scan 2s infinite linear; }
        @keyframes scan { 0% { top: 0%; } 100% { top: 100%; } }
        #bio-bg { position:fixed; top:0; left:0; width:100%; height:100%; background: radial-gradient(circle, #064e3b, #000); opacity:1; transition:0.8s; z-index:-1; }
    </style>
</head>
<body>
    <div id="bio-bg"></div>
    <div class="fingerprint" onclick="window.location.href='/biometric_unlock'">
        <svg viewBox="0 0 24 24"><path d="M17.81 4.47c-.08 0-.16-.02-.23-.06C15.66 3.42 14 3 12.01 3c-1.98 0-3.66.42-4.77 1.41-.5.45-1.12.61-1.78.43-.66-.18-1.17-.63-1.42-1.25-.25-.62-.19-1.29.17-1.87C5.58.42 8.54 0 12.01 0c2.61 0 4.88.58 6.51 1.54 1.13.68 1.5 2.13.82 3.26-.27.46-.75.72-1.26.72zM1.31 9.58c-.14 0-.28-.02-.43-.07C.22 9.28-.21 8.52.05 7.85l1.63-4.14C2.08 2.65 3.32 1.8 4.67 1.8c1.17 0 2.24.6 2.87 1.62.36.57.19 1.33-.38 1.69-.57.36-1.33.19-1.69-.38-.2-.33-.56-.52-.94-.52-.45 0-.85.28-.99.7L1.92 9.04c-.16.4-.55.65-1.01.65-.2 0-.41-.04-.61-.11zm19.38 0c-.46 0-.85-.25-1.01-.65l-1.63-4.14c-.14-.42-.54-.7-.99-.7-.38 0-.74.19-.94.52-.36.57-1.12.74-1.69.38-.57-.36-.74-1.12-.38-1.69.63-1.02 1.7-1.62 2.87-1.62 1.35 0 2.59.85 2.99 1.91l1.63 4.14c.26.67-.17 1.43-.84 1.66-.46.12-.93.07-1.38-.11z"/></svg>
        <div class="scan-line"></div>
    </div>
    <h2 style="margin-top: 30px; letter-spacing: 10px; font-weight:300;">SOVEREIGN UNIFIED ACCESS</h2>
    <p style="margin-top: 10px; color: #64748b; font-size: 13px;">BIOMETRIC MAIN CONTROL CENTER v9.4</p>
    <form action="/login" method="POST" style="margin-top: 40px; text-align: center;">
        <input type="text" name="id" placeholder="SENTINEL-ID" style="padding:10px; border-radius:10px; border:none; background:#111; color:#fff; width:220px; font-size:10px; margin-bottom:10px; text-transform:uppercase;"><br>
        <input type="password" name="password" placeholder="MASTER-KEY" style="padding:10px; border-radius:10px; border:none; background:#111; color:#fff; width:220px; font-size:10px; margin-bottom:10px;"><br>
        <button type="submit" style="background:#fbbf24; color:#000; border:none; padding:10px 40px; border-radius:10px; font-weight:800; cursor:pointer;">UNSAFE LOGON</button>
    </form>
</body>
</html>
"""

# --- DATABASE & AUTH ENGINE ---
def init_db():
    with sqlite3.connect(DB_PATH) as db:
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

init_db()

def get_db():
    db = sqlite3.connect(DB_PATH)
    db.row_factory = sqlite3.Row
    return db

@app.route('/admin')
def admin_redirect():
    return redirect('/')

@app.route('/')
def main():
    if not session.get('unified_auth'): return render_template_string(UNLOCK_UI)
    with get_db() as db:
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

@app.route('/biometric_unlock')
def biometric_unlock():
    session['unified_auth'] = True
    return redirect('/')

@app.route('/login', methods=['POST'])
def login():
    if request.form.get('id') == 'adithyantu' and request.form.get('password') == '1234':
        session['unified_auth'] = True
        return redirect('/')
    return "UNAUTHORIZED.", 401

@app.route('/simulate_attack', methods=['POST'])
def simulate_attack():
    if not session.get('unified_auth'): return redirect('/')
    payload = request.form.get('payload')
    # Generate random dummy IP for realistic demo stats
    dummy_ip = f"{random.randint(1,254)}.{random.randint(1,254)}.{random.randint(1,254)}.{random.randint(1,254)}"
    now = (datetime.utcnow() + timedelta(hours=5, minutes=30)).strftime('%Y-%m-%d %H:%M:%S IST')
    with get_db() as db:
        db.execute("INSERT INTO threats (timestamp, threat_type, ip_address, payload_data, source_type) VALUES (?,?,?,?,?)", 
                   (now, "Simulation Probe", dummy_ip, payload, "UNIFIED_PRO_SIM"))
        db.commit()
    return redirect('/')

@app.route('/ban/<ip>')
def ban_ip(ip):
    if not session.get('unified_auth'): return redirect('/')
    now = (datetime.utcnow() + timedelta(hours=5, minutes=30)).strftime('%Y-%m-%d %H:%M:%S IST')
    with get_db() as db:
        db.execute("INSERT OR IGNORE INTO blacklist VALUES (?,?)", (ip, now))
        db.commit()
    return redirect('/')

@app.route('/unban/<ip>')
def unban_ip(ip):
    if not session.get('unified_auth'): return redirect('/')
    with get_db() as db:
        db.execute("DELETE FROM blacklist WHERE ip_address = ?", (ip,))
        db.commit()
    return redirect('/')

@app.route('/unblock_all')
def unblock_all():
    if not session.get('unified_auth'): return redirect('/')
    with get_db() as db:
        db.execute("DELETE FROM blacklist")
        db.commit()
    return redirect('/')

@app.route('/logout')
def logout():
    session.pop('unified_auth', None)
    return redirect('/')

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=5001, debug=True)
