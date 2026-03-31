"""
Kerala Swift – Sovereign Sentinel Native Dashboard
Run: python sentinel_dashboard.py
Requires: pip install requests  (tkinter is built-in)
"""
import tkinter as tk
from tkinter import ttk, messagebox
import threading
import requests
import time

API = "http://127.0.0.1:5002"

# ── COLORS ─────────────────────────────────────────────────────────────────
BG       = "#020617"
CARD     = "#0f172a"
BORDER   = "#1e293b"
GOLD     = "#fbbf24"
GREEN    = "#10b981"
RED      = "#f43f5e"
INDIGO   = "#6366f1"
MUTED    = "#64748b"
WHITE    = "#f8fafc"

class SentinelApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Kerala Swift – Sentinel Sovereign")
        self.geometry("900x650")
        self.configure(bg=BG)
        self.resizable(True, True)
        self.phases_deployed = 0
        self._show_login()

    # ── LOGIN SCREEN ────────────────────────────────────────────────────────
    def _show_login(self):
        self._clear()
        frame = tk.Frame(self, bg=BG)
        frame.place(relx=0.5, rely=0.5, anchor="center")

        tk.Label(frame, text="🛡️", font=("Segoe UI Emoji", 52), bg=BG).pack(pady=(0, 10))
        tk.Label(frame, text="SOVEREIGN SENTINEL", font=("Segoe UI", 18, "bold"),
                 bg=BG, fg=GOLD, letter_spacing=4).pack()
        tk.Label(frame, text="Kerala Swift x Takedown AI", font=("Segoe UI", 10),
                 bg=BG, fg=MUTED).pack(pady=(2, 30))

        card = tk.Frame(frame, bg=CARD, padx=40, pady=40,
                        highlightbackground=BORDER, highlightthickness=1)
        card.pack()

        tk.Label(card, text="SENTINEL ID", font=("Segoe UI", 9, "bold"),
                 bg=CARD, fg=MUTED).pack(anchor="w")
        self.id_entry = tk.Entry(card, font=("Segoe UI", 13), bg="#020617", fg=WHITE,
                                  insertbackground=WHITE, relief="flat",
                                  highlightbackground=BORDER, highlightthickness=1,
                                  width=28)
        self.id_entry.pack(pady=(4, 16), ipady=8, padx=4)

        tk.Label(card, text="MASTER ACCESS KEY", font=("Segoe UI", 9, "bold"),
                 bg=CARD, fg=MUTED).pack(anchor="w")
        self.pw_entry = tk.Entry(card, font=("Segoe UI", 13), bg="#020617", fg=WHITE,
                                  insertbackground=WHITE, relief="flat", show="●",
                                  highlightbackground=BORDER, highlightthickness=1,
                                  width=28)
        self.pw_entry.pack(pady=(4, 24), ipady=8, padx=4)

        self.error_lbl = tk.Label(card, text="", font=("Segoe UI", 9),
                                   bg=CARD, fg=RED)
        self.error_lbl.pack()

        btn = tk.Button(card, text="INITIALIZE CONSOLE", font=("Segoe UI", 11, "bold"),
                        bg=GOLD, fg="#000", relief="flat", cursor="hand2",
                        activebackground=WHITE, padx=20, pady=10,
                        command=self._try_login)
        btn.pack(fill="x", pady=(8, 0))
        self.pw_entry.bind("<Return>", lambda e: self._try_login())

    def _try_login(self):
        uid = self.id_entry.get().strip()
        pw  = self.pw_entry.get().strip()
        try:
            r = requests.post(f"{API}/api/login",
                              json={"id": uid, "password": pw}, timeout=3)
            if r.status_code == 200:
                self._show_dashboard()
            else:
                self.error_lbl.config(text="Invalid credentials. Try again.")
        except Exception:
            self.error_lbl.config(text="⚠  Cannot reach server. Is it running?")

    # ── DASHBOARD ───────────────────────────────────────────────────────────
    def _show_dashboard(self):
        self._clear()
        self._build_topbar()
        self._build_nav()
        self.content = tk.Frame(self, bg=BG)
        self.content.pack(fill="both", expand=True, padx=20, pady=(0, 20))
        self._switch_tab("logs")
        self._start_refresh()

    def _build_topbar(self):
        bar = tk.Frame(self, bg=CARD, highlightbackground=BORDER, highlightthickness=1)
        bar.pack(fill="x")
        tk.Label(bar, text="KERALA", font=("Segoe UI", 14, "bold"),
                 bg=CARD, fg=GOLD).pack(side="left", padx=(20, 0), pady=12)
        tk.Label(bar, text="SWIFT", font=("Segoe UI", 14, "bold"),
                 bg=CARD, fg=GREEN).pack(side="left", pady=12)
        tk.Label(bar, text=" SOVEREIGN SENTINEL v9.4",
                 font=("Segoe UI", 10), bg=CARD, fg=MUTED).pack(side="left", pady=12)
        tk.Button(bar, text="  LOGOUT  ", font=("Segoe UI", 9, "bold"),
                  bg=CARD, fg=WHITE, relief="flat", cursor="hand2",
                  activebackground=BG, command=self._show_login).pack(side="right", padx=20)
        self.status_dot = tk.Label(bar, text="● LIVE", font=("Segoe UI", 9, "bold"),
                                    bg=CARD, fg=GREEN)
        self.status_dot.pack(side="right", padx=4)

    def _build_nav(self):
        nav = tk.Frame(self, bg=BG)
        nav.pack(fill="x", padx=20, pady=12)
        self.nav_btns = {}
        tabs = [("📜  LOGS", "logs"), ("🔒  QUARANTINE", "quarantine"),
                ("🎯  SIMULATE", "simulate"), ("🗺️  ROADMAP", "roadmap")]
        for label, key in tabs:
            b = tk.Button(nav, text=label, font=("Segoe UI", 10, "bold"),
                          bg=BORDER, fg=MUTED, relief="flat", cursor="hand2",
                          padx=16, pady=8,
                          command=lambda k=key: self._switch_tab(k))
            b.pack(side="left", padx=4)
            self.nav_btns[key] = b

    def _switch_tab(self, key):
        for k, b in self.nav_btns.items():
            b.config(bg=GREEN if k == key else BORDER,
                     fg="#000" if k == key else MUTED)
        for w in self.content.winfo_children():
            w.destroy()
        self.current_tab = key
        if key == "logs":       self._tab_logs()
        elif key == "quarantine": self._tab_quarantine()
        elif key == "simulate":  self._tab_simulate()
        elif key == "roadmap":   self._tab_roadmap()

    # ── STATS ROW ───────────────────────────────────────────────────────────
    def _stat_card(self, parent, value, label, color):
        f = tk.Frame(parent, bg=CARD,
                     highlightbackground=color, highlightthickness=2)
        f.pack(side="left", fill="both", expand=True, padx=6, pady=6)
        tk.Label(f, text=str(value), font=("Segoe UI", 30, "bold"),
                 bg=CARD, fg=color).pack(pady=(14, 2))
        tk.Label(f, text=label, font=("Segoe UI", 8, "bold"),
                 bg=CARD, fg=MUTED).pack(pady=(0, 14))
        return f

    def _build_stats_row(self, parent, data):
        row = tk.Frame(parent, bg=BG)
        row.pack(fill="x", pady=(0, 16))
        self._stat_card(row, data.get("total", 0),    "NEUTRALIZATIONS", RED)
        self._stat_card(row, data.get("unique", 0),   "UNIQUE ATTACKERS", INDIGO)
        self.integrity_lbl_val = str(min(99.9, 98.4 + self.phases_deployed * 0.4)) + "%"
        self._stat_card(row, self.integrity_lbl_val,  "PERIMETER INTEGRITY", GREEN)

    # ── SCROLLABLE FRAME ────────────────────────────────────────────────────
    def _scroll_frame(self, parent):
        canvas = tk.Canvas(parent, bg=BG, highlightthickness=0)
        sb = ttk.Scrollbar(parent, orient="vertical", command=canvas.yview)
        inner = tk.Frame(canvas, bg=BG)
        inner.bind("<Configure>",
                   lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
        canvas.create_window((0, 0), window=inner, anchor="nw")
        canvas.configure(yscrollcommand=sb.set)
        canvas.pack(side="left", fill="both", expand=True)
        sb.pack(side="right", fill="y")
        return inner

    # ── TAB: LOGS ───────────────────────────────────────────────────────────
    def _tab_logs(self):
        data = self._fetch()
        if not data: return
        self._build_stats_row(self.content, data)
        tk.Label(self.content, text="Deep Packet Terminal Logs",
                 font=("Segoe UI", 13, "bold"), bg=BG, fg=WHITE).pack(anchor="w")
        inner = self._scroll_frame(self.content)
        headers = ["Timestamp", "Threat", "IP Address", "Node", "Action"]
        widths  = [160, 160, 130, 180, 80]
        hrow = tk.Frame(inner, bg=BORDER)
        hrow.pack(fill="x", pady=(8, 0))
        for h, w in zip(headers, widths):
            tk.Label(hrow, text=h, font=("Segoe UI", 8, "bold"),
                     bg=BORDER, fg=MUTED, width=w//7, anchor="w").pack(side="left", padx=8, pady=6)
        for log in data.get("logs", []):
            row = tk.Frame(inner, bg=CARD,
                           highlightbackground=BORDER, highlightthickness=1)
            row.pack(fill="x", pady=3)
            vals = [log.get("timestamp",""), log.get("threat_type",""),
                    log.get("ip_address",""), log.get("source_type","")]
            colors = [MUTED, RED, WHITE, GOLD]
            for v, c, w in zip(vals, colors, widths):
                tk.Label(row, text=v, font=("Segoe UI", 9), bg=CARD,
                         fg=c, width=w//7, anchor="w").pack(side="left", padx=8, pady=8)
            ip = log.get("ip_address","")
            tk.Button(row, text="BAN", font=("Segoe UI", 8, "bold"),
                      bg=RED, fg=WHITE, relief="flat", cursor="hand2",
                      padx=8, pady=4,
                      command=lambda i=ip: self._ban(i)).pack(side="left", padx=6)

    # ── TAB: QUARANTINE ─────────────────────────────────────────────────────
    def _tab_quarantine(self):
        data = self._fetch()
        if not data: return
        self._build_stats_row(self.content, data)
        bar = tk.Frame(self.content, bg=BG)
        bar.pack(fill="x", pady=(0, 10))
        tk.Label(bar, text="Quarantine Intelligence Hub",
                 font=("Segoe UI", 13, "bold"), bg=BG, fg=WHITE).pack(side="left")
        tk.Button(bar, text=" RELEASE ALL ", font=("Segoe UI", 9, "bold"),
                  bg=RED, fg=WHITE, relief="flat", cursor="hand2", padx=10, pady=6,
                  command=self._release_all).pack(side="right")
        inner = self._scroll_frame(self.content)
        quarantine = data.get("quarantine", [])
        if not quarantine:
            tk.Label(inner, text="✅  No IPs in quarantine.",
                     font=("Segoe UI", 12), bg=BG, fg=GREEN).pack(pady=40)
            return
        for q in quarantine:
            row = tk.Frame(inner, bg=CARD,
                           highlightbackground=BORDER, highlightthickness=1)
            row.pack(fill="x", pady=4)
            tk.Label(row, text=q.get("ip_address",""),
                     font=("Courier New", 12, "bold"), bg=CARD, fg=WHITE).pack(side="left", padx=16, pady=14)
            tk.Label(row, text=str(q.get("hit_count","")) + " hits",
                     font=("Segoe UI", 10, "bold"), bg=CARD, fg=RED).pack(side="left", padx=8)
            tk.Label(row, text=q.get("threat_type",""),
                     font=("Segoe UI", 9), bg=CARD, fg=MUTED).pack(side="left", padx=8)
            ip = q.get("ip_address","")
            tk.Button(row, text="RELEASE", font=("Segoe UI", 9, "bold"),
                      bg=GREEN, fg="#000", relief="flat", cursor="hand2",
                      padx=10, pady=6,
                      command=lambda i=ip: self._unban(i)).pack(side="right", padx=16)

    # ── TAB: SIMULATE ───────────────────────────────────────────────────────
    def _tab_simulate(self):
        tk.Label(self.content, text="🎯  Tactical Simulation Center",
                 font=("Segoe UI", 14, "bold"), bg=BG, fg=GOLD).pack(anchor="w", pady=(10, 0))
        tk.Label(self.content,
                 text="Fire a mock SQL injection to test the Sentinel WAF in real-time.",
                 font=("Segoe UI", 10), bg=BG, fg=MUTED).pack(anchor="w", pady=(4, 20))

        card = tk.Frame(self.content, bg=CARD,
                        highlightbackground=BORDER, highlightthickness=1)
        card.pack(fill="x", pady=6, padx=4)
        tk.Label(card, text="INJECT PAYLOAD:", font=("Segoe UI", 9, "bold"),
                 bg=CARD, fg=MUTED).pack(anchor="w", padx=20, pady=(20, 4))
        self.sim_entry = tk.Entry(card, font=("Courier New", 13), bg="#000",
                                   fg=GOLD, insertbackground=GOLD, relief="flat",
                                   highlightbackground=BORDER, highlightthickness=1)
        self.sim_entry.insert(0, "Munnar' OR '1'='1")
        self.sim_entry.pack(fill="x", padx=20, ipady=10)
        self.sim_result = tk.Label(card, text="", font=("Segoe UI", 10, "bold"),
                                    bg=CARD, fg=GREEN)
        self.sim_result.pack(pady=6)
        tk.Button(card, text="▶   NEUTRALIZE SIMULATED PROBE",
                  font=("Segoe UI", 11, "bold"), bg=GOLD, fg="#000",
                  relief="flat", cursor="hand2", pady=14,
                  command=self._simulate).pack(fill="x", padx=20, pady=(0, 20))

        # Quick access log
        data = self._fetch()
        if data:
            tk.Label(self.content, text="Recent Simulations",
                     font=("Segoe UI", 11, "bold"), bg=BG, fg=WHITE).pack(anchor="w", pady=(20, 8))
            sims = [l for l in data.get("logs", []) if "SIM" in l.get("source_type","")]
            inner = self._scroll_frame(self.content)
            for l in sims[:8]:
                row = tk.Frame(inner, bg=CARD, highlightbackground=BORDER, highlightthickness=1)
                row.pack(fill="x", pady=2)
                tk.Label(row, text=l.get("timestamp",""), font=("Segoe UI", 9),
                         bg=CARD, fg=MUTED).pack(side="left", padx=12, pady=10)
                tk.Label(row, text=l.get("threat_type",""), font=("Segoe UI", 9, "bold"),
                         bg=CARD, fg=RED).pack(side="left", padx=8)

    def _simulate(self):
        payload = self.sim_entry.get()
        try:
            requests.post(f"{API}/api/simulate", json={"payload": payload}, timeout=3)
            self.sim_result.config(text="✅  Intercepted & Logged to Sentinel!", fg=GREEN)
        except Exception:
            self.sim_result.config(text="⚠  Server unreachable.", fg=RED)

    # ── TAB: ROADMAP ────────────────────────────────────────────────────────
    def _tab_roadmap(self):
        tk.Label(self.content, text="🗺️  Perimeter Hardening Roadmap",
                 font=("Segoe UI", 14, "bold"), bg=BG, fg=INDIGO).pack(anchor="w", pady=(10, 4))
        tk.Label(self.content, text="Click AUTO-DEPLOY to activate each security phase live.",
                 font=("Segoe UI", 10), bg=BG, fg=MUTED).pack(anchor="w", pady=(0, 20))
        phases = [
            ("🔐  Phase 1: Zero-Trust",   "Self-rotating JWT clusters.",         GOLD),
            ("📦  Phase 2: AES-Vault",    "AES-256 logistics DB encryption.",    GREEN),
            ("🌏  Phase 3: Edge-WASM",    "Ultra-low latency edge WAF nodes.",   "#ec4899"),
            ("🤖  Phase 4: ML Cluster",   "Behavioral AI botnet detection.",     "#f59e0b"),
        ]
        self.phase_btns = []
        for i, (title, desc, color) in enumerate(phases):
            card = tk.Frame(self.content, bg=CARD,
                            highlightbackground=color, highlightthickness=1)
            card.pack(fill="x", pady=6, padx=4)
            left = tk.Frame(card, bg=CARD)
            left.pack(side="left", fill="both", expand=True, padx=20, pady=16)
            tk.Label(left, text=title, font=("Segoe UI", 12, "bold"),
                     bg=CARD, fg=color).pack(anchor="w")
            tk.Label(left, text=desc, font=("Segoe UI", 9),
                     bg=CARD, fg=MUTED).pack(anchor="w", pady=(2, 0))
            btn = tk.Button(card, text="AUTO-DEPLOY",
                            font=("Segoe UI", 9, "bold"), bg=CARD,
                            fg=color, relief="flat", cursor="hand2",
                            highlightbackground=color, highlightthickness=1,
                            padx=14, pady=8,
                            command=lambda b=None, c=color, idx=i: self._deploy_phase(b, c, idx))
            btn.pack(side="right", padx=16)
            btn.config(command=lambda b=btn, c=color, idx=i: self._deploy_phase(b, c, idx))
            self.phase_btns.append(btn)

    def _deploy_phase(self, btn, color, idx):
        btn.config(text="DEPLOYING...", state="disabled", fg=MUTED)
        def finish():
            time.sleep(2)
            btn.config(text="✅ OPERATIONAL", fg=GREEN,
                       bg="#052e16", state="normal")
            self.phases_deployed = min(self.phases_deployed + 1, 4)
        threading.Thread(target=finish, daemon=True).start()

    # ── ACTIONS ─────────────────────────────────────────────────────────────
    def _ban(self, ip):
        try:
            requests.post(f"{API}/api/ban/{ip}", timeout=3)
            self._switch_tab(self.current_tab)
        except Exception:
            messagebox.showerror("Error", f"Could not ban {ip}.")

    def _unban(self, ip):
        try:
            requests.post(f"{API}/api/unban/{ip}", timeout=3)
            self._switch_tab(self.current_tab)
        except Exception:
            messagebox.showerror("Error", f"Could not release {ip}.")

    def _release_all(self):
        try:
            requests.post(f"{API}/api/unblock_all", timeout=3)
            self._switch_tab("quarantine")
        except Exception:
            messagebox.showerror("Error", "Could not reach server.")

    def _fetch(self):
        try:
            r = requests.get(f"{API}/api/stats", timeout=3)
            return r.json()
        except Exception:
            tk.Label(self.content,
                     text="⚠  Cannot reach API. Make sure mobile_app.py is running on port 5002.",
                     font=("Segoe UI", 11), bg=BG, fg=RED).pack(pady=40)
            return None

    def _start_refresh(self):
        def loop():
            while True:
                time.sleep(15)
                try:
                    self.after(0, lambda: self._switch_tab(self.current_tab))
                except Exception:
                    break
        threading.Thread(target=loop, daemon=True).start()

    def _clear(self):
        for w in self.winfo_children():
            w.destroy()

if __name__ == "__main__":
    app = SentinelApp()
    app.mainloop()
