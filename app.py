from flask import Flask, render_template_string
import time
import datetime

app = Flask(__name__)
START_TIME = time.time()

# ─── HTML + CSS + JS Template ───────────────────────────────────────────────

TEMPLATE = """
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0"/>
<title>Hello Python App</title>
<style>
  /* ── Reset & Base ── */
  *, *::before, *::after { box-sizing: border-box; margin: 0; padding: 0; }

  :root {
    --sidebar-w: 240px;
    --sidebar-bg: #0f1523;
    --sidebar-border: #1e2a3a;
    --accent: #4f9eff;
    --accent-glow: rgba(79, 158, 255, 0.25);
    --text-primary: #e8edf2;
    --text-secondary: #7a8fa3;
    --card-bg: #162030;
    --card-border: #1e2d3d;
    --main-bg: #111923;
    --icon-size: 22px;
    --transition: 0.25s cubic-bezier(.4,0,.2,1);
  }

  body {
    font-family: 'Segoe UI', system-ui, sans-serif;
    background: var(--main-bg);
    color: var(--text-primary);
    min-height: 100vh;
    display: flex;
    overflow: hidden;
  }

  /* ── Sidebar ── */
  .sidebar {
    width: var(--sidebar-w);
    min-height: 100vh;
    background: var(--sidebar-bg);
    border-right: 1px solid var(--sidebar-border);
    display: flex;
    flex-direction: column;
    position: fixed;
    top: 0; left: 0; bottom: 0;
    z-index: 100;
    transition: width var(--transition);
  }

  .sidebar.collapsed { width: 72px; }

  /* Logo Area */
  .logo-area {
    padding: 24px 20px;
    display: flex;
    align-items: center;
    gap: 14px;
    border-bottom: 1px solid var(--sidebar-border);
  }
  .logo-icon {
    width: 40px; height: 40px;
    background: linear-gradient(135deg, #4f9eff, #a06cf0);
    border-radius: 10px;
    display: flex; align-items: center; justify-content: center;
    flex-shrink: 0;
  }
  .logo-icon svg { width: 24px; height: 24px; fill: #fff; }
  .logo-text { font-size: 18px; font-weight: 700; white-space: nowrap; overflow: hidden; opacity: 1; transition: opacity var(--transition); }
  .sidebar.collapsed .logo-text { opacity: 0; width: 0; overflow: hidden; }

  /* Nav Links */
  .nav-list { list-style: none; padding: 12px 10px; flex: 1; }
  .nav-item { margin-bottom: 2px; }
  .nav-link {
    display: flex; align-items: center; gap: 14px;
    padding: 12px 14px;
    border-radius: 8px;
    color: var(--text-secondary);
    text-decoration: none;
    font-size: 14px; font-weight: 500;
    transition: background var(--transition), color var(--transition), box-shadow var(--transition);
    cursor: pointer;
    white-space: nowrap;
  }
  .nav-link:hover {
    background: rgba(79,158,255,0.07);
    color: var(--text-primary);
  }
  .nav-link.active {
    background: var(--accent-glow);
    color: var(--accent);
    box-shadow: 0 0 12px var(--accent-glow);
  }
  .nav-link .nav-icon {
    width: var(--icon-size); height: var(--icon-size);
    display: flex; align-items: center; justify-content: center;
    flex-shrink: 0;
  }
  .nav-link .nav-icon svg { width: 20px; height: 20px; stroke: currentColor; fill: none; stroke-width: 2; stroke-linecap: round; stroke-linejoin: round; }
  .nav-link .nav-label { overflow: hidden; opacity: 1; transition: opacity var(--transition); }
  .sidebar.collapsed .nav-label { opacity: 0; width: 0; }
  .sidebar.collapsed .nav-link { padding: 12px; justify-content: center; }

  /* Sidebar Footer */
  .sidebar-footer {
    padding: 16px 10px;
    border-top: 1px solid var(--sidebar-border);
  }
  .sidebar-footer .nav-link { padding: 10px 14px; }

  /* ── Toggle Button ── */
  .toggle-btn {
    position: absolute;
    top: 50%;
    right: -14px;
    transform: translateY(-50%);
    width: 28px; height: 28px;
    background: var(--sidebar-bg);
    border: 1px solid var(--sidebar-border);
    border-radius: 50%;
    display: flex; align-items: center; justify-content: center;
    cursor: pointer;
    transition: background var(--transition);
    z-index: 101;
  }
  .toggle-btn:hover { background: var(--accent-glow); }
  .toggle-btn svg { width: 14px; height: 14px; stroke: var(--text-secondary); fill: none; stroke-width: 2.5; transition: transform var(--transition); }
  .sidebar.collapsed .toggle-btn svg { transform: scaleX(-1); }

  /* ── Main Content ── */
  .main {
    margin-left: var(--sidebar-w);
    flex: 1;
    min-height: 100vh;
    padding: 36px 40px;
    transition: margin-left var(--transition);
    overflow-y: auto;
  }
  .sidebar.collapsed ~ .main { margin-left: 72px; }

  /* Top Bar */
  .topbar {
    display: flex; justify-content: space-between; align-items: center;
    margin-bottom: 32px;
  }
  .topbar h1 { font-size: 24px; font-weight: 700; }
  .topbar .time-badge {
    font-size: 13px; color: var(--text-secondary);
    background: var(--card-bg); border: 1px solid var(--card-border);
    padding: 6px 14px; border-radius: 20px;
  }
  .topbar .time-badge span { color: var(--accent); font-weight: 600; }

  /* Cards Grid */
  .cards { display: grid; grid-template-columns: repeat(auto-fill, minmax(240px, 1fr)); gap: 18px; }
  .card {
    background: var(--card-bg);
    border: 1px solid var(--card-border);
    border-radius: 14px;
    padding: 24px;
    transition: border-color var(--transition), box-shadow var(--transition), transform 0.2s;
  }
  .card:hover {
    border-color: var(--accent);
    box-shadow: 0 4px 24px var(--accent-glow);
    transform: translateY(-2px);
  }
  .card-header { display: flex; align-items: center; gap: 14px; margin-bottom: 14px; }
  .card-icon {
    width: 44px; height: 44px; border-radius: 12px;
    display: flex; align-items: center; justify-content: center;
  }
  .card-icon svg { width: 22px; height: 22px; }

  .card-icon.blue   { background: rgba(79,158,255,0.15); }
  .card-icon.blue svg { stroke: #4f9eff; fill: none; stroke-width:2; stroke-linecap:round; stroke-linejoin:round; }

  .card-icon.green  { background: rgba(52,199,89,0.15); }
  .card-icon.green svg { stroke: #34c759; fill: none; stroke-width:2; stroke-linecap:round; stroke-linejoin:round; }

  .card-icon.purple { background: rgba(160,108,240,0.15); }
  .card-icon.purple svg { stroke: #a06cf0; fill: none; stroke-width:2; stroke-linecap:round; stroke-linejoin:round; }

  .card-icon.orange { background: rgba(255,159,64,0.15); }
  .card-icon.orange svg { stroke: #ff9f40; fill: none; stroke-width:2; stroke-linecap:round; stroke-linejoin:round; }

  .card-icon.red    { background: rgba(255,59,48,0.15); }
  .card-icon.red svg { stroke: #ff3b30; fill: none; stroke-width:2; stroke-linecap:round; stroke-linejoin:round; }

  .card-title { font-size: 15px; font-weight: 600; }
  .card-desc  { font-size: 13px; color: var(--text-secondary); line-height: 1.5; }

  /* Content Panel (shown per nav click) */
  .content-panel { display: none; }
  .content-panel.active { display: block; }

  /* Python Code Block */
  .code-block {
    background: #0a1018;
    border: 1px solid var(--card-border);
    border-radius: 10px;
    padding: 18px 20px;
    margin-top: 16px;
    overflow-x: auto;
  }
  .code-block pre { font-family: 'Fira Code', 'Consolas', monospace; font-size: 13px; line-height: 1.7; color: #c9d1d9; }
  .kw  { color: #ff7b72; }   /* keywords */
  .fn  { color: #d2a8ff; }   /* functions */
  .st  { color: #a5d6ff; }   /* strings */
  .cm  { color: #545b64; font-style: italic; } /* comments */
  .nb  { color: #79c0ff; }   /* builtins */

  /* Status Dots */
  .status-row { display: flex; align-items: center; gap: 8px; margin-top: 10px; }
  .dot { width: 9px; height: 9px; border-radius: 50%; }
  .dot.green { background: #34c759; box-shadow: 0 0 6px #34c759; }
  .dot.blue  { background: #4f9eff; box-shadow: 0 0 6px #4f9eff; }
  .status-row span { font-size: 13px; color: var(--text-secondary); }

  /* Info Table */
  .info-table { width: 100%; border-collapse: collapse; margin-top: 16px; }
  .info-table td { padding: 10px 14px; font-size: 14px; border-bottom: 1px solid var(--card-border); }
  .info-table td:first-child { color: var(--text-secondary); width: 160px; }
  .info-table td:last-child  { color: var(--text-primary); font-weight: 500; }
</style>
</head>
<body>

<!-- ── SIDEBAR ── -->
<aside class="sidebar" id="sidebar">
  <!-- Logo -->
  <div class="logo-area">
    <div class="logo-icon">
      <svg viewBox="0 0 24 24"><path d="M13 2L3 14h9l-1 8 10-12h-9l1-8z"/></svg>
    </div>
    <span class="logo-text">PyApp</span>
  </div>

  <!-- Nav -->
  <ul class="nav-list">
    <li class="nav-item">
      <a class="nav-link active" onclick="showPanel('dashboard')">
        <span class="nav-icon">
          <!-- Grid / Dashboard -->
          <svg viewBox="0 0 24 24"><rect x="3" y="3" width="7" height="7" rx="1"/><rect x="14" y="3" width="7" height="7" rx="1"/><rect x="3" y="14" width="7" height="7" rx="1"/><rect x="14" y="14" width="7" height="7" rx="1"/></svg>
        </span>
        <span class="nav-label">Dashboard</span>
      </a>
    </li>
    <li class="nav-item">
      <a class="nav-link" onclick="showPanel('code')">
        <span class="nav-icon">
          <!-- Code brackets -->
          <svg viewBox="0 0 24 24"><polyline points="16 18 22 12 16 6"/><polyline points="8 6 2 12 8 18"/></svg>
        </span>
        <span class="nav-label">Code</span>
      </a>
    </li>
    <li class="nav-item">
      <a class="nav-link" onclick="showPanel('info')">
        <span class="nav-icon">
          <!-- Info circle -->
          <svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="10"/><line x1="12" y1="16" x2="12" y2="12"/><line x1="12" y1="8" x2="12.01" y2="8"/></svg>
        </span>
        <span class="nav-label">Info</span>
      </a>
    </li>
    <li class="nav-item">
      <a class="nav-link" onclick="showPanel('status')">
        <span class="nav-icon">
          <!-- Activity -->
          <svg viewBox="0 0 24 24"><polyline points="22 12 18 12 15 21 9 3 6 12 2 12"/></svg>
        </span>
        <span class="nav-label">Status</span>
      </a>
    </li>
    <li class="nav-item">
      <a class="nav-link" onclick="showPanel('settings')">
        <span class="nav-icon">
          <!-- Gear -->
          <svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="3"/><path d="M19.4 15a1.65 1.65 0 0 0 .33 1.82l.06.06a2 2 0 0 1-2.83 2.83l-.06-.06a1.65 1.65 0 0 0-1.82-.33 1.65 1.65 0 0 0-1 1.51V21a2 2 0 0 1-4 0v-.09A1.65 1.65 0 0 0 9 19.4a1.65 1.65 0 0 0-1.82.33l-.06.06a2 2 0 0 1-2.83-2.83l.06-.06A1.65 1.65 0 0 0 4.68 15a1.65 1.65 0 0 0-1.51-1H3a2 2 0 0 1 0-4h.09A1.65 1.65 0 0 0 4.6 9a1.65 1.65 0 0 0-.33-1.82l-.06-.06a2 2 0 0 1 2.83-2.83l.06.06A1.65 1.65 0 0 0 9 4.68a1.65 1.65 0 0 0 1-1.51V3a2 2 0 0 1 4 0v.09a1.65 1.65 0 0 0 1 1.51 1.65 1.65 0 0 0 1.82-.33l.06-.06a2 2 0 0 1 2.83 2.83l-.06.06A1.65 1.65 0 0 0 19.4 9a1.65 1.65 0 0 0 1.51 1H21a2 2 0 0 1 0 4h-.09a1.65 1.65 0 0 0-1.51 1z"/></svg>
        </span>
        <span class="nav-label">Settings</span>
      </a>
    </li>
  </ul>

  <!-- Footer: Logout icon -->
  <div class="sidebar-footer">
    <a class="nav-link" onclick="alert('Logout clicked!')">
      <span class="nav-icon">
        <svg viewBox="0 0 24 24"><path d="M9 21H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h4"/><polyline points="16 17 21 12 16 7"/><line x1="21" y1="12" x2="9" y2="12"/></svg>
      </span>
      <span class="nav-label">Logout</span>
    </a>
  </div>

  <!-- Toggle collapse button -->
  <button class="toggle-btn" onclick="document.getElementById('sidebar').classList.toggle('collapsed')">
    <svg viewBox="0 0 24 24"><polyline points="15 18 9 12 15 6"/></svg>
  </button>
</aside>

<!-- ── MAIN ── -->
<main class="main">

  <!-- ===== DASHBOARD ===== -->
  <div class="content-panel active" id="panel-dashboard">
    <div class="topbar">
      <h1>Dashboard</h1>
      <div class="time-badge">Now: <span id="live-time">--:--:--</span></div>
    </div>
    <div class="cards">
      <!-- Card 1 -->
      <div class="card">
        <div class="card-header">
          <div class="card-icon blue">
            <svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="10"/><polyline points="12 6 12 12 16 14"/></svg>
          </div>
          <div><div class="card-title">Uptime</div></div>
        </div>
        <div class="card-desc" id="uptime-display">Calculaating...</div>
      </div>
      <!-- Card 2 -->
      <div class="card">
        <div class="card-header">
          <div class="card-icon green">
            <svg viewBox="0 0 24 24"><polyline points="22 12 18 12 15 21 9 3 6 12 2 12"/></svg>
          </div>
          <div><div class="card-title">Server Status</div></div>
        </div>
        <div class="status-row"><div class="dot green"></div><span>Running Smoothly</span></div>
      </div>
      <!-- Card 3 -->
      <div class="card">
        <div class="card-header">
          <div class="card-icon purple">
            <svg viewBox="0 0 24 24"><rect x="2" y="3" width="20" height="14" rx="2" ry="2"/><line x1="8" y1="21" x2="16" y2="21"/><line x1="12" y1="17" x2="12" y2="21"/></svg>
          </div>
          <div><div class="card-title">Python Version</div></div>
        </div>
        <div class="card-desc">{{ python_version }}</div>
      </div>
      <!-- Card 4 -->
      <div class="card">
        <div class="card-header">
          <div class="card-icon orange">
            <svg viewBox="0 0 24 24"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/></svg>
          </div>
          <div><div class="card-title">Flask Version</div></div>
        </div>
        <div class="card-desc">{{ flask_version }}</div>
      </div>
      <!-- Card 5 -->
      <div class="card">
        <div class="card-header">
          <div class="card-icon red">
            <svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="10"/><line x1="12" y1="8" x2="12" y2="12"/><line x1="12" y1="16" x2="12.01" y2="16"/></svg>
          </div>
          <div><div class="card-title">Port</div></div>
        </div>
        <div class="card-desc">Running on <strong style="color:#ff9f40">5000</strong></div>
      </div>
      <!-- Card 6 -->
      <div class="card">
        <div class="card-header">
          <div class="card-icon blue">
            <svg viewBox="0 0 24 24"><path d="M17 21v-2a4 4 0 0 0-4-4H5a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M23 21v-2a4 4 0 0 0-3-3.87"/><path d="M16 3.13a4 4 0 0 1 0 7.75"/></svg>
          </div>
          <div><div class="card-title">Users Connected</div></div>
        </div>
        <div class="card-desc">{{ requests_count }} request(s) so far</div>
      </div>
    </div>
  </div>

  <!-- ===== CODE ===== -->
  <div class="content-panel" id="panel-code">
    <div class="topbar"><h1>Source Code</h1></div>
    <div class="card">
      <div class="card-header">
        <div class="card-icon purple">
          <svg viewBox="0 0 24 24"><polyline points="16 18 22 12 16 6"/><polyline points="8 6 2 12 8 18"/></svg>
        </div>
        <div><div class="card-title">app.py — Main Application</div></div>
      </div>
      <div class="code-block"><pre><span class="cm"># app.py — Hello Python App (upgraded)</span>
<span class="kw">from</span> flask <span class="kw">import</span> Flask, render_template_string
<span class="kw">import</span> time, datetime

app = <span class="nb">Flask</span>(__name__)
START_TIME = <span class="nb">time</span>.time()

<span class="cm">@app.route('/')</span>
<span class="kw">def</span> <span class="fn">index</span>():
    <span class="kw">return</span> render_template_string(TEMPLATE,
        python_version=...,
        flask_version=...,
        uptime=...,
        now=...
    )

<span class="kw">if</span> __name__ == <span class="st">'__main__'</span>:
    app.<span class="fn">run</span>(debug=<span class="kw">True</span>)</pre></div>
    </div>
  </div>

  <!-- ===== INFO ===== -->
  <div class="content-panel" id="panel-info">
    <div class="topbar"><h1>Information</h1></div>
    <div class="card">
      <div class="card-header">
        <div class="card-icon blue">
          <svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="10"/><line x1="12" y1="16" x2="12" y2="12"/><line x1="12" y1="8" x2="12.01" y2="8"/></svg>
        </div>
        <div><div class="card-title">App Details</div></div>
      </div>
      <table class="info-table">
        <tr><td>App Name</td><td>Hello Python App</td></tr>
        <tr><td>Framework</td><td>Flask</td></tr>
        <tr><td>Language</td><td>Python {{ python_version }}</td></tr>
        <tr><td>Host</td><td>{{ host }}</td></tr>
        <tr><td>Start Time</td><td>{{ start_time }}</td></tr>
        <tr><td>Current Time</td><td>{{ now }}</td></tr>
      </table>
    </div>
  </div>

  <!-- ===== STATUS ===== -->
  <div class="content-panel" id="panel-status">
    <div class="topbar"><h1>Status</h1></div>
    <div class="cards">
      <div class="card">
        <div class="card-header">
          <div class="card-icon green">
            <svg viewBox="0 0 24 24"><path d="M22 11.08V12a10 10 0 1 1-5.93-9.14"/><polyline points="22 4 12 14.01 9 11.01"/></svg>
          </div>
          <div><div class="card-title">Server</div></div>
        </div>
        <div class="status-row"><div class="dot green"></div><span>Online & Running</span></div>
      </div>
      <div class="card">
        <div class="card-header">
          <div class="card-icon blue">
            <svg viewBox="0 0 24 24"><rect x="1" y="3" width="15" height="13" rx="2" ry="2"/><polygon points="16 8 20 8 23 11 23 16 16 16 16 8"/><circle cx="5.5" cy="18.5" r="2.5"/><circle cx="18.5" cy="18.5" r="2.5"/></svg>
          </div>
          <div><div class="card-title">Network</div></div>
        </div>
        <div class="status-row"><div class="dot blue"></div><span>Connected (localhost)</span></div>
      </div>
      <div class="card">
        <div class="card-header">
          <div class="card-icon orange">
            <svg viewBox="0 0 24 24"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/></svg>
          </div>
          <div><div class="card-title">Security</div></div>
        </div>
        <div class="status-row"><div class="dot green"></div><span>Debug Mode Active</span></div>
      </div>
    </div>
  </div>

  <!-- ===== SETTINGS ===== -->
  <div class="content-panel" id="panel-settings">
    <div class="topbar"><h1>Settings</h1></div>
    <div class="card" style="max-width:500px;">
      <div class="card-header">
        <div class="card-icon purple">
          <svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="3"/><path d="M19.4 15a1.65 1.65 0 0 0 .33 1.82l.06.06a2 2 0 0 1-2.83 2.83l-.06-.06a1.65 1.65 0 0 0-1.82-.33 1.65 1.65 0 0 0-1 1.51V21a2 2 0 0 1-4 0v-.09A1.65 1.65 0 0 0 9 19.4a1.65 1.65 0 0 0-1.82.33l-.06.06a2 2 0 0 1-2.83-2.83l.06-.06A1.65 1.65 0 0 0 4.68 15a1.65 1.65 0 0 0-1.51-1H3a2 2 0 0 1 0-4h.09A1.65 1.65 0 0 0 4.6 9a1.65 1.65 0 0 0-.33-1.82l-.06-.06a2 2 0 0 1 2.83-2.83l.06.06A1.65 1.65 0 0 0 9 4.68a1.65 1.65 0 0 0 1-1.51V3a2 2 0 0 1 4 0v.09a1.65 1.65 0 0 0 1 1.51 1.65 1.65 0 0 0 1.82-.33l.06-.06a2 2 0 0 1 2.83 2.83l-.06.06A1.65 1.65 0 0 0 19.4 9a1.65 1.65 0 0 0 1.51 1H21a2 2 0 0 1 0 4h-.09a1.65 1.65 0 0 0-1.51 1z"/></svg>
        </div>
        <div><div class="card-title">App Configuration</div></div>
      </div>
      <table class="info-table">
        <tr><td>Debug</td><td style="color:#34c759">Enabled</td></tr>
        <tr><td>Host</td><td>0.0.0.0</td></tr>
        <tr><td>Port</td><td>5000</td></tr>
        <tr><td>Threaded</td><td style="color:#34c759">Yes</td></tr>
      </table>
    </div>
  </div>

</main>

<!-- ── JS ── -->
<script>
  // Panel switcher
  function showPanel(name) {
    document.querySelectorAll('.content-panel').forEach(p => p.classList.remove('active'));
    document.querySelectorAll('.nav-link').forEach(l => l.classList.remove('active'));
    document.getElementById('panel-' + name).classList.add('active');
    event.currentTarget.classList.add('active');
  }

  // Live clock
  function tick() {
    const el = document.getElementById('live-time');
    if (el) el.textContent = new Date().toLocaleTimeString();
  }
  tick();
  setInterval(tick, 1000);
</script>

</body>
</html>
"""

# ─── Global request counter ────────────────────────────────────────────────
request_count = 0

# ─── Routes ─────────────────────────────────────────────────────────────────
import sys
import flask

@app.route("/")
def index():
    global request_count
    request_count += 1

    uptime_secs = time.time() - START_TIME
    hours, remainder = divmod(int(uptime_secs), 3600)
    minutes, seconds = divmod(remainder, 60)
    uptime_str = f"{hours}h {minutes}m {seconds}s"

    return render_template_string(
        TEMPLATE,
        python_version=f"{sys.version_info.major}.{sys.version_info.minor}.{sys.version_info.micro}",
        flask_version=flask.__version__,
        uptime=uptime_str,
        now=datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        start_time=datetime.datetime.fromtimestamp(START_TIME).strftime("%Y-%m-%d %H:%M:%S"),
        host="localhost:5000",
        requests_count=request_count
    )

# ─── Health-check endpoint ──────────────────────────────────────────────────
@app.route("/health")
def health():
    return {"status": "ok", "uptime_seconds": round(time.time() - START_TIME, 2)}

# ─── Run ────────────────────────────────────────────────────────────────────
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
