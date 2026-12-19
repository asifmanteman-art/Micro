html_content = r'''<!DOCTYPE html>
<html lang="id">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<title>Pegadaian Micro Orbital Brain — Decision Intelligence Hub</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@500;600;700&family=Space+Grotesk:wght@600;700&display=swap" rel="stylesheet">
<script src="https://cdn.jsdelivr.net/npm/chart.js@4.4.1/dist/chart.umd.min.js"></script>
<style>
  :root {
    --bg-deep: #030712;
    --bg-panel: rgba(10, 18, 36, 0.88);
    --bg-card: rgba(15, 27, 52, 0.78);
    --bg-card-hover: rgba(20, 38, 72, 0.92);
    --border: rgba(148, 163, 184, 0.18);
    --border-bright: rgba(16, 185, 129, 0.45);
    --pegadaian-green: #00a859;
    --pegadaian-emerald: #10b981;
    --pegadaian-gold: #f59e0b;
    --cyan: #06b6d4;
    --blue: #3b82f6;
    --purple: #a855f7;
    --rose: #f43f5e;
    --text-main: #f8fafc;
    --text-muted: #94a3b8;
    --text-dim: #64748b;
    --radius: 16px;
    --shadow-hd: 0 20px 50px rgba(0, 0, 0, 0.65), inset 0 1px 0 rgba(255, 255, 255, 0.08);
  }

  * { box-sizing: border-box; margin: 0; padding: 0; }
  html, body {
    height: 100%;
    background: var(--bg-deep);
    color: var(--text-main);
    font-family: 'Inter', system-ui, -apple-system, sans-serif;
    overflow: hidden;
    -webkit-font-smoothing: antialiased;
  }

  /* Deep Space Background */
  #starfield {
    position: fixed;
    inset: 0;
    z-index: 0;
    pointer-events: none;
  }
  .nebula {
    position: fixed;
    inset: 0;
    z-index: 0;
    pointer-events: none;
    background:
      radial-gradient(circle at 50% 50%, rgba(16, 185, 129, 0.14) 0%, rgba(6, 182, 212, 0.05) 32%, transparent 65%),
      radial-gradient(circle at 18% 22%, rgba(59, 130, 246, 0.11) 0%, transparent 45%),
      radial-gradient(circle at 82% 78%, rgba(245, 158, 11, 0.10) 0%, transparent 45%);
  }

  /* Top HUD Header */
  .topbar {
    position: fixed;
    top: 0; left: 0; right: 0;
    height: 64px;
    z-index: 40;
    display: flex;
    align-items: center;
    justify-content: space-between;
    padding: 0 20px;
    background: linear-gradient(180deg, rgba(3, 7, 18, 0.92), rgba(3, 7, 18, 0.65));
    backdrop-filter: blur(16px);
    border-bottom: 1px solid var(--border);
    gap: 12px;
  }
  .brand {
    display: flex;
    align-items: center;
    gap: 12px;
    min-width: 0;
  }
  .brand-logo {
    width: 38px; height: 38px;
    border-radius: 12px;
    background: linear-gradient(135deg, var(--pegadaian-green), #059669 60%, var(--pegadaian-gold));
    display: grid;
    place-items: center;
    font-family: 'Space Grotesk', sans-serif;
    font-weight: 700;
    font-size: 16px;
    color: #03150c;
    box-shadow: 0 0 24px rgba(16, 185, 129, 0.5);
    flex-shrink: 0;
  }
  .brand-title h1 {
    font-family: 'Space Grotesk', sans-serif;
    font-size: 15px;
    letter-spacing: 0.3px;
    white-space: nowrap;
  }
  .brand-title p {
    font-size: 11px;
    color: var(--text-muted);
    white-space: nowrap;
  }

  .hud-metrics {
    display: flex;
    align-items: center;
    gap: 10px;
  }
  .hud-pill {
    display: flex;
    align-items: center;
    gap: 8px;
    padding: 6px 12px;
    border-radius: 999px;
    background: rgba(15, 23, 42, 0.8);
    border: 1px solid var(--border);
    font-size: 12px;
  }
  .hud-pill .dot {
    width: 8px; height: 8px; border-radius: 50%;
    background: var(--pegadaian-emerald);
    box-shadow: 0 0 10px var(--pegadaian-emerald);
  }
  .hud-pill strong {
    font-family: 'JetBrains Mono', monospace;
    color: #fff;
  }

  .top-actions {
    display: flex;
    align-items: center;
    gap: 8px;
  }
  .btn {
    border: 1px solid var(--border);
    background: rgba(15, 27, 52, 0.85);
    color: var(--text-main);
    padding: 7px 12px;
    border-radius: 10px;
    font-size: 12px;
    font-weight: 600;
    cursor: pointer;
    display: inline-flex;
    align-items: center;
    gap: 6px;
    transition: all 0.2s ease;
    font-family: inherit;
  }
  .btn:hover {
    border-color: var(--border-bright);
    background: rgba(16, 185, 129, 0.16);
    transform: translateY(-1px);
  }
  .btn-primary {
    background: linear-gradient(135deg, var(--pegadaian-green), #059669);
    border-color: rgba(16, 185, 129, 0.6);
    color: #fff;
    box-shadow: 0 6px 20px rgba(0, 168, 89, 0.3);
  }
  .btn-primary:hover {
    background: linear-gradient(135deg, #10b981, #047857);
  }
  .btn-gold {
    background: linear-gradient(135deg, #f59e0b, #d97706);
    border-color: rgba(245, 158, 11, 0.6);
    color: #111827;
  }
  .btn-danger {
    border-color: rgba(244, 63, 94, 0.4);
    color: #fda4af;
  }
  .btn-danger:hover {
    background: rgba(244, 63, 94, 0.18);
    border-color: #f43f5e;
  }

  /* Solar System Stage */
  .stage {
    position: fixed;
    inset: 64px 0 74px 0;
    z-index: 5;
    display: flex;
    align-items: center;
    justify-content: center;
    overflow: hidden;
  }
  .solar-system {
    position: relative;
    width: min(88vw, 760px);
    height: min(88vw, 760px);
    max-height: calc(100vh - 150px);
    max-width: calc(100vh - 150px);
    display: flex;
    align-items: center;
    justify-content: center;
  }
  #orbit-lines {
    position: absolute;
    inset: 0;
    width: 100%;
    height: 100%;
    pointer-events: none;
  }

  /* Sun: Pusat Pemikiran */
  .sun {
    position: relative;
    z-index: 20;
    width: 132px;
    height: 132px;
    border-radius: 50%;
    border: 2px solid rgba(251, 191, 36, 0.7);
    background: radial-gradient(circle at 35% 32%, #fef08a 0%, #f59e0b 32%, #00a859 74%, #064e3b 100%);
    box-shadow:
      0 0 35px rgba(245, 158, 11, 0.6),
      0 0 75px rgba(16, 185, 129, 0.45),
      inset 0 0 24px rgba(255, 255, 255, 0.35);
    cursor: pointer;
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    text-align: center;
    color: #fff;
    transition: transform 0.3s ease, box-shadow 0.3s ease;
    animation: sunPulse 4s ease-in-out infinite;
  }
  .sun:hover {
    transform: scale(1.08);
    box-shadow:
      0 0 50px rgba(245, 158, 11, 0.85),
      0 0 110px rgba(16, 185, 129, 0.65);
  }
  .sun-ring {
    position: absolute;
    inset: -14px;
    border-radius: 50%;
    border: 1px dashed rgba(251, 191, 36, 0.45);
    animation: spinSlow 24s linear infinite;
    pointer-events: none;
  }
  .sun-title {
    font-family: 'Space Grotesk', sans-serif;
    font-size: 13px;
    font-weight: 700;
    line-height: 1.15;
    text-shadow: 0 2px 10px rgba(0,0,0,0.7);
  }
  .sun-score {
    margin-top: 4px;
    font-family: 'JetBrains Mono', monospace;
    font-size: 16px;
    font-weight: 700;
    background: rgba(3, 7, 18, 0.65);
    padding: 2px 8px;
    border-radius: 999px;
    border: 1px solid rgba(251, 191, 36, 0.5);
  }
  .sun-sub {
    font-size: 9px;
    letter-spacing: 0.8px;
    text-transform: uppercase;
    opacity: 0.92;
    margin-top: 3px;
  }

  @keyframes sunPulse {
    0%, 100% { box-shadow: 0 0 35px rgba(245, 158, 11, 0.55), 0 0 75px rgba(16, 185, 129, 0.42); }
    50% { box-shadow: 0 0 50px rgba(245, 158, 11, 0.78), 0 0 100px rgba(16, 185, 129, 0.6); }
  }
  @keyframes spinSlow {
    from { transform: rotate(0deg); }
    to { transform: rotate(360deg); }
  }

  /* Orbiting Planets */
  .planet-node {
    position: absolute;
    top: 50%;
    left: 50%;
    transform: translate(-50%, -50%);
    z-index: 15;
    cursor: pointer;
    display: flex;
    flex-direction: column;
    align-items: center;
    transition: filter 0.2s ease;
    user-select: none;
  }
  .planet-node:hover {
    z-index: 30;
  }
  .planet-sphere {
    width: 48px;
    height: 48px;
    border-radius: 50%;
    display: grid;
    place-items: center;
    font-size: 19px;
    position: relative;
    border: 1.5px solid rgba(255, 255, 255, 0.35);
    transition: transform 0.25s ease, box-shadow 0.25s ease;
  }
  .planet-node:hover .planet-sphere {
    transform: scale(1.22);
  }
  /* Saturn-style Golden Ring for Evaluasi Kinerja */
  .planet-node.has-gold-ring .planet-sphere::after {
    content: "";
    position: absolute;
    width: 78px;
    height: 24px;
    border-radius: 50%;
    border: 2.5px solid rgba(251, 191, 36, 0.9);
    box-shadow: 0 0 14px rgba(245, 158, 11, 0.7);
    transform: rotate(-22deg);
    pointer-events: none;
  }
  /* Radar Aura for Data Usaha Wilayah */
  .planet-node.has-radar .planet-sphere::after {
    content: "";
    position: absolute;
    inset: -9px;
    border-radius: 50%;
    border: 1.5px solid rgba(6, 182, 212, 0.75);
    animation: radarPulse 2.4s ease-out infinite;
    pointer-events: none;
  }
  @keyframes radarPulse {
    0% { transform: scale(0.88); opacity: 0.9; }
    100% { transform: scale(1.42); opacity: 0; }
  }

  .planet-label {
    margin-top: 6px;
    padding: 2px 8px;
    border-radius: 999px;
    background: rgba(3, 7, 18, 0.82);
    border: 1px solid rgba(148, 163, 184, 0.28);
    font-size: 10.5px;
    font-weight: 600;
    color: #e2e8f0;
    white-space: nowrap;
    backdrop-filter: blur(6px);
  }

  /* Floating Hover Tooltip */
  .tooltip-hud {
    position: fixed;
    z-index: 60;
    pointer-events: none;
    background: rgba(7, 14, 29, 0.95);
    border: 1px solid var(--border-bright);
    border-radius: 12px;
    padding: 10px 14px;
    max-width: 260px;
    box-shadow: var(--shadow-hd);
    opacity: 0;
    transform: translateY(6px);
    transition: opacity 0.15s ease, transform 0.15s ease;
    font-size: 12px;
  }
  .tooltip-hud.show {
    opacity: 1;
    transform: translateY(0);
  }
  .tooltip-hud h4 {
    font-family: 'Space Grotesk', sans-serif;
    font-size: 13px;
    margin-bottom: 4px;
    color: var(--pegadaian-emerald);
  }
  .tooltip-hud p {
    color: var(--text-muted);
    line-height: 1.4;
  }

  /* Left & Right Floating Quick Cards on Desktop */
  .side-hud {
    position: fixed;
    top: 82px;
    width: 268px;
    z-index: 25;
    display: flex;
    flex-direction: column;
    gap: 10px;
    pointer-events: auto;
  }
  .side-hud.left { left: 18px; }
  .side-hud.right { right: 18px; }
  .mini-card {
    background: rgba(8, 15, 32, 0.78);
    backdrop-filter: blur(14px);
    border: 1px solid var(--border);
    border-radius: 14px;
    padding: 12px 14px;
    box-shadow: 0 12px 30px rgba(0, 0, 0, 0.45);
  }
  .mini-card-head {
    display: flex;
    align-items: center;
    justify-content: space-between;
    font-size: 11px;
    text-transform: uppercase;
    letter-spacing: 0.7px;
    color: var(--text-muted);
    margin-bottom: 8px;
  }
  .kpi-mini-row {
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 4px 0;
    font-size: 12px;
    border-bottom: 1px dashed rgba(148, 163, 184, 0.12);
  }
  .kpi-mini-row:last-child { border-bottom: none; }
  .mono { font-family: 'JetBrains Mono', monospace; }

  /* Bottom Orbital Dock */
  .dock {
    position: fixed;
    bottom: 12px;
    left: 50%;
    transform: translateX(-50%);
    z-index: 40;
    display: flex;
    align-items: center;
    gap: 6px;
    padding: 8px 12px;
    border-radius: 18px;
    background: rgba(8, 15, 32, 0.88);
    backdrop-filter: blur(18px);
    border: 1px solid var(--border);
    box-shadow: var(--shadow-hd);
    max-width: 96vw;
    overflow-x: auto;
  }
  .dock-btn {
    border: 1px solid transparent;
    background: rgba(15, 27, 52, 0.65);
    color: var(--text-main);
    border-radius: 11px;
    padding: 7px 10px;
    font-size: 11.5px;
    font-weight: 600;
    cursor: pointer;
    display: inline-flex;
    align-items: center;
    gap: 6px;
    white-space: nowrap;
    transition: all 0.2s ease;
    font-family: inherit;
  }
  .dock-btn:hover, .dock-btn.active {
    background: rgba(16, 185, 129, 0.2);
    border-color: var(--border-bright);
    transform: translateY(-2px);
  }
  .dock-btn.gold-accent {
    border-color: rgba(245, 158, 11, 0.45);
    background: rgba(245, 158, 11, 0.14);
  }

  /* Modal / Drawer Workspace */
  .modal-backdrop {
    position: fixed;
    inset: 0;
    z-index: 80;
    background: rgba(2, 6, 18, 0.78);
    backdrop-filter: blur(10px);
    display: none;
    align-items: center;
    justify-content: center;
    padding: 18px;
  }
  .modal-backdrop.open { display: flex; }
  .modal-panel {
    width: min(1180px, 96vw);
    height: min(88vh, 860px);
    background: var(--bg-panel);
    border: 1px solid rgba(16, 185, 129, 0.35);
    border-radius: 22px;
    box-shadow: var(--shadow-hd);
    display: flex;
    flex-direction: column;
    overflow: hidden;
    animation: modalIn 0.24s cubic-bezier(0.16, 1, 0.3, 1);
  }
  @keyframes modalIn {
    from { opacity: 0; transform: scale(0.96) translateY(14px); }
    to { opacity: 1; transform: scale(1) translateY(0); }
  }
  .modal-header {
    padding: 16px 22px;
    border-bottom: 1px solid var(--border);
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 12px;
    background: linear-gradient(90deg, rgba(16, 185, 129, 0.12), rgba(6, 182, 212, 0.06), transparent);
  }
  .modal-title-wrap {
    display: flex;
    align-items: center;
    gap: 12px;
  }
  .modal-icon {
    width: 42px; height: 42px;
    border-radius: 13px;
    display: grid;
    place-items: center;
    font-size: 20px;
    border: 1px solid rgba(255,255,255,0.2);
  }
  .modal-title-wrap h2 {
    font-family: 'Space Grotesk', sans-serif;
    font-size: 19px;
  }
  .modal-title-wrap p {
    font-size: 12px;
    color: var(--text-muted);
    margin-top: 2px;
  }
  .modal-body {
    flex: 1;
    overflow-y: auto;
    padding: 20px 22px 28px;
  }
  .modal-body::-webkit-scrollbar { width: 8px; }
  .modal-body::-webkit-scrollbar-thumb { background: rgba(148, 163, 184, 0.25); border-radius: 999px; }

  /* UI Grid & Cards inside Modal */
  .grid { display: grid; gap: 14px; }
  .grid-2 { grid-template-columns: repeat(2, minmax(0, 1fr)); }
  .grid-3 { grid-template-columns: repeat(3, minmax(0, 1fr)); }
  .grid-4 { grid-template-columns: repeat(4, minmax(0, 1fr)); }
  .card {
    background: var(--bg-card);
    border: 1px solid var(--border);
    border-radius: var(--radius);
    padding: 16px;
  }
  .card h3 {
    font-family: 'Space Grotesk', sans-serif;
    font-size: 15px;
    margin-bottom: 10px;
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 8px;
  }
  .stat-value {
    font-family: 'JetBrains Mono', monospace;
    font-size: 24px;
    font-weight: 700;
    margin: 4px 0;
  }
  .stat-sub { font-size: 12px; color: var(--text-muted); }

  .badge {
    display: inline-flex;
    align-items: center;
    gap: 4px;
    padding: 3px 9px;
    border-radius: 999px;
    font-size: 11px;
    font-weight: 600;
    white-space: nowrap;
  }
  .b-green { background: rgba(16, 185, 129, 0.16); color: #34d399; border: 1px solid rgba(16, 185, 129, 0.35); }
  .b-gold { background: rgba(245, 158, 11, 0.16); color: #fbbf24; border: 1px solid rgba(245, 158, 11, 0.35); }
  .b-rose { background: rgba(244, 63, 94, 0.16); color: #fb7185; border: 1px solid rgba(244, 63, 94, 0.35); }
  .b-cyan { background: rgba(6, 182, 212, 0.16); color: #22d3ee; border: 1px solid rgba(6, 182, 212, 0.35); }
  .b-purple { background: rgba(168, 85, 247, 0.16); color: #c084fc; border: 1px solid rgba(168, 85, 247, 0.35); }
  .b-blue { background: rgba(59, 130, 246, 0.16); color: #60a5fa; border: 1px solid rgba(59, 130, 246, 0.35); }

  /* Forms & Tables */
  .form-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(170px, 1fr));
    gap: 10px;
    margin-bottom: 12px;
  }
  .field label {
    display: block;
    font-size: 11px;
    color: var(--text-muted);
    margin-bottom: 4px;
    font-weight: 600;
  }
  .field input, .field select, .field textarea {
    width: 100%;
    background: rgba(3, 7, 18, 0.72);
    border: 1px solid var(--border);
    color: #fff;
    border-radius: 10px;
    padding: 8px 10px;
    font-size: 12.5px;
    font-family: inherit;
    outline: none;
  }
  .field input:focus, .field select:focus, .field textarea:focus {
    border-color: var(--pegadaian-emerald);
  }

  .table-wrap {
    overflow-x: auto;
    border: 1px solid var(--border);
    border-radius: 12px;
  }
  table {
    width: 100%;
    border-collapse: collapse;
    font-size: 12.5px;
  }
  th, td {
    padding: 10px 12px;
    text-align: left;
    border-bottom: 1px solid rgba(148, 163, 184, 0.12);
    vertical-align: top;
  }
  th {
    background: rgba(15, 23, 42, 0.9);
    color: var(--text-muted);
    font-size: 11px;
    text-transform: uppercase;
    letter-spacing: 0.6px;
  }
  tr:hover td { background: rgba(255, 255, 255, 0.025); }

  /* Progress bar */
  .progress-track {
    height: 8px;
    border-radius: 999px;
    background: rgba(148, 163, 184, 0.15);
    overflow: hidden;
  }
  .progress-fill {
    height: 100%;
    border-radius: 999px;
    background: linear-gradient(90deg, var(--pegadaian-green), var(--cyan));
    transition: width 0.35s ease;
  }

  /* Playbook & Connectivity Cards */
  .decision-card {
    background: linear-gradient(145deg, rgba(15, 27, 52, 0.92), rgba(7, 17, 36, 0.95));
    border: 1px solid rgba(16, 185, 129, 0.28);
    border-radius: 16px;
    padding: 16px;
    margin-bottom: 14px;
  }
  .conn-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
    gap: 8px;
    margin-top: 10px;
  }
  .conn-chip {
    background: rgba(3, 7, 18, 0.55);
    border: 1px solid var(--border);
    border-radius: 10px;
    padding: 9px 11px;
    font-size: 12px;
    line-height: 1.45;
  }
  .conn-chip strong {
    display: block;
    font-size: 11px;
    text-transform: uppercase;
    color: var(--cyan);
    margin-bottom: 3px;
  }

  .playbook-item {
    display: flex;
    gap: 12px;
    align-items: flex-start;
    padding: 12px;
    border-radius: 12px;
    border: 1px solid var(--border);
    background: rgba(3, 7, 18, 0.5);
    margin-bottom: 8px;
  }
  .playbook-item input[type="checkbox"] {
    width: 18px; height: 18px;
    margin-top: 2px;
    accent-color: var(--pegadaian-emerald);
    cursor: pointer;
    flex-shrink: 0;
  }
  .playbook-item.done {
    border-color: rgba(16, 185, 129, 0.45);
    background: rgba(16, 185, 129, 0.09);
  }

  .tabs {
    display: flex;
    gap: 8px;
    flex-wrap: wrap;
    margin-bottom: 14px;
  }
  .tab-btn {
    border: 1px solid var(--border);
    background: rgba(3, 7, 18, 0.6);
    color: var(--text-muted);
    padding: 7px 14px;
    border-radius: 10px;
    font-size: 12px;
    font-weight: 600;
    cursor: pointer;
    font-family: inherit;
  }
  .tab-btn.active {
    background: rgba(16, 185, 129, 0.2);
    border-color: var(--pegadaian-emerald);
    color: #fff;
  }

  .chart-box {
    position: relative;
    height: 245px;
    width: 100%;
  }

  .toast {
    position: fixed;
    top: 76px;
    left: 50%;
    transform: translateX(-50%) translateY(-16px);
    background: rgba(6, 78, 59, 0.96);
    border: 1px solid #34d399;
    color: #ecfdf5;
    padding: 10px 18px;
    border-radius: 999px;
    font-size: 12.5px;
    font-weight: 600;
    z-index: 120;
    opacity: 0;
    pointer-events: none;
    transition: all 0.25s ease;
    box-shadow: 0 12px 30px rgba(0,0,0,0.5);
  }
  .toast.show { opacity: 1; transform: translateX(-50%) translateY(0); }

  @media (max-width: 1180px) {
    .side-hud { display: none; }
    .hud-metrics { display: none; }
  }
  @media (max-width: 768px) {
    .grid-2, .grid-3, .grid-4 { grid-template-columns: 1fr; }
    .brand-title p { display: none; }
    .sun { width: 104px; height: 104px; }
    .planet-sphere { width: 38px; height: 38px; font-size: 16px; }
    .planet-label { font-size: 9.5px; }
  }
</style>
</head>
<body>
<canvas id="starfield"></canvas>
<div class="nebula"></div>

<!-- Top HUD -->
<header class="topbar">
  <div class="brand">
    <div class="brand-logo">PG</div>
    <div class="brand-title">
      <h1>Pegadaian Micro Orbital Brain</h1>
      <p>Decision Intelligence Hub • Bisnis Mikro (Kredit Angsuran)</p>
    </div>
  </div>

  <div class="hud-metrics" id="hudMetrics">
    <div class="hud-pill"><span class="dot"></span>Keyakinan: <strong id="hudConfidence">91%</strong></div>
    <div class="hud-pill">Postur: <strong id="hudPosture">Ekspansi Terukur</strong></div>
    <div class="hud-pill">NPL: <strong id="hudNpl">2.1%</strong></div>
  </div>

  <div class="top-actions">
    <button class="btn" id="btnToggleOrbit" onclick="toggleOrbit()">⏸ Pause Orbit</button>
    <button class="btn" onclick="exportJSON()">⬇ Export JSON</button>
    <button class="btn" onclick="document.getElementById('importFile').click()">⬆ Import JSON</button>
    <input type="file" id="importFile" accept=".json" style="display:none" onchange="importJSON(event)" />
    <button class="btn btn-gold" onclick="openModule('evaluasi')">🪐 Evaluasi</button>
  </div>
</header>

<!-- Side Quick Telemetry (Desktop) -->
<aside class="side-hud left">
  <div class="mini-card">
    <div class="mini-card-head">
      <span>Telemetri KPI Mikro</span>
      <span class="badge b-green" id="sideKpiBadge">On-Track</span>
    </div>
    <div id="sideKpiList"></div>
  </div>
  <div class="mini-card">
    <div class="mini-card-head">
      <span>Klaster Wilayah Aktif</span>
      <span class="badge b-cyan">6 Kec</span>
    </div>
    <div id="sideRegionList"></div>
  </div>
</aside>

<aside class="side-hud right">
  <div class="mini-card">
    <div class="mini-card-head">
      <span>Sinyal Pusat Pemikiran</span>
      <span class="badge b-gold" id="sideConfidence">91%</span>
    </div>
    <div id="sideDecisionSummary" style="font-size:12px; color:#cbd5e1; line-height:1.5;"></div>
    <button class="btn btn-primary" style="width:100%; justify-content:center; margin-top:10px;" onclick="openModule('brain')">
      ☀ Buka Pusat Pemikiran
    </button>
  </div>
  <div class="mini-card">
    <div class="mini-card-head">
      <span>Eksekusi Tim Mikro</span>
      <span class="mono" id="sidePlaybookPct" style="color:#34d399; font-weight:700;">0%</span>
    </div>
    <div class="progress-track"><div class="progress-fill" id="sidePlaybookBar" style="width:0%"></div></div>
    <p style="font-size:11.5px; color:var(--text-muted); margin-top:8px;">Klik Matahari atau planet mana saja untuk analisis mendalam & input manual.</p>
  </div>
</aside>

<!-- Solar System Stage -->
<main class="stage">
  <div class="solar-system" id="solarSystem">
    <svg id="orbit-lines" viewBox="0 0 800 800"></svg>

    <button class="sun" onclick="openModule('brain')" onmouseenter="showTooltip(event, 'brain')" onmouseleave="hideTooltip()">
      <span class="sun-ring"></span>
      <span class="sun-title">PUSAT<br>PEMIKIRAN</span>
      <span class="sun-score" id="sunScore">91%</span>
      <span class="sun-sub">9 Konektivitas</span>
    </button>

    <div id="planetsLayer"></div>
  </div>
</main>

<!-- Floating Tooltip -->
<div class="tooltip-hud" id="tooltipHud">
  <h4 id="ttTitle"></h4>
  <p id="ttDesc"></p>
</div>

<!-- Bottom Orbital Dock -->
<nav class="dock" id="orbitalDock"></nav>

<!-- Module Modal -->
<div class="modal-backdrop" id="modalBackdrop" onclick="if(event.target===this) closeModal()">
  <div class="modal-panel">
    <div class="modal-header">
      <div class="modal-title-wrap">
        <div class="modal-icon" id="modalIcon">☀</div>
        <div>
          <h2 id="modalTitle">Pusat Pemikiran</h2>
          <p id="modalSubtitle">Rekomendasi strategis lintas konektivitas</p>
        </div>
      </div>
      <div style="display:flex; gap:8px; align-items:center;">
        <button class="btn btn-danger" onclick="resetDefaultData()" title="Kembalikan data awal">↺ Reset</button>
        <button class="btn" onclick="closeModal()">✕ Tutup</button>
      </div>
    </div>
    <div class="modal-body" id="modalBody"></div>
  </div>
</div>

<div class="toast" id="toast"></div>

<script>
const STORAGE_KEY = 'pegadaian_orbital_brain_v3';

const PLANETS = [
  { id: 'kpi', name: 'Target KPI', icon: '🎯', color: '#10b981', grad: 'radial-gradient(circle at 30% 30%, #6ee7b7, #059669 65%, #064e3b)', radius: 138, speed: 0.24, angle: 0.2, desc: 'Input manual target & realisasi OSL, NPL, NOA, Pencairan, FBI + simulasi skenario.' },
  { id: 'peluang', name: 'Peluang', icon: '🚀', color: '#06b6d4', grad: 'radial-gradient(circle at 30% 30%, #67e8f9, #0891b2 65%, #164e63)', radius: 170, speed: 0.20, angle: 1.0, desc: 'Peluang ekosistem Ultra Mikro (Holding BRI-PNM-Pegadaian), cross-sell KCA, dan klaster UMKM.' },
  { id: 'tantangan', name: 'Tantangan', icon: '⚡', color: '#f43f5e', grad: 'radial-gradient(circle at 30% 30%, #fda4af, #e11d48 65%, #881337)', radius: 202, speed: 0.17, angle: 1.9, desc: 'Pemetaan risiko NPL, persaingan bunga KUR/fintech, dan hambatan operasional lapangan.' },
  { id: 'kebijakan', name: 'Kebijakan', icon: '🛡️', color: '#3b82f6', grad: 'radial-gradient(circle at 30% 30%, #93c5fd, #2563eb 65%, #1e3a8a)', radius: 234, speed: 0.15, angle: 2.7, desc: 'Koridor SOP 5C, LTV agunan BPKB/SHM, SLA pencairan, dan prinsip kehati-hatian.' },
  { id: 'perencanaan', name: 'Perencanaan', icon: '📅', color: '#8b5cf6', grad: 'radial-gradient(circle at 30% 30%, #c4b5fd, #7c3aed 65%, #4c1d95)', radius: 266, speed: 0.13, angle: 3.5, desc: 'Roadmap konkret Bulanan, Triwulanan, hingga Tahunan untuk menembus target KPI.' },
  { id: 'ide', name: 'Ide Baru', icon: '💡', color: '#eab308', grad: 'radial-gradient(circle at 30% 30%, #fef08a, #ca8a04 65%, #713f12)', radius: 298, speed: 0.11, angle: 4.3, desc: 'Inkubasi inovasi akuisisi, bundling Tabungan Emas, dan digitalisasi Tim Mikro.' },
  { id: 'nasabah', name: 'Analisis Nasabah', icon: '👥', color: '#ec4899', grad: 'radial-gradient(circle at 30% 30%, #f9a8d4, #db2777 65%, #831843)', radius: 330, speed: 0.095, angle: 5.1, desc: 'Scoring manual 5C nasabah Kredit Angsuran (Kreasi, KUR Syariah, Kupedes) & profil risiko.' },
  { id: 'evaluasi', name: 'Evaluasi Kinerja', icon: '🪐', color: '#f59e0b', grad: 'radial-gradient(circle at 30% 30%, #fde68a, #d97706 62%, #78350f)', radius: 362, speed: 0.08, angle: 5.9, ring: 'gold', desc: 'Dashboard Evaluasi HD: grafik OSL vs NPL, Radar 5 Pilar Tim Mikro, Kolektibilitas & Log Rapat.' },
  { id: 'wilayah', name: 'Data Usaha Wilayah', icon: '🗺️', color: '#14b8a6', grad: 'radial-gradient(circle at 30% 30%, #5eead4, #0d9488 62%, #134e4a)', radius: 392, speed: 0.068, angle: 0.75, ring: 'radar', desc: 'Pemetaan usaha Besar–Kecil di Bumiayu, Ajibarang, Cilongok, Wangon, Jatilawang & Sampang.' }
];

const DEFAULT_STATE = {
  kpi: {
    oslTarget: 85.0, oslActual: 76.4,
    disbTarget: 32.0, disbActual: 27.8,
    noaTarget: 1450, noaActual: 1290,
    nplLimit: 2.5, nplActual: 2.1,
    fbiTarget: 2.4, fbiActual: 2.05,
    rmProdTarget: 1.8, rmProdActual: 1.58
  },
  peluang: [
    { id: 1, title: 'Konversi Nasabah Gadai (KCA) Loyal ke Kreasi', impact: 'Tinggi', detail: 'Basis nasabah gadai eksisting yang memiliki usaha aktif memiliki riwayat bayar teruji (low acquisition cost).' },
    { id: 2, title: 'Sinergi Ekosistem Ultra Mikro (SenyuM BRI–PNM–Pegadaian)', impact: 'Tinggi', detail: 'Referral nasabah naik kelas dari PNM Mekaar & kolokasi SenyuM untuk pembiayaan Kreasi Ultra Mikro & KUR Syariah.' },
    { id: 3, title: 'Klaster Komoditas & Pasar Strategis Jalur Selatan', impact: 'Tinggi', detail: 'Konsentrasi pedagang pasar & pengepul di Bumiayu, Ajibarang, Cilongok, Wangon, Jatilawang, dan Sampang.' },
    { id: 4, title: 'Optimalisasi Agen Pegadaian sebagai Akuisitor Mikro', impact: 'Sedang', detail: 'Pemanfaatan agen aktif di desa-desa penyangga untuk memperluas jangkauan survei awal dan referral.' }
  ],
  tantangan: [
    { id: 1, title: 'Persaingan Suku Bunga KUR Bank & Fintech Cepat Cair', severity: 'Tinggi', detail: 'Kompetitor menawarkan proses singkat dan margin rendah pada segmen pedagang menengah.' },
    { id: 2, title: 'Fluktuasi Arus Kas Usaha Musiman (Pertanian & Perdagangan)', severity: 'Sedang', detail: 'Risiko keterlambatan angsuran (bucket 1–30 hari) saat harga komoditas turun atau musim sepi.' },
    { id: 3, title: 'Kualitas Analisis 5C & Verifikasi OTS di Lapangan', severity: 'Tinggi', detail: 'Ketidakakuratan taksiran omzet usaha atau agunan BPKB berpotensi memicu NPL dini (FPD).' },
    { id: 4, title: 'Beban Administrasi AO/RM Mengurangi Waktu Akuisisi', severity: 'Sedang', detail: 'Waktu prospek lapangan tergerus proses pemberkasan manual bila alur kerja tidak terstandar.' }
  ],
  kebijakan: [
    { id: 1, code: 'SOP-5C', title: 'Wajib OTS Geotagging & Cross-Check Lingkungan Usaha', status: 'Wajib', detail: 'Setiap pengajuan Kredit Angsuran wajib foto lokasi usaha berkoordinat GPS dan konfirmasi tetangga/pemasok.' },
    { id: 2, code: 'LTV-AGUNAN', title: 'Batas Pembiayaan Maksimal Sesuai Taksiran Agunan & RPC', status: 'Wajib', detail: 'Plafon tidak hanya berbasis nilai BPKB/SHM, tetapi mengacu ketat pada Repayment Capacity (maks. 40% laba bersih).' },
    { id: 3, code: 'SLA-CAIR', title: 'Komitmen SLA Proses Kredit Angsuran Maksimal 2 Hari Kerja', status: 'Prioritas', detail: 'Mempercepat keputusan komite kredit agar unggul menghadapi kompetitor pembiayaan mikro.' },
    { id: 4, code: 'EWS-NPL', title: 'Early Warning System H-3 Jatuh Tempo & Penanganan Bucket 1', status: 'Wajib', detail: 'Pengingat proaktif WhatsApp/telepon H-3 dan kunjungan persuasif bila menunggak >7 hari.' }
  ],
  plans: [
    { id: 1, horizon: 'Bulanan', period: 'Bulan 1–3', title: 'Grebek Pasar & Mapping Klaster 6 Kecamatan Prioritas', pic: 'Tim RM/AO Mikro', target: '+180 NOA / Bulan', progress: 72 },
    { id: 2, horizon: 'Bulanan', period: 'Rutin Mingguan', title: 'Blitz Collection Bucket 1–30 & Reminder EWS H-3', pic: 'AO & Collection', target: 'NPL ≤ 2.0%', progress: 80 },
    { id: 3, horizon: 'Triwulanan', period: 'Q1–Q2', title: 'Program Cross-Selling 500 Nasabah KCA Produktif ke Kreasi', pic: 'Leader Unit & CS', target: 'OSL +Rp 6,5 M', progress: 58 },
    { id: 4, horizon: 'Triwulanan', period: 'Q2–Q3', title: 'Aktivasi 60 Agen Pegadaian Berbasis Klaster Desa/Pasar', pic: 'Tim Kemitraan Mikro', target: '25% Pipeline Agen', progress: 45 },
    { id: 5, horizon: 'Tahunan', period: 'FY 2026–2027', title: 'Dominasi Portofolio Kredit Angsuran Klaster Agribisnis & Perdagangan Koridor Banyumas–Brebes–Cilacap', pic: 'Seluruh Tim Mikro', target: 'OSL Rp 85 M & NPL < 2.2%', progress: 64 }
  ],
  ideas: [
    { id: 1, title: 'Paket "Kreasi Cepat Pasar" (SLA 24 Jam untuk Nasabah Repeat Order)', impact: 9, effort: 4, status: 'Siap Eksekusi', desc: 'Jalur fast-track top-up bagi nasabah kolektibilitas Lancar (Kol-1) selama minimal 6 bulan.' },
    { id: 2, title: 'Bundling Kredit Angsuran + Tabungan Emas Otomatis (Dana Cadangan Angsuran)', impact: 8, effort: 3, status: 'Pilot', desc: 'Menyisihkan sebagian kecil pencairan/setoran rutin ke Tabungan Emas sebagai penyangga likuiditas & pengerek FBI.' },
    { id: 3, title: 'Klinik Keuangan UMKM & Pendampingan Pembukuan Sederhana di Pasar', impact: 8, effort: 5, status: 'Konsep', desc: 'Edukasi pencatatan arus kas harian bagi pedagang kecil agar lebih bankable sekaligus meningkatkan loyalitas.' },
    { id: 4, title: 'Peta Panas (Heatmap) Prospek Klaster Gula Semut Cilongok & Grosir Bumiayu', impact: 9, effort: 4, status: 'Siap Eksekusi', desc: 'Membagi wilayah kanvasing AO berdasarkan klaster unggulan agar produktivitas RM meningkat signifikan.' }
  ],
  customers: [
    { id: 1, name: 'H. Slamet Riyadi', business: 'Grosir Sembako & Bawang', region: 'Bumiayu (Brebes)', product: 'Kreasi Reguler', plafon: 120, c1: 9, c2: 8, c3: 8, c4: 9, c5: 8, note: 'Omzet stabil di Pasar Induk Bumiayu, agunan BPKB Pick-Up & SHM.' },
    { id: 2, name: 'Siti Aminah', business: 'Pengepul Gula Semut Organik', region: 'Cilongok (Banyumas)', product: 'KUR Syariah', plafon: 45, c1: 9, c2: 8, c3: 7, c4: 7, c5: 9, note: 'Pembeli tetap eksportir Purwokerto, arus kas mingguan sangat lancar.' },
    { id: 3, name: 'Budi Santoso', business: 'Bengkel Truk & Onderdil', region: 'Wangon (Banyumas)', product: 'Kreasi Reguler', plafon: 85, c1: 8, c2: 7, c3: 7, c4: 8, c5: 7, note: 'Lokasi strategis persimpangan jalur selatan, perlu monitoring piutang bengkel.' },
    { id: 4, name: 'Darsono', business: 'Penggilingan Padi & Beras', region: 'Jatilawang (Banyumas)', product: 'Kreasi Reguler', plafon: 150, c1: 8, c2: 7, c3: 8, c4: 9, c5: 6, note: 'Musiman panen; disarankan skema angsuran disesuaikan siklus stok gabah.' },
    { id: 5, name: 'Wahyuni', business: 'Warung Makan Kawasan Industri', region: 'Ajibarang (Banyumas)', product: 'Kreasi Ultra Mikro', plafon: 20, c1: 8, c2: 8, c3: 6, c4: 7, c5: 8, note: 'Pelanggan tetap pekerja pabrik & angkutan, potensi bundling Tabungan Emas.' },
    { id: 6, name: 'Hendra Wijaya', business: 'Toko Material & Besi', region: 'Sampang (Cilacap)', product: 'Kreasi Reguler', plafon: 110, c1: 7, c2: 6, c3: 7, c4: 8, c5: 6, note: 'Perputaran stok proyek melambat 1 bulan terakhir; perlu review RPC ketat.' }
  ],
  playbook: [
    { id: 'pb1', title: 'Grebek Pasar Klaster 6 Kecamatan (Selasa & Jumat)', owner: 'Tim AO/RM Mikro', kpiLink: 'NOA & Disbursement', detail: 'Kanvasing terfokus ke pedagang pasar & klaster unggulan (Bumiayu, Ajibarang, Cilongok, Wangon, Jatilawang, Sampang) dengan target minimal 15 prospek tervalidasi/AO/minggu.', done: true },
    { id: 'pb2', title: 'Konversi Database Nasabah KCA Produktif via Cross-Selling & SenyuM', owner: 'CS, Penaksir & RM', kpiLink: 'OSL & FBI', detail: 'Saring nasabah gadai berulang yang memiliki usaha mikro, tawarkan top-up ke Kreasi/KUR Syariah dengan proses fast-track 24–48 jam.', done: true },
    { id: 'pb3', title: 'Disiplin EWS H-3 & Blitz Collection Bucket 1–30 Hari', owner: 'RM & Tim Collection', kpiLink: 'NPL ≤ 2.5%', detail: 'Kirim pengingat terjadwal H-3 jatuh tempo, lakukan kunjungan tatap muka untuk tunggakan >7 hari, dan tawarkan restrukturisasi dini bagi nasabah beritikad baik.', done: false },
    { id: 'pb4', title: 'Standarisasi OTS Geotagging & Uji RPC Ketat (Maks. 40% Laba)', owner: 'AO & Komite Kredit', kpiLink: 'Kualitas Portofolio', detail: 'Verifikasi arus kas harian langsung di lokasi usaha, cek pemasok/tetangga usaha, dan pastikan agunan BPKB/SHM bersih secara legalitas.', done: true },
    { id: 'pb5', title: 'Fast-Track Top-Up Nasabah Kol-1 + Bundling Tabungan Emas', owner: 'Tim Mikro & Agen', kpiLink: 'Retensi & FBI', detail: 'Berikan penawaran suplesi sebelum lunas kepada nasabah lancar >6 bulan disertai aktivasi Tabungan Emas sebagai dana cadangan angsuran.', done: false },
    { id: 'pb6', title: 'Morning Briefing 15 Menit & Evaluasi Pipeline Harian Tim Mikro', owner: 'Pimpinan Unit Mikro', kpiLink: 'Produktivitas RM', detail: 'Review harian rasio konversi prospek-ke-cair, kendala SLA berkas, serta daftar jatuh tempo harian agar tidak ada bottleneck.', done: false }
  ],
  evalLogs: [
    { id: 1, date: '2026-12-15', topic: 'Review Pencapaian OSL & Kolektibilitas Q4', finding: 'Pencapaian OSL di 89.9% target; klaster Cilongok & Bumiayu tumbuh tercepat, namun bucket 1 sektor material perlu pengawalan ketat.', action: 'Terapkan EWS H-3 harian & fokus top-up nasabah Kol-1.' },
    { id: 2, date: '2026-12-08', topic: 'Evaluasi SLA Pencairan & Produktivitas AO', finding: 'Rata-rata SLA masih 2.6 hari karena antrean verifikasi dokumen agunan.', action: 'Standarisasi checklist berkas awal oleh AO sebelum input sistem.' }
  ],
  regions: [
    // Bumiayu - Brebes
    { id: 1, kec: 'Bumiayu', kab: 'Kab. Brebes', scale: 'Besar', sector: 'Perdagangan & Agribisnis', name: 'Distributor Hasil Bumi, Bawang Merah & Sayuran Dataran Tinggi', potential: 4.8, product: 'Kreasi Reguler / Multiguna', note: 'Simpul distribusi utama Brebes selatan menuju jalur tengah & Pantura; kebutuhan modal kerja cepat tinggi.' },
    { id: 2, kec: 'Bumiayu', kab: 'Kab. Brebes', scale: 'Besar', sector: 'Transportasi & Logistik', name: 'Perusahaan Otobus, Ekspedisi & Grosir Material Bangunan', potential: 3.9, product: 'Kreasi Reguler (Agunan BPKB/SHM)', note: 'Arus kas kuat sepanjang jalur utama Tegal–Purwokerto.' },
    { id: 3, kec: 'Bumiayu', kab: 'Kab. Brebes', scale: 'Menengah', sector: 'Otomotif & Ritel', name: 'Showroom Motor Bekas, Konveksi Busana Muslim & Klinik/Apotek', potential: 2.6, product: 'Kreasi Reguler', note: 'Perputaran tinggi menjelang musim ramai & hari besar.' },
    { id: 4, kec: 'Bumiayu', kab: 'Kab. Brebes', scale: 'Kecil/Mikro', sector: 'Pasar & UMKM', name: 'Pedagang Pasar Induk Bumiayu, Warung Sembako & UMKM Kuliner', potential: 2.2, product: 'KUR Syariah / Kreasi Ultra Mikro', note: 'Basis NOA terbesar; sangat cocok untuk skema grebek pasar & Tabungan Emas.' },

    // Ajibarang - Banyumas
    { id: 5, kec: 'Ajibarang', kab: 'Kab. Banyumas', scale: 'Besar', sector: 'Industri & Logistik', name: 'Vendor Pendukung Industri Semen, Angkutan Berat & Distributor Besi', potential: 5.2, product: 'Kreasi Reguler / Bisnis', note: 'Koridor industri Ajibarang menciptakan ekosistem subkontraktor dan angkutan material yang besar.' },
    { id: 6, kec: 'Ajibarang', kab: 'Kab. Banyumas', scale: 'Menengah', sector: 'Perdagangan & Jasa', name: 'Grosir Sembako Pasar Ajibarang, Rumah Makan Lintas & Toko Elektronik', potential: 2.9, product: 'Kreasi Reguler', note: 'Titik transit padat arus kendaraan Purwokerto–Brebes–Cilacap.' },
    { id: 7, kec: 'Ajibarang', kab: 'Kab. Banyumas', scale: 'Kecil/Mikro', sector: 'Kuliner & Mikro', name: 'Warung Pekerja Industri, Konter Pulsa/Agen & Pedagang Pasar Harian', potential: 2.1, product: 'KUR Syariah / Kreasi Ultra Mikro', note: 'Arus kas harian stabil mengikuti jam kerja kawasan industri & terminal.' },

    // Cilongok - Banyumas
    { id: 8, kec: 'Cilongok', kab: 'Kab. Banyumas', scale: 'Besar', sector: 'Agribisnis Ekspor', name: 'Pengepul & Supplier Besar Gula Kelapa Organik (Gula Semut) & Beras', potential: 4.5, product: 'Kreasi Reguler', note: 'Cilongok merupakan sentra utama gula kelapa/gula semut Banyumas dengan permintaan ekspor berkelanjutan.' },
    { id: 9, kec: 'Cilongok', kab: 'Kab. Banyumas', scale: 'Menengah', sector: 'Peternakan & Olahan', name: 'Sentra Tahu/Tempe, Toko Saprotan, Peternakan Sapi Perah & Wisata Alam', potential: 2.7, product: 'Kreasi Reguler / KUR Syariah', note: 'Ekonomi lokal tumbuh di sekitar koridor agro & wisata lereng Slamet.' },
    { id: 10, kec: 'Cilongok', kab: 'Kab. Banyumas', scale: 'Kecil/Mikro', sector: 'UMKM Pengrajin', name: 'Perajin Gula Merah/Semut Rumahan, UMKM Kripik Tempe & Pedagang Pasar', potential: 2.4, product: 'Kreasi Ultra Mikro / KUR Syariah', note: 'Jumlah pelaku mikro sangat padat; ideal diakuisisi lewat pendekatan kelompok & agen desa.' },

    // Wangon - Banyumas
    { id: 11, kec: 'Wangon', kab: 'Kab. Banyumas', scale: 'Besar', sector: 'Distribusi & Logistik', name: 'Distributor Grosir Sembako Simpul Selatan, Ekspedisi & Perdagangan Kayu', potential: 4.6, product: 'Kreasi Reguler', note: 'Persimpangan strategis jalur nasional selatan Jawa (Bandung–Yogyakarta–Purwokerto).' },
    { id: 12, kec: 'Wangon', kab: 'Kab. Banyumas', scale: 'Menengah', sector: 'Otomotif & Konstruksi', name: 'Bengkel Truk/Onderdil Kendaraan Niaga, Toko Bangunan & Penginapan', potential: 2.8, product: 'Kreasi Reguler', note: 'Tulang punggung layanan kendaraan niaga lintas provinsi.' },
    { id: 13, kec: 'Wangon', kab: 'Kab. Banyumas', scale: 'Kecil/Mikro', sector: 'Pasar & Kuliner', name: 'Pedagang Pasar Wangon, Kuliner Malam Persimpangan & Servis Motor', potential: 1.9, product: 'KUR Syariah / Kreasi Ultra Mikro', note: 'Transaksi cepat harian; cocok untuk plafon mikro beragunan BPKB motor.' },

    // Jatilawang - Banyumas
    { id: 14, kec: 'Jatilawang', kab: 'Kab. Banyumas', scale: 'Besar', sector: 'Pertanian & Peternakan', name: 'Penggilingan Padi Modern, Distributor Beras & Peternakan Unggas Kemitraan', potential: 4.1, product: 'Kreasi Reguler', note: 'Lumbung pangan Banyumas selatan dengan perputaran gabah & hasil kayu sengon besar.' },
    { id: 15, kec: 'Jatilawang', kab: 'Kab. Banyumas', scale: 'Menengah', sector: 'Material & Jasa', name: 'Sentra Bata/Genteng, Bengkel Las, Toko Pupuk/Saprotan & Katering Hajatan', potential: 2.4, product: 'Kreasi Reguler / KUR Syariah', note: 'Perlu penyesuaian struktur angsuran bagi usaha yang mengikuti musim tanam/panen.' },
    { id: 16, kec: 'Jatilawang', kab: 'Kab. Banyumas', scale: 'Kecil/Mikro', sector: 'Mikro Desa & Pasar', name: 'Pedagang Pasar Jatilawang, Warung Kelontong & UMKM Olahan Singkong/Pisang', potential: 1.8, product: 'Kreasi Ultra Mikro / KUR Syariah', note: 'Potensi cross-selling tinggi dengan nasabah gadai lokal.' },

    // Sampang - Cilacap
    { id: 17, kec: 'Sampang', kab: 'Kab. Cilacap', scale: 'Besar', sector: 'Distribusi & Material', name: 'Distributor Consumer Goods, Penggilingan Padi Besar & Toko Bangunan Koridor Selatan', potential: 4.3, product: 'Kreasi Reguler', note: 'Titik hub perdagangan strategis Cilacap utara–timur menuju Kroya, Maos, dan Banyumas.' },
    { id: 18, kec: 'Sampang', kab: 'Kab. Cilacap', scale: 'Menengah', sector: 'Perikanan & Otomotif', name: 'Budidaya Perikanan Air Tawar, Bengkel Niaga, Rumah Makan & Toko Busana Pasar Sampang', potential: 2.5, product: 'Kreasi Reguler / KUR Syariah', note: 'Aktivitas ritel dan jasa sangat hidup di sepanjang jalan nasional Sampang.' },
    { id: 19, kec: 'Sampang', kab: 'Kab. Cilacap', scale: 'Kecil/Mikro', sector: 'Pasar & Ritel Mikro', name: 'Pedagang Pasar Sampang, Konter HP, Minuman Kekinian & Bengkel Motor Mikro', potential: 2.0, product: 'KUR Syariah / Kreasi Ultra Mikro', note: 'Target ideal ekspansi NOA baru dan bundling Tabungan Emas.' }
  ]
};

let state = loadState();
let orbitRunning = true;
let activeModal = null;
let chartInstances = [];
let regionFilter = { kec: 'Semua', scale: 'Semua', q: '' };
let planFilter = 'Semua';

function loadState() {
  try {
    const raw = localStorage.getItem(STORAGE_KEY);
    if (!raw) return structuredClone(DEFAULT_STATE);
    const parsed = JSON.parse(raw);
    return { ...structuredClone(DEFAULT_STATE), ...parsed };
  } catch {
    return structuredClone(DEFAULT_STATE);
  }
}

function saveState() {
  localStorage.setItem(STORAGE_KEY, JSON.stringify(state));
  updateTelemetry();
}

function showToast(msg) {
  const el = document.getElementById('toast');
  el.textContent = msg;
  el.classList.add('show');
  clearTimeout(el._t);
  el._t = setTimeout(() => el.classList.remove('show'), 2600);
}

/* ==================== STARFIELD HD ==================== */
function initStarfield() {
  const c = document.getElementById('starfield');
  const ctx = c.getContext('2d');
  let w, h, stars = [];
  function resize() {
    w = c.width = window.innerWidth;
    h = c.height = window.innerHeight;
    stars = Array.from({ length: 170 }, () => ({
      x: Math.random() * w,
      y: Math.random() * h,
      r: Math.random() * 1.6 + 0.3,
      a: Math.random() * 0.7 + 0.2,
      s: Math.random() * 0.015 + 0.004
    }));
  }
  resize();
  window.addEventListener('resize', resize);
  (function draw() {
    ctx.clearRect(0, 0, w, h);
    for (const st of stars) {
      st.a += st.s;
      const alpha = 0.25 + Math.abs(Math.sin(st.a)) * 0.75;
      ctx.fillStyle = `rgba(226, 232, 240, ${alpha.toFixed(2)})`;
      ctx.beginPath();
      ctx.arc(st.x, st.y, st.r, 0, Math.PI * 2);
      ctx.fill();
    }
    requestAnimationFrame(draw);
  })();
}

/* ==================== SOLAR SYSTEM ENGINE ==================== */
function initSolarSystem() {
  const svg = document.getElementById('orbit-lines');
  const layer = document.getElementById('planetsLayer');
  const dock = document.getElementById('orbitalDock');
  svg.innerHTML = '';
  layer.innerHTML = '';
  dock.innerHTML = `<button class="dock-btn active" onclick="openModule('brain')">☀ Pusat Pemikiran</button>`;

  PLANETS.forEach((p, idx) => {
    // Orbit SVG circle
    const circle = document.createElementNS('http://www.w3.org/2000/svg', 'circle');
    circle.setAttribute('cx', 400);
    circle.setAttribute('cy', 400);
    circle.setAttribute('r', p.radius);
    circle.setAttribute('fill', 'none');
    circle.setAttribute('stroke', p.id === 'evaluasi' ? 'rgba(245,158,11,0.34)' : p.id === 'wilayah' ? 'rgba(20,184,166,0.34)' : 'rgba(148,163,184,0.16)');
    circle.setAttribute('stroke-width', p.id === 'evaluasi' || p.id === 'wilayah' ? '1.5' : '1');
    circle.setAttribute('stroke-dasharray', idx % 2 === 0 ? '4 6' : 'none');
    svg.appendChild(circle);

    // Connector ray (dynamic)
    const ray = document.createElementNS('http://www.w3.org/2000/svg', 'line');
    ray.setAttribute('id', `ray-${p.id}`);
    ray.setAttribute('x1', 400);
    ray.setAttribute('y1', 400);
    ray.setAttribute('stroke', p.color);
    ray.setAttribute('stroke-opacity', '0.22');
    ray.setAttribute('stroke-width', '1.2');
    svg.appendChild(ray);

    // Planet DOM node
    const node = document.createElement('div');
    node.className = 'planet-node' + (p.ring === 'gold' ? ' has-gold-ring' : p.ring === 'radar' ? ' has-radar' : '');
    node.id = `planet-${p.id}`;
    node.innerHTML = `
      <div class="planet-sphere" style="background:${p.grad}; box-shadow: 0 0 22px ${p.color}77;">
        <span>${p.icon}</span>
      </div>
      <div class="planet-label">${p.name}</div>
    `;
    node.onclick = () => openModule(p.id);
    node.onmouseenter = (e) => showTooltip(e, p.id);
    node.onmouseleave = hideTooltip;
    layer.appendChild(node);

    // Dock button
    const btn = document.createElement('button');
    btn.className = 'dock-btn' + (p.id === 'evaluasi' ? ' gold-accent' : '');
    btn.innerHTML = `${p.icon} ${p.name}`;
    btn.onclick = () => openModule(p.id);
    dock.appendChild(btn);
  });

  let last = performance.now();
  function tick(now) {
    const dt = (now - last) / 1000;
    last = now;
    const container = document.getElementById('solarSystem');
    const size = container.clientWidth || 760;
    const scale = size / 800;

    PLANETS.forEach(p => {
      if (orbitRunning) p.angle += p.speed * dt;
      const x = 400 + Math.cos(p.angle) * p.radius;
      const y = 400 + Math.sin(p.angle) * p.radius;
      const el = document.getElementById(`planet-${p.id}`);
      if (el) {
        el.style.left = `${x * scale}px`;
        el.style.top = `${y * scale}px`;
      }
      const ray = document.getElementById(`ray-${p.id}`);
      if (ray) {
        ray.setAttribute('x2', x.toFixed(1));
        ray.setAttribute('y2', y.toFixed(1));
      }
    });
    requestAnimationFrame(tick);
  }
  requestAnimationFrame(tick);
}

function toggleOrbit() {
  orbitRunning = !orbitRunning;
  document.getElementById('btnToggleOrbit').textContent = orbitRunning ? '⏸ Pause Orbit' : '▶ Play Orbit';
}

function showTooltip(e, id) {
  const hud = document.getElementById('tooltipHud');
  const title = document.getElementById('ttTitle');
  const desc = document.getElementById('ttDesc');
  if (id === 'brain') {
    const intel = computeDecisionIntelligence();
    title.textContent = `☀ Pusat Pemikiran (${intel.confidence}% Keyakinan)`;
    desc.textContent = `Postur: ${intel.posture}. Sintesis mendalam dari 9 konektivitas aktif & Playbook Tim Mikro.`;
  } else {
    const p = PLANETS.find(x => x.id === id);
    title.textContent = `${p.icon} ${p.name}`;
    desc.textContent = p.desc;
  }
  hud.style.left = Math.min(window.innerWidth - 280, e.clientX + 16) + 'px';
  hud.style.top = Math.min(window.innerHeight - 110, e.clientY + 14) + 'px';
  hud.classList.add('show');
}
function hideTooltip() {
  document.getElementById('tooltipHud').classList.remove('show');
}

/* ==================== DECISION INTELLIGENCE ENGINE ==================== */
function calcCustomerScore(c) {
  return +((Number(c.c1) + Number(c.c2) + Number(c.c3) + Number(c.c4) + Number(c.c5)) / 5 * 10).toFixed(1);
}

function computeDecisionIntelligence() {
  const k = state.kpi;
  const oslPct = (k.oslActual / Math.max(k.oslTarget, 0.1)) * 100;
  const disbPct = (k.disbActual / Math.max(k.disbTarget, 0.1)) * 100;
  const noaPct = (k.noaActual / Math.max(k.noaTarget, 1)) * 100;
  const fbiPct = (k.fbiActual / Math.max(k.fbiTarget, 0.1)) * 100;
  const rmPct = (k.rmProdActual / Math.max(k.rmProdTarget, 0.1)) * 100;
  const nplGap = k.nplActual - k.nplLimit;

  const avg5C = state.customers.length
    ? state.customers.reduce((s, c) => s + calcCustomerScore(c), 0) / state.customers.length
    : 75;
  const riskyCustomers = state.customers.filter(c => calcCustomerScore(c) < 72).length;

  const totalRegionPotential = state.regions.reduce((s, r) => s + Number(r.potential || 0), 0);
  const regionByKec = {};
  state.regions.forEach(r => {
    regionByKec[r.kec] = (regionByKec[r.kec] || 0) + Number(r.potential || 0);
  });
  const topRegions = Object.entries(regionByKec).sort((a, b) => b[1] - a[1]);

  const pbDone = state.playbook.filter(p => p.done).length;
  const pbPct = Math.round((pbDone / Math.max(state.playbook.length, 1)) * 100);
  const avgPlan = state.plans.length
    ? Math.round(state.plans.reduce((s, p) => s + Number(p.progress), 0) / state.plans.length)
    : 0;

  let posture = 'Ekspansi Terukur';
  let postureBadge = 'b-green';
  if (k.nplActual > k.nplLimit) {
    posture = 'Defensif & Penyelamatan Kualitas';
    postureBadge = 'b-rose';
  } else if (oslPct < 82 || disbPct < 82) {
    posture = 'Akselerasi Akuisisi Klaster';
    postureBadge = 'b-gold';
  } else if (oslPct >= 95 && k.nplActual <= k.nplLimit * 0.85) {
    posture = 'Dominasi & Scale-Up Agresif';
    postureBadge = 'b-cyan';
  }

  // Confidence score weighted across all 9 nodes
  const dataCompleteness =
    (state.peluang.length >= 3 ? 12 : 7) +
    (state.tantangan.length >= 3 ? 11 : 6) +
    (state.kebijakan.length >= 3 ? 12 : 7) +
    (state.plans.length >= 3 ? 11 : 6) +
    (state.ideas.length >= 2 ? 10 : 5) +
    (state.customers.length >= 4 ? 12 : 7) +
    (state.regions.length >= 12 ? 14 : 8) +
    (state.evalLogs.length >= 1 ? 8 : 4);
  const healthBonus = Math.min(10, Math.round((avg5C / 100) * 6 + (pbPct / 100) * 4));
  const confidence = Math.min(98, Math.max(68, dataCompleteness + healthBonus));

  const decisions = [
    {
      priority: k.nplActual > k.nplLimit ? 'PRIORITAS #1 (DARURAT)' : 'PRIORITAS #1 (UTAMA)',
      badge: k.nplActual > k.nplLimit ? 'b-rose' : 'b-green',
      title: k.nplActual > k.nplLimit
        ? 'Terapkan Rem Kualitas Kredit, Blitz Collection Bucket 1–30 & Audit RPC Ketat'
        : `Akselerasi Ekspansi Kredit Angsuran Berbasis Klaster Unggulan (${topRegions.slice(0,3).map(x=>x[0]).join(', ')})`,
      confidence: Math.min(97, confidence),
      summary: k.nplActual > k.nplLimit
        ? `NPL saat ini (${k.nplActual}%) melampaui ambang kebijakan (${k.nplLimit}%). Pusat Pemikiran merekomendasikan pengalihan 60% fokus Tim Mikro ke penyelamatan kolektibilitas dan pengetatan verifikasi 5C sebelum melakukan ekspansi baru.`
        : `Gap OSL sebesar Rp ${(k.oslTarget - k.oslActual).toFixed(1)} M dapat ditutup dengan menggarap potensi klaster Rp ${totalRegionPotential.toFixed(1)} M di 6 kecamatan sambil menjaga NPL tetap terkendali (${k.nplActual}% vs batas ${k.nplLimit}%).`,
      connections: [
        { node: 'Target KPI', text: `OSL ${oslPct.toFixed(1)}% (Rp ${k.oslActual}M / Rp ${k.oslTarget}M), Disbursement ${disbPct.toFixed(1)}%, NPL ${k.nplActual}%.` },
        { node: 'Data Usaha Wilayah', text: `Potensi terbesar di ${topRegions[0]?.[0] || '-'} (Rp ${topRegions[0]?.[1]?.toFixed(1) || 0}M) & ${topRegions[1]?.[0] || '-'} (Rp ${topRegions[1]?.[1]?.toFixed(1) || 0}M) pada klaster grosir, gula semut, & pendukung industri.` },
        { node: 'Analisis Nasabah 5C', text: `Rata-rata skor 5C portofolio ${avg5C.toFixed(1)}/100 dengan ${riskyCustomers} nasabah perlu pengawalan intensif.` },
        { node: 'Kebijakan & Risiko', text: `Wajib OTS Geotagging, RPC maks. 40% laba bersih, dan SLA pencairan ≤ 2 hari untuk menang dari kompetitor.` }
      ],
      actionSteps: [
        `Bagi zona kanvasing AO per klaster: ${topRegions.slice(0,3).map(x=>x[0]).join(', ')} (Skala Besar–Menengah untuk Kreasi) & pasar rakyat (Skala Mikro untuk KUR Syariah/Ultra Mikro).`,
        'Jalankan EWS H-3 jatuh tempo setiap pagi pada Morning Briefing Tim Mikro.',
        'Lakukan suplesi cepat (Fast-Track Top-Up) bagi nasabah Kol-1 eksisting untuk mengejar OSL tanpa risiko FPD.'
      ]
    },
    {
      priority: 'PRIORITAS #2 (PERTUMBUHAN & FBI)',
      badge: 'b-cyan',
      title: 'Konversi Massal Nasabah KCA Loyal + Bundling Tabungan Emas Otomatis',
      confidence: Math.min(95, confidence - 2),
      summary: `Mengejar target NOA (${noaPct.toFixed(1)}%) dan Fee Based Income (${fbiPct.toFixed(1)}%) melalui basis nasabah gadai eksisting serta referral Ekosistem Ultra Mikro (SenyuM) yang jauh lebih murah biaya akuisisinya.`,
      connections: [
        { node: 'Peluang & Ide Baru', text: `Menggabungkan ${state.peluang.length} peluang strategis dengan ide bundling Tabungan Emas sebagai dana cadangan angsuran.` },
        { node: 'Perencanaan', text: `Rata-rata progres rencana kerja saat ini ${avgPlan}%; perlu percepatan target Triwulanan cross-sell KCA.` },
        { node: 'Tantangan', text: `Mengatasi persaingan bunga KUR bank dengan keunggulan kecepatan proses, kedekatan layanan, dan fleksibilitas agunan.` },
        { node: 'Evaluasi Kinerja', text: `Produktivitas RM saat ini Rp ${k.rmProdActual}M / Rp ${k.rmProdTarget}M (${rmPct.toFixed(1)}%); perlu dorongan konversi pipeline.` }
      ],
      actionSteps: [
        'Tarik daftar 200 nasabah KCA berulang dengan usaha aktif di area operasional setiap awal bulan.',
        'Integrasikan penawaran Tabungan Emas pada setiap akad pencairan Kreasi & KUR Syariah.',
        'Aktifkan skema insentif referral bagi Agen Pegadaian di desa penyangga Cilongok, Jatilawang, dan Sampang.'
      ]
    },
    {
      priority: 'PRIORITAS #3 (MITIGASI SEKTOR MUSIMAN)',
      badge: 'b-gold',
      title: 'Penyesuaian Struktur Pembayaran & Early Warning Sektor Pertanian/Material',
      confidence: Math.min(93, confidence - 4),
      summary: `Beberapa pelaku usaha di Jatilawang, Bumiayu, dan Sampang memiliki siklus arus kas musiman (panen & proyek konstruksi). Perlu kalibrasi plafon berbasis RPC konservatif dan monitoring H-7.`,
      connections: [
        { node: 'Data Usaha Wilayah', text: `Klaster penggilingan padi (Jatilawang), bawang/sayur (Bumiayu), dan material bangunan (Sampang/Wangon) sensitif terhadap siklus pasar.` },
        { node: 'Analisis Nasabah', text: `Nasabah dengan skor Condition/Capacity ≤ 7 wajib uji stres arus kas (-20% omzet).` },
        { node: 'Kebijakan Perusahaan', text: `Kepatuhan LTV & verifikasi pemasok/pembeli mencegah lonjakan NPL pada bulan paceklik.` },
        { node: 'Eksekusi Playbook', text: `Progres eksekusi lapangan Tim Mikro saat ini ${pbPct}% (${pbDone}/${state.playbook.length} aksi aktif).` }
      ],
      actionSteps: [
        'Terapkan simulasi penurunan omzet 20% saat komite kredit untuk usaha musiman.',
        'Jadwalkan kunjungan pembinaan (OTS berkala) H-14 sebelum periode sepi komoditas.',
        'Arahkan surplus panen nasabah masuk ke saldo Tabungan Emas sebagai buffer cicilan.'
      ]
    }
  ];

  return {
    oslPct, disbPct, noaPct, fbiPct, rmPct, nplGap, avg5C, riskyCustomers,
    totalRegionPotential, topRegions, pbDone, pbPct, avgPlan,
    posture, postureBadge, confidence, decisions
  };
}

function updateTelemetry() {
  const intel = computeDecisionIntelligence();
  const k = state.kpi;
  document.getElementById('hudConfidence').textContent = intel.confidence + '%';
  document.getElementById('sunScore').textContent = intel.confidence + '%';
  document.getElementById('hudPosture').textContent = intel.posture;
  document.getElementById('hudNpl').textContent = k.nplActual + '%';
  document.getElementById('hudNpl').style.color = k.nplActual > k.nplLimit ? '#fb7185' : '#34d399';

  document.getElementById('sideConfidence').textContent = intel.confidence + '%';
  document.getElementById('sideKpiBadge').textContent = intel.posture.split(' ')[0];
  document.getElementById('sideKpiBadge').className = 'badge ' + intel.postureBadge;

  document.getElementById('sideKpiList').innerHTML = `
    <div class="kpi-mini-row"><span>OSL Mikro</span><strong class="mono">Rp ${k.oslActual}M / ${k.oslTarget}M</strong></div>
    <div class="kpi-mini-row"><span>Disbursement</span><strong class="mono">Rp ${k.disbActual}M (${intel.disbPct.toFixed(0)}%)</strong></div>
    <div class="kpi-mini-row"><span>NOA Aktif</span><strong class="mono">${k.noaActual} / ${k.noaTarget}</strong></div>
    <div class="kpi-mini-row"><span>NPL</span><strong class="mono" style="color:${k.nplActual > k.nplLimit ? '#fb7185' : '#34d399'}">${k.nplActual}% (Max ${k.nplLimit}%)</strong></div>
  `;

  document.getElementById('sideRegionList').innerHTML = intel.topRegions.slice(0, 4).map(([kec, pot]) => `
    <div class="kpi-mini-row"><span>${kec}</span><strong class="mono" style="color:#22d3ee">Rp ${pot.toFixed(1)}M</strong></div>
  `).join('');

  document.getElementById('sideDecisionSummary').innerHTML = `
    <strong style="color:#34d399; display:block; margin-bottom:4px;">${intel.decisions[0].title}</strong>
    <span>${intel.decisions[0].summary.slice(0, 138)}...</span>
  `;

  document.getElementById('sidePlaybookPct').textContent = intel.pbPct + '%';
  document.getElementById('sidePlaybookBar').style.width = intel.pbPct + '%';
}

/* ==================== MODAL & MODULE RENDERERS ==================== */
function destroyCharts() {
  chartInstances.forEach(ch => { try { ch.destroy(); } catch {} });
  chartInstances = [];
}

function openModule(id) {
  activeModal = id;
  destroyCharts();
  const backdrop = document.getElementById('modalBackdrop');
  const icon = document.getElementById('modalIcon');
  const title = document.getElementById('modalTitle');
  const sub = document.getElementById('modalSubtitle');
  const body = document.getElementById('modalBody');

  if (id === 'brain') {
    icon.textContent = '☀';
    icon.style.background = 'linear-gradient(135deg, #f59e0b, #00a859)';
    title.textContent = 'Pusat Pemikiran (Decision Intelligence Hub)';
    sub.textContent = 'Sintesis keputusan strategis keyakinan tinggi dari 9 konektivitas bisnis mikro PT Pegadaian';
    body.innerHTML = renderBrain();
  } else {
    const p = PLANETS.find(x => x.id === id);
    icon.textContent = p.icon;
    icon.style.background = p.grad;
    title.textContent = p.name;
    sub.textContent = p.desc;

    if (id === 'kpi') body.innerHTML = renderKPI();
    if (id === 'peluang') body.innerHTML = renderListModule('peluang', 'Peluang Strategis Mikro', 'impact', ['Tinggi', 'Sedang', 'Rendah']);
    if (id === 'tantangan') body.innerHTML = renderListModule('tantangan', 'Tantangan & Risiko Lapangan', 'severity', ['Tinggi', 'Sedang', 'Rendah']);
    if (id === 'kebijakan') body.innerHTML = renderKebijakan();
    if (id === 'perencanaan') body.innerHTML = renderPlans();
    if (id === 'ide') body.innerHTML = renderIdeas();
    if (id === 'nasabah') body.innerHTML = renderCustomers();
    if (id === 'evaluasi') {
      body.innerHTML = renderEvaluasi();
      setTimeout(initEvalCharts, 40);
    }
    if (id === 'wilayah') {
      body.innerHTML = renderRegions();
      setTimeout(initRegionCharts, 40);
    }
  }
  backdrop.classList.add('open');
}

function closeModal() {
  destroyCharts();
  document.getElementById('modalBackdrop').classList.remove('open');
  activeModal = null;
}

/* 1. PUSAT PEMIKIRAN */
function renderBrain() {
  const intel = computeDecisionIntelligence();
  return `
    <div class="grid grid-4" style="margin-bottom:16px;">
      <div class="card">
        <div class="stat-sub">Skor Keyakinan Keputusan</div>
        <div class="stat-value" style="color:#34d399">${intel.confidence}%</div>
        <span class="badge b-green">Lintas 9 Konektivitas</span>
      </div>
      <div class="card">
        <div class="stat-sub">Postur Strategi Unit</div>
        <div class="stat-value" style="font-size:17px; line-height:1.3; margin:8px 0;">${intel.posture}</div>
        <span class="badge ${intel.postureBadge}">Auto-Calibrated</span>
      </div>
      <div class="card">
        <div class="stat-sub">Potensi Klaster 6 Wilayah</div>
        <div class="stat-value" style="color:#22d3ee">Rp ${intel.totalRegionPotential.toFixed(1)} M</div>
        <span class="badge b-cyan">${state.regions.length} Klaster Usaha</span>
      </div>
      <div class="card">
        <div class="stat-sub">Eksekusi Playbook Tim Mikro</div>
        <div class="stat-value" style="color:#fbbf24">${intel.pbPct}%</div>
        <div class="progress-track" style="margin-top:6px;"><div class="progress-fill" style="width:${intel.pbPct}%"></div></div>
      </div>
    </div>

    <div class="card" style="margin-bottom:16px;">
      <h3>🧠 Rekomendasi Keputusan Berkeyakinan Tinggi (Analisis Multi-Aspek) <span class="badge b-green">Real-Time Engine</span></h3>
      ${intel.decisions.map(d => `
        <div class="decision-card">
          <div style="display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:8px; margin-bottom:6px;">
            <span class="badge ${d.badge}">${d.priority}</span>
            <span class="badge b-cyan">Tingkat Keyakinan: ${d.confidence}%</span>
          </div>
          <h4 style="font-family:'Space Grotesk',sans-serif; font-size:16px; margin-bottom:6px;">${d.title}</h4>
          <p style="font-size:13px; color:#cbd5e1; line-height:1.55;">${d.summary}</p>
          <div class="conn-grid">
            ${d.connections.map(c => `<div class="conn-chip"><strong>🔗 ${c.node}</strong>${c.text}</div>`).join('')}
          </div>
          <div style="margin-top:12px; padding-top:10px; border-top:1px dashed rgba(148,163,184,0.2);">
            <div style="font-size:11px; text-transform:uppercase; color:#fbbf24; font-weight:700; margin-bottom:6px;">Langkah Strategis Konkret Tim Mikro:</div>
            <ul style="padding-left:18px; font-size:12.5px; color:#e2e8f0; line-height:1.6;">
              ${d.actionSteps.map(s => `<li>${s}</li>`).join('')}
            </ul>
          </div>
        </div>
      `).join('')}
    </div>

    <div class="card">
      <h3>⚡ Playbook Aksi Konkret Harian & Mingguan Tim Mikro <span class="badge b-gold">Tersinkron ke Evaluasi</span></h3>
      <p style="font-size:12px; color:var(--text-muted); margin-bottom:12px;">Centang progres eksekusi di lapangan untuk langsung memperbarui skor keyakinan Pusat Pemikiran & Radar Evaluasi Kinerja.</p>
      ${state.playbook.map((pb, i) => `
        <div class="playbook-item ${pb.done ? 'done' : ''}">
          <input type="checkbox" ${pb.done ? 'checked' : ''} onchange="togglePlaybook(${i})" />
          <div style="flex:1;">
            <div style="display:flex; justify-content:space-between; flex-wrap:wrap; gap:6px; margin-bottom:3px;">
              <strong style="font-size:13.5px;">${pb.title}</strong>
              <div style="display:flex; gap:6px;">
                <span class="badge b-blue">${pb.owner}</span>
                <span class="badge b-green">${pb.kpiLink}</span>
              </div>
            </div>
            <p style="font-size:12.5px; color:var(--text-muted); line-height:1.45;">${pb.detail}</p>
          </div>
        </div>
      `).join('')}
    </div>
  `;
}

function togglePlaybook(idx) {
  state.playbook[idx].done = !state.playbook[idx].done;
  saveState();
  openModule('brain');
  showToast('Progres Playbook Tim Mikro diperbarui & tersinkron ke Evaluasi!');
}

/* 2. TARGET KPI */
function renderKPI() {
  const k = state.kpi;
  const rows = [
    { key: 'osl', label: 'OSL Kredit Angsuran (Rp Miliar)', t: k.oslTarget, a: k.oslActual, unit: 'M' },
    { key: 'disb', label: 'Pencairan / Disbursement (Rp Miliar)', t: k.disbTarget, a: k.disbActual, unit: 'M' },
    { key: 'noa', label: 'NOA Aktif (Nasabah)', t: k.noaTarget, a: k.noaActual, unit: 'NOA' },
    { key: 'fbi', label: 'Fee Based Income (Rp Miliar)', t: k.fbiTarget, a: k.fbiActual, unit: 'M' },
    { key: 'rmProd', label: 'Produktivitas Rata-rata RM (Rp M/Bln)', t: k.rmProdTarget, a: k.rmProdActual, unit: 'M' }
  ];
  return `
    <div class="card" style="margin-bottom:14px;">
      <h3>🧪 Simulasi Skenario Cepat (Uji Respons Pusat Pemikiran)</h3>
      <div style="display:flex; gap:8px; flex-wrap:wrap;">
        <button class="btn" onclick="applyScenario('normal')">🟢 Kondisi Normal</button>
        <button class="btn btn-danger" onclick="applyScenario('npl')">🔴 Simulasi Tekanan NPL Tinggi (3.4%)</button>
        <button class="btn btn-gold" onclick="applyScenario('lagging')">🟠 Simulasi OSL Tertinggal (74%)</button>
        <button class="btn btn-primary" onclick="applyScenario('boom')">🚀 Simulasi Ekspansi Agresif (97%)</button>
      </div>
    </div>

    <div class="card" style="margin-bottom:14px;">
      <h3>🎯 Input Manual Target & Realisasi KPI Mikro</h3>
      <form onsubmit="saveKPI(event)">
        <div class="form-grid">
          <div class="field"><label>Target OSL (Rp M)</label><input type="number" step="0.1" id="k_oslT" value="${k.oslTarget}" required /></div>
          <div class="field"><label>Realisasi OSL (Rp M)</label><input type="number" step="0.1" id="k_oslA" value="${k.oslActual}" required /></div>
          <div class="field"><label>Target Pencairan (Rp M)</label><input type="number" step="0.1" id="k_disbT" value="${k.disbTarget}" required /></div>
          <div class="field"><label>Realisasi Pencairan (Rp M)</label><input type="number" step="0.1" id="k_disbA" value="${k.disbActual}" required /></div>
          <div class="field"><label>Target NOA</label><input type="number" id="k_noaT" value="${k.noaTarget}" required /></div>
          <div class="field"><label>Realisasi NOA</label><input type="number" id="k_noaA" value="${k.noaActual}" required /></div>
          <div class="field"><label>Batas Maks NPL (%)</label><input type="number" step="0.1" id="k_nplL" value="${k.nplLimit}" required /></div>
          <div class="field"><label>Realisasi NPL (%)</label><input type="number" step="0.1" id="k_nplA" value="${k.nplActual}" required /></div>
          <div class="field"><label>Target FBI (Rp M)</label><input type="number" step="0.05" id="k_fbiT" value="${k.fbiTarget}" required /></div>
          <div class="field"><label>Realisasi FBI (Rp M)</label><input type="number" step="0.05" id="k_fbiA" value="${k.fbiActual}" required /></div>
          <div class="field"><label>Target Prod. RM (Rp M)</label><input type="number" step="0.05" id="k_rmT" value="${k.rmProdTarget}" required /></div>
          <div class="field"><label>Realisasi Prod. RM (Rp M)</label><input type="number" step="0.05" id="k_rmA" value="${k.rmProdActual}" required /></div>
        </div>
        <button class="btn btn-primary" type="submit">💾 Simpan & Hitung Ulang Pusat Pemikiran</button>
      </form>
    </div>

    <div class="card">
      <h3>📊 Ringkasan Pencapaian KPI Saat Ini</h3>
      <div class="grid grid-2">
        ${rows.map(r => {
          const pct = Math.min(130, (r.a / Math.max(r.t, 0.01)) * 100);
          return `
            <div style="padding:10px; background:rgba(3,7,18,0.5); border:1px solid var(--border); border-radius:12px;">
              <div style="display:flex; justify-content:space-between; font-size:12.5px; margin-bottom:6px;">
                <span>${r.label}</span>
                <strong class="mono">${pct.toFixed(1)}%</strong>
              </div>
              <div class="progress-track"><div class="progress-fill" style="width:${Math.min(100, pct)}%"></div></div>
              <div style="font-size:11.5px; color:var(--text-muted); margin-top:5px;">Realisasi: <strong style="color:#fff">${r.a} ${r.unit}</strong> • Target: ${r.t} ${r.unit}</div>
            </div>
          `;
        }).join('')}
        <div style="padding:10px; background:rgba(3,7,18,0.5); border:1px solid ${k.nplActual > k.nplLimit ? 'rgba(244,63,94,0.6)' : 'var(--border)'}; border-radius:12px;">
          <div style="display:flex; justify-content:space-between; font-size:12.5px; margin-bottom:6px;">
            <span>Kualitas Kredit (NPL)</span>
            <span class="badge ${k.nplActual > k.nplLimit ? 'b-rose' : 'b-green'}">${k.nplActual > k.nplLimit ? 'Melampaui Batas' : 'Sehat'}</span>
          </div>
          <div class="mono" style="font-size:20px; font-weight:700; color:${k.nplActual > k.nplLimit ? '#fb7185' : '#34d399'}">${k.nplActual}% <span style="font-size:12px; color:var(--text-muted)">/ Batas ${k.nplLimit}%</span></div>
        </div>
      </div>
    </div>
  `;
}

function saveKPI(e) {
  e.preventDefault();
  state.kpi = {
    oslTarget: +document.getElementById('k_oslT').value,
    oslActual: +document.getElementById('k_oslA').value,
    disbTarget: +document.getElementById('k_disbT').value,
    disbActual: +document.getElementById('k_disbA').value,
    noaTarget: +document.getElementById('k_noaT').value,
    noaActual: +document.getElementById('k_noaA').value,
    nplLimit: +document.getElementById('k_nplL').value,
    nplActual: +document.getElementById('k_nplA').value,
    fbiTarget: +document.getElementById('k_fbiT').value,
    fbiActual: +document.getElementById('k_fbiA').value,
    rmProdTarget: +document.getElementById('k_rmT').value,
    rmProdActual: +document.getElementById('k_rmA').value
  };
  saveState();
  openModule('kpi');
  showToast('Target & Realisasi KPI diperbarui! Pusat Pemikiran telah dikalibrasi ulang.');
}

function applyScenario(type) {
  if (type === 'normal') state.kpi = structuredClone(DEFAULT_STATE.kpi);
  if (type === 'npl') state.kpi = { ...state.kpi, nplActual: 3.4, oslActual: 73.2, disbActual: 24.5 };
  if (type === 'lagging') state.kpi = { ...state.kpi, oslActual: 62.9, disbActual: 21.0, noaActual: 1050, nplActual: 1.9 };
  if (type === 'boom') state.kpi = { ...state.kpi, oslActual: 82.5, disbActual: 31.2, noaActual: 1410, nplActual: 1.7, fbiActual: 2.32 };
  saveState();
  openModule('kpi');
  showToast('Skenario KPI diterapkan! Cek perubahan strategi di Pusat Pemikiran.');
}

/* 3. PELUANG & TANTANGAN */
function renderListModule(key, title, levelField, levels) {
  const items = state[key];
  return `
    <div class="card" style="margin-bottom:14px;">
      <h3>➕ Tambah ${title}</h3>
      <form onsubmit="addSimpleItem(event, '${key}', '${levelField}')">
        <div class="form-grid">
          <div class="field"><label>Judul</label><input id="sm_title" required placeholder="Contoh: Kemitraan Koperasi Pasar..." /></div>
          <div class="field"><label>Tingkat ${key==='peluang'?'Dampak':'Risiko'}</label>
            <select id="sm_level">${levels.map(l => `<option>${l}</option>`).join('')}</select>
          </div>
        </div>
        <div class="field" style="margin-bottom:10px;"><label>Analisis & Implikasi Operasional</label><textarea id="sm_detail" rows="2" required placeholder="Jelaskan dampaknya terhadap Kredit Angsuran Tim Mikro..."></textarea></div>
        <button class="btn btn-primary" type="submit">Tambahkan ke Konektivitas</button>
      </form>
    </div>
    <div class="grid grid-2">
      ${items.map((it, idx) => `
        <div class="card">
          <div style="display:flex; justify-content:space-between; align-items:flex-start; gap:8px; margin-bottom:8px;">
            <span class="badge ${it[levelField]==='Tinggi' ? (key==='peluang'?'b-green':'b-rose') : 'b-gold'}">${key==='peluang'?'Dampak':'Risiko'} ${it[levelField]}</span>
            <button class="btn btn-danger" style="padding:3px 8px; font-size:11px;" onclick="deleteItem('${key}', ${idx})">Hapus</button>
          </div>
          <h4 style="font-size:14.5px; margin-bottom:6px;">${it.title}</h4>
          <p style="font-size:12.5px; color:var(--text-muted); line-height:1.5;">${it.detail}</p>
        </div>
      `).join('')}
    </div>
  `;
}

function addSimpleItem(e, key, levelField) {
  e.preventDefault();
  state[key].unshift({
    id: Date.now(),
    title: document.getElementById('sm_title').value.trim(),
    [levelField]: document.getElementById('sm_level').value,
    detail: document.getElementById('sm_detail').value.trim()
  });
  saveState();
  openModule(key);
  showToast('Data berhasil ditambahkan ke konektivitas!');
}

function deleteItem(key, idx) {
  state[key].splice(idx, 1);
  saveState();
  openModule(activeModal);
  showToast('Item dihapus.');
}

/* 4. KEBIJAKAN */
function renderKebijakan() {
  return `
    <div class="card" style="margin-bottom:14px;">
      <h3>➕ Tambah Kebijakan / Koridor SOP</h3>
      <form onsubmit="addKebijakan(event)">
        <div class="form-grid">
          <div class="field"><label>Kode Kebijakan</label><input id="kb_code" required placeholder="Misal: SOP-LTV" /></div>
          <div class="field"><label>Judul Kebijakan</label><input id="kb_title" required placeholder="Aturan agunan / SLA..." /></div>
          <div class="field"><label>Status</label><select id="kb_status"><option>Wajib</option><option>Prioritas</option><option>Panduan</option></select></div>
        </div>
        <div class="field" style="margin-bottom:10px;"><label>Detail Ketentuan</label><textarea id="kb_detail" rows="2" required></textarea></div>
        <button class="btn btn-primary" type="submit">Simpan Kebijakan</button>
      </form>
    </div>
    <div class="grid grid-2">
      ${state.kebijakan.map((k, idx) => `
        <div class="card">
          <div style="display:flex; justify-content:space-between; margin-bottom:8px;">
            <div><span class="badge b-blue">${k.code}</span> <span class="badge b-green">${k.status}</span></div>
            <button class="btn btn-danger" style="padding:3px 8px; font-size:11px;" onclick="deleteItem('kebijakan', ${idx})">Hapus</button>
          </div>
          <h4 style="font-size:14.5px; margin-bottom:6px;">${k.title}</h4>
          <p style="font-size:12.5px; color:var(--text-muted); line-height:1.5;">${k.detail}</p>
        </div>
      `).join('')}
    </div>
  `;
}

function addKebijakan(e) {
  e.preventDefault();
  state.kebijakan.unshift({
    id: Date.now(),
    code: document.getElementById('kb_code').value.trim().toUpperCase(),
    title: document.getElementById('kb_title').value.trim(),
    status: document.getElementById('kb_status').value,
    detail: document.getElementById('kb_detail').value.trim()
  });
  saveState();
  openModule('kebijakan');
  showToast('Kebijakan ditambahkan.');
}

/* 5. PERENCANAAN BULANAN - TRIWULANAN - TAHUNAN */
function renderPlans() {
  const horizons = ['Semua', 'Bulanan', 'Triwulanan', 'Tahunan'];
  const filtered = planFilter === 'Semua' ? state.plans : state.plans.filter(p => p.horizon === planFilter);
  return `
    <div class="tabs">
      ${horizons.map(h => `<button class="tab-btn ${planFilter===h?'active':''}" onclick="planFilter='${h}'; openModule('perencanaan')">${h}</button>`).join('')}
    </div>
    <div class="card" style="margin-bottom:14px;">
      <h3>➕ Tambah Rencana Kerja Pencapaian KPI</h3>
      <form onsubmit="addPlan(event)">
        <div class="form-grid">
          <div class="field"><label>Horizon Waktu</label><select id="pl_hor"><option>Bulanan</option><option>Triwulanan</option><option>Tahunan</option></select></div>
          <div class="field"><label>Periode</label><input id="pl_per" required placeholder="Misal: Bulan 2 / Q2 / FY 2027" /></div>
          <div class="field"><label>PIC</label><input id="pl_pic" required placeholder="Tim RM / Leader Unit" /></div>
          <div class="field"><label>Target Output KPI</label><input id="pl_tgt" required placeholder="Misal: +120 NOA" /></div>
          <div class="field"><label>Progres Awal (%)</label><input type="number" min="0" max="100" id="pl_prg" value="20" required /></div>
        </div>
        <div class="field" style="margin-bottom:10px;"><label>Program / Inisiatif Strategis</label><input id="pl_title" required placeholder="Uraian rencana kerja konkret..." /></div>
        <button class="btn btn-primary" type="submit">Simpan Rencana</button>
      </form>
    </div>
    <div class="table-wrap">
      <table>
        <thead><tr><th>Horizon</th><th>Periode</th><th>Program Strategis</th><th>PIC & Target</th><th>Progres</th><th>Aksi</th></tr></thead>
        <tbody>
          ${filtered.map(p => {
            const idx = state.plans.indexOf(p);
            return `
              <tr>
                <td><span class="badge ${p.horizon==='Bulanan'?'b-cyan':p.horizon==='Triwulanan'?'b-purple':'b-gold'}">${p.horizon}</span></td>
                <td class="mono">${p.period}</td>
                <td><strong>${p.title}</strong></td>
                <td>${p.pic}<br><span style="color:#34d399; font-size:11.5px;">Target: ${p.target}</span></td>
                <td style="min-width:140px;">
                  <div style="display:flex; justify-content:space-between; font-size:11.5px; margin-bottom:4px;"><span>Capai</span><strong class="mono">${p.progress}%</strong></div>
                  <input type="range" min="0" max="100" value="${p.progress}" style="width:100%; accent-color:#10b981;" onchange="updatePlanProgress(${idx}, this.value)" />
                </td>
                <td><button class="btn btn-danger" style="padding:4px 8px; font-size:11px;" onclick="deleteItem('plans', ${idx})">Hapus</button></td>
              </tr>
            `;
          }).join('')}
        </tbody>
      </table>
    </div>
  `;
}

function addPlan(e) {
  e.preventDefault();
  state.plans.unshift({
    id: Date.now(),
    horizon: document.getElementById('pl_hor').value,
    period: document.getElementById('pl_per').value.trim(),
    title: document.getElementById('pl_title').value.trim(),
    pic: document.getElementById('pl_pic').value.trim(),
    target: document.getElementById('pl_tgt').value.trim(),
    progress: +document.getElementById('pl_prg').value
  });
  saveState();
  openModule('perencanaan');
  showToast('Rencana kerja ditambahkan.');
}
function updatePlanProgress(idx, val) {
  state.plans[idx].progress = +val;
  saveState();
  openModule('perencanaan');
}

/* 6. IDE BARU */
function renderIdeas() {
  return `
    <div class="card" style="margin-bottom:14px;">
      <h3>💡 Tambah Ide Inovasi Bisnis Mikro</h3>
      <form onsubmit="addIdea(event)">
        <div class="form-grid">
          <div class="field"><label>Judul Ide</label><input id="id_title" required placeholder="Inovasi layanan / akuisisi..." /></div>
          <div class="field"><label>Skor Dampak (1–10)</label><input type="number" min="1" max="10" id="id_imp" value="8" required /></div>
          <div class="field"><label>Skor Usaha/Biaya (1–10)</label><input type="number" min="1" max="10" id="id_eff" value="4" required /></div>
          <div class="field"><label>Status</label><select id="id_st"><option>Siap Eksekusi</option><option>Pilot</option><option>Konsep</option></select></div>
        </div>
        <div class="field" style="margin-bottom:10px;"><label>Deskripsi & Manfaat bagi Tim Mikro</label><textarea id="id_desc" rows="2" required></textarea></div>
        <button class="btn btn-primary" type="submit">Simpan Ide</button>
      </form>
    </div>
    <div class="grid grid-2">
      ${state.ideas.map((it, idx) => {
        const ratio = (it.impact / Math.max(it.effort, 1)).toFixed(1);
        return `
          <div class="card">
            <div style="display:flex; justify-content:space-between; margin-bottom:8px;">
              <div><span class="badge b-gold">${it.status}</span> <span class="badge b-green">Prioritas ${ratio}x</span></div>
              <button class="btn btn-danger" style="padding:3px 8px; font-size:11px;" onclick="deleteItem('ideas', ${idx})">Hapus</button>
            </div>
            <h4 style="font-size:14.5px; margin-bottom:6px;">${it.title}</h4>
            <p style="font-size:12.5px; color:var(--text-muted); line-height:1.5; margin-bottom:8px;">${it.desc}</p>
            <div class="mono" style="font-size:11.5px; color:#cbd5e1;">Dampak: ${it.impact}/10 • Kompleksitas: ${it.effort}/10</div>
          </div>
        `;
      }).join('')}
    </div>
  `;
}

function addIdea(e) {
  e.preventDefault();
  state.ideas.unshift({
    id: Date.now(),
    title: document.getElementById('id_title').value.trim(),
    impact: +document.getElementById('id_imp').value,
    effort: +document.getElementById('id_eff').value,
    status: document.getElementById('id_st').value,
    desc: document.getElementById('id_desc').value.trim()
  });
  saveState();
  openModule('ide');
  showToast('Ide baru masuk ke radar inovasi!');
}

/* 7. ANALISIS NASABAH 5C (MANUAL) */
function renderCustomers() {
  const avg = state.customers.length ? (state.customers.reduce((s, c) => s + calcCustomerScore(c), 0) / state.customers.length).toFixed(1) : 0;
  return `
    <div class="card" style="margin-bottom:14px;">
      <h3>➕ Input Manual Analisis Nasabah Kredit Angsuran (Prinsip 5C)</h3>
      <form onsubmit="addCustomer(event)">
        <div class="form-grid">
          <div class="field"><label>Nama Nasabah</label><input id="cs_name" required placeholder="Nama calon/eksisting nasabah" /></div>
          <div class="field"><label>Jenis Usaha</label><input id="cs_biz" required placeholder="Misal: Grosir Sembako" /></div>
          <div class="field"><label>Wilayah</label>
            <select id="cs_reg">
              <option>Bumiayu (Brebes)</option><option>Ajibarang (Banyumas)</option><option>Cilongok (Banyumas)</option>
              <option>Wangon (Banyumas)</option><option>Jatilawang (Banyumas)</option><option>Sampang (Cilacap)</option><option>Lainnya</option>
            </select>
          </div>
          <div class="field"><label>Produk Pegadaian</label>
            <select id="cs_prod"><option>Kreasi Reguler</option><option>KUR Syariah</option><option>Kreasi Ultra Mikro</option><option>Kreasi Multiguna</option></select>
          </div>
          <div class="field"><label>Plafon (Rp Juta)</label><input type="number" id="cs_plf" value="50" required /></div>
          <div class="field"><label>Character (1–10)</label><input type="number" min="1" max="10" id="cs_c1" value="8" required /></div>
          <div class="field"><label>Capacity (1–10)</label><input type="number" min="1" max="10" id="cs_c2" value="8" required /></div>
          <div class="field"><label>Capital (1–10)</label><input type="number" min="1" max="10" id="cs_c3" value="7" required /></div>
          <div class="field"><label>Collateral (1–10)</label><input type="number" min="1" max="10" id="cs_c4" value="8" required /></div>
          <div class="field"><label>Condition (1–10)</label><input type="number" min="1" max="10" id="cs_c5" value="8" required /></div>
        </div>
        <div class="field" style="margin-bottom:10px;"><label>Catatan Survei OTS & Rekomendasi AO</label><input id="cs_note" required placeholder="Ringkasan omzet harian, agunan, & catatan risiko..." /></div>
        <button class="btn btn-primary" type="submit">Simpan & Evaluasi 5C</button>
      </form>
    </div>

    <div class="card">
      <h3>📋 Portofolio Analisis Nasabah <span class="badge b-cyan">Rata-rata 5C: ${avg}/100</span></h3>
      <div class="table-wrap">
        <table>
          <thead><tr><th>Nasabah & Usaha</th><th>Wilayah & Produk</th><th>Plafon</th><th>Rincian 5C</th><th>Skor & Keputusan</th><th>Aksi</th></tr></thead>
          <tbody>
            ${state.customers.map((c, idx) => {
              const sc = calcCustomerScore(c);
              const badge = sc >= 80 ? 'b-green' : sc >= 70 ? 'b-gold' : 'b-rose';
              const verdict = sc >= 80 ? 'Layak — Fast Track' : sc >= 70 ? 'Layak Bersyarat (Cek RPC)' : 'Risiko Tinggi — Review Ulang';
              return `
                <tr>
                  <td><strong>${c.name}</strong><br><span style="color:var(--text-muted)">${c.business}</span><div style="font-size:11.5px; color:#94a3b8; margin-top:3px;">${c.note}</div></td>
                  <td>${c.region}<br><span class="badge b-blue" style="margin-top:4px;">${c.product}</span></td>
                  <td class="mono">Rp ${c.plafon} Jt</td>
                  <td class="mono" style="font-size:11.5px;">Ch:${c.c1} Cp:${c.c2} Ca:${c.c3}<br>Co:${c.c4} Cd:${c.c5}</td>
                  <td><strong class="mono" style="font-size:14px;">${sc}</strong><br><span class="badge ${badge}" style="margin-top:4px;">${verdict}</span></td>
                  <td><button class="btn btn-danger" style="padding:4px 8px; font-size:11px;" onclick="deleteItem('customers', ${idx})">Hapus</button></td>
                </tr>
              `;
            }).join('')}
          </tbody>
        </table>
      </div>
    </div>
  `;
}

function addCustomer(e) {
  e.preventDefault();
  state.customers.unshift({
    id: Date.now(),
    name: document.getElementById('cs_name').value.trim(),
    business: document.getElementById('cs_biz').value.trim(),
    region: document.getElementById('cs_reg').value,
    product: document.getElementById('cs_prod').value,
    plafon: +document.getElementById('cs_plf').value,
    c1: +document.getElementById('cs_c1').value,
    c2: +document.getElementById('cs_c2').value,
    c3: +document.getElementById('cs_c3').value,
    c4: +document.getElementById('cs_c4').value,
    c5: +document.getElementById('cs_c5').value,
    note: document.getElementById('cs_note').value.trim()
  });
  saveState();
  openModule('nasabah');
  showToast('Data nasabah 5C tersimpan & langsung dihitung oleh Pusat Pemikiran!');
}

/* 8. EVALUASI KINERJA (PLANET BERCINCIN EMAS) */
function renderEvaluasi() {
  const intel = computeDecisionIntelligence();
  const k = state.kpi;
  const healthScore = Math.round(
    Math.min(100, intel.oslPct) * 0.30 +
    Math.min(100, intel.disbPct) * 0.20 +
    (k.nplActual <= k.nplLimit ? 100 : Math.max(40, 100 - (k.nplActual - k.nplLimit) * 28)) * 0.25 +
    intel.pbPct * 0.15 +
    intel.avg5C * 0.10
  );
  return `
    <div class="grid grid-4" style="margin-bottom:16px;">
      <div class="card">
        <div class="stat-sub">Indeks Kesehatan Unit Mikro</div>
        <div class="stat-value" style="color:#fbbf24">${healthScore}/100</div>
        <span class="badge ${healthScore>=80?'b-green':healthScore>=68?'b-gold':'b-rose'}">${healthScore>=80?'Prima':healthScore>=68?'Perlu Akselerasi':'Waspada'}</span>
      </div>
      <div class="card">
        <div class="stat-sub">Realisasi OSL vs Target</div>
        <div class="stat-value" style="color:#34d399">${intel.oslPct.toFixed(1)}%</div>
        <div class="stat-sub">Gap: Rp ${(k.oslTarget - k.oslActual).toFixed(1)} Miliar</div>
      </div>
      <div class="card">
        <div class="stat-sub">Rasio NPL & Kolektibilitas</div>
        <div class="stat-value" style="color:${k.nplActual>k.nplLimit?'#fb7185':'#22d3ee'}">${k.nplActual}%</div>
        <div class="stat-sub">Ambang Batas: ${k.nplLimit}%</div>
      </div>
      <div class="card">
        <div class="stat-sub">Kepatuhan Playbook Tim Mikro</div>
        <div class="stat-value" style="color:#c084fc">${intel.pbPct}%</div>
        <div class="stat-sub">${intel.pbDone} dari ${state.playbook.length} langkah selesai</div>
      </div>
    </div>

    <div class="grid grid-3" style="margin-bottom:16px;">
      <div class="card">
        <h3>📈 Tren OSL (Rp M) vs NPL (%)</h3>
        <div class="chart-box"><canvas id="chartOslNpl"></canvas></div>
      </div>
      <div class="card">
        <h3>🕸 Radar 5 Pilar Tim Mikro</h3>
        <div class="chart-box"><canvas id="chartRadar"></canvas></div>
      </div>
      <div class="card">
        <h3>🍩 Struktur Kolektibilitas Portofolio</h3>
        <div class="chart-box"><canvas id="chartKol"></canvas></div>
      </div>
    </div>

    <div class="card" style="margin-bottom:16px;">
      <h3>🔎 Analisis Gap, Root Cause & Tindakan Korektif</h3>
      <div class="table-wrap">
        <table>
          <thead><tr><th>Indikator</th><th>Realisasi / Target</th><th>Gap</th><th>Akar Masalah (Root Cause)</th><th>Langkah Korektif Tim Mikro</th></tr></thead>
          <tbody>
            <tr>
              <td><strong>OSL Kredit Angsuran</strong></td>
              <td class="mono">Rp ${k.oslActual}M / Rp ${k.oslTarget}M</td>
              <td><span class="badge ${intel.oslPct>=95?'b-green':'b-gold'}">${(k.oslActual - k.oslTarget).toFixed(1)} M</span></td>
              <td>Konversi nasabah eksisting & klaster skala menengah belum maksimal.</td>
              <td>Jalankan Fast-Track Top-Up Kol-1 & Grebek Klaster Bumiayu/Ajibarang/Cilongok.</td>
            </tr>
            <tr>
              <td><strong>NPL Portofolio</strong></td>
              <td class="mono">${k.nplActual}% / Max ${k.nplLimit}%</td>
              <td><span class="badge ${k.nplActual<=k.nplLimit?'b-green':'b-rose'}">${(k.nplActual - k.nplLimit).toFixed(2)}%</span></td>
              <td>Keterlambatan bucket 1–30 pada sektor usaha musiman & proyek.</td>
              <td>Disiplin EWS H-3, kunjungan persuasif >7 hari, dan uji RPC konservatif.</td>
            </tr>
            <tr>
              <td><strong>Produktivitas RM</strong></td>
              <td class="mono">Rp ${k.rmProdActual}M / Rp ${k.rmProdTarget}M</td>
              <td><span class="badge ${intel.rmPct>=90?'b-green':'b-gold'}">${intel.rmPct.toFixed(1)}%</span></td>
              <td>Sebagian waktu RM terserap administrasi berkas manual & survei tersebar.</td>
              <td>Gunakan zonasi kanvasing klaster & Morning Briefing 15 menit.</td>
            </tr>
          </tbody>
        </table>
      </div>
    </div>

    <div class="card">
      <h3>📝 Log Evaluasi Rapat Kinerja Tim Mikro</h3>
      <form onsubmit="addEvalLog(event)" style="margin-bottom:12px;">
        <div class="form-grid">
          <div class="field"><label>Tanggal</label><input type="date" id="ev_date" value="2026-12-19" required /></div>
          <div class="field"><label>Topik Evaluasi</label><input id="ev_topic" required placeholder="Misal: Review Mingguan Bucket 1 & Pipeline" /></div>
          <div class="field"><label>Temuan Utama</label><input id="ev_find" required placeholder="Ringkasan capaian/hambatan..." /></div>
          <div class="field"><label>Keputusan & Tindak Lanjut</label><input id="ev_act" required placeholder="Aksi konkret minggu depan..." /></div>
        </div>
        <button class="btn btn-primary" type="submit">Simpan Catatan Evaluasi</button>
      </form>
      <div class="table-wrap">
        <table>
          <thead><tr><th>Tanggal</th><th>Topik</th><th>Temuan</th><th>Tindak Lanjut</th><th>Aksi</th></tr></thead>
          <tbody>
            ${state.evalLogs.map((l, idx) => `
              <tr>
                <td class="mono">${l.date}</td>
                <td><strong>${l.topic}</strong></td>
                <td>${l.finding}</td>
                <td style="color:#34d399">${l.action}</td>
                <td><button class="btn btn-danger" style="padding:3px 8px; font-size:11px;" onclick="deleteItem('evalLogs', ${idx})">Hapus</button></td>
              </tr>
            `).join('')}
          </tbody>
        </table>
      </div>
    </div>
  `;
}

function addEvalLog(e) {
  e.preventDefault();
  state.evalLogs.unshift({
    id: Date.now(),
    date: document.getElementById('ev_date').value,
    topic: document.getElementById('ev_topic').value.trim(),
    finding: document.getElementById('ev_find').value.trim(),
    action: document.getElementById('ev_act').value.trim()
  });
  saveState();
  openModule('evaluasi');
  showToast('Catatan evaluasi rapat tersimpan!');
}

function initEvalCharts() {
  if (typeof Chart === 'undefined') return;
  const intel = computeDecisionIntelligence();
  const k = state.kpi;
  const textColor = '#94a3b8';
  const gridColor = 'rgba(148,163,184,0.12)';

  const ctx1 = document.getElementById('chartOslNpl');
  if (ctx1) {
    chartInstances.push(new Chart(ctx1, {
      data: {
        labels: ['Jul', 'Agu', 'Sep', 'Okt', 'Nov', 'Des'],
        datasets: [
          { type: 'bar', label: 'OSL (Rp M)', data: [+(k.oslActual*0.84).toFixed(1), +(k.oslActual*0.87).toFixed(1), +(k.oslActual*0.91).toFixed(1), +(k.oslActual*0.94).toFixed(1), +(k.oslActual*0.97).toFixed(1), k.oslActual], backgroundColor: 'rgba(16,185,129,0.72)', borderRadius: 6, yAxisID: 'y' },
          { type: 'line', label: 'NPL (%)', data: [2.4, 2.3, 2.25, 2.2, 2.15, k.nplActual], borderColor: '#f59e0b', backgroundColor: '#f59e0b', tension: 0.35, yAxisID: 'y1' }
        ]
      },
      options: {
        responsive: true, maintainAspectRatio: false,
        plugins: { legend: { labels: { color: '#e2e8f0', font: { size: 11 } } } },
        scales: {
          x: { ticks: { color: textColor }, grid: { color: gridColor } },
          y: { ticks: { color: textColor }, grid: { color: gridColor } },
          y1: { position: 'right', ticks: { color: '#fbbf24' }, grid: { display: false }, min: 0, max: 5 }
        }
      }
    }));
  }

  const ctx2 = document.getElementById('chartRadar');
  if (ctx2) {
    const nplScore = k.nplActual <= k.nplLimit ? 92 : Math.max(45, 92 - (k.nplActual - k.nplLimit) * 25);
    chartInstances.push(new Chart(ctx2, {
      type: 'radar',
      data: {
        labels: ['OSL', 'Akuisisi NOA', 'Kualitas NPL', 'Kualitas 5C', 'Eksekusi Tim'],
        datasets: [{
          label: 'Skor Pilar (%)',
          data: [Math.min(100, intel.oslPct), Math.min(100, intel.noaPct), nplScore, intel.avg5C, intel.pbPct],
          backgroundColor: 'rgba(6,182,212,0.22)',
          borderColor: '#22d3ee',
          pointBackgroundColor: '#fbbf24'
        }]
      },
      options: {
        responsive: true, maintainAspectRatio: false,
        plugins: { legend: { display: false } },
        scales: {
          r: {
            min: 0, max: 100,
            grid: { color: gridColor },
            angleLines: { color: gridColor },
            pointLabels: { color: '#e2e8f0', font: { size: 10.5 } },
            ticks: { display: false }
          }
        }
      }
    }));
  }

  const ctx3 = document.getElementById('chartKol');
  if (ctx3) {
    const kol2 = +(k.nplActual * 1.6).toFixed(1);
    const kol1 = +(Math.max(70, 100 - kol2 - k.nplActual)).toFixed(1);
    chartInstances.push(new Chart(ctx3, {
      type: 'doughnut',
      data: {
        labels: ['Kol-1 (Lancar)', 'Kol-2 (DPK)', 'Kol 3–5 (NPL)'],
        datasets: [{ data: [kol1, kol2, k.nplActual], backgroundColor: ['#10b981', '#f59e0b', '#f43f5e'], borderWidth: 0 }]
      },
      options: {
        responsive: true, maintainAspectRatio: false,
        cutout: '64%',
        plugins: { legend: { position: 'bottom', labels: { color: '#e2e8f0', font: { size: 11 } } } }
      }
    }));
  }
}

/* 9. DATA USAHA WILAYAH (6 KECAMATAN STRATEGIS) */
function renderRegions() {
  const kecList = ['Semua', 'Bumiayu', 'Ajibarang', 'Cilongok', 'Wangon', 'Jatilawang', 'Sampang'];
  const scaleList = ['Semua', 'Besar', 'Menengah', 'Kecil/Mikro'];
  const filtered = state.regions.filter(r =>
    (regionFilter.kec === 'Semua' || r.kec === regionFilter.kec) &&
    (regionFilter.scale === 'Semua' || r.scale === regionFilter.scale) &&
    (!regionFilter.q || (r.name + ' ' + r.sector + ' ' + r.kec + ' ' + r.note).toLowerCase().includes(regionFilter.q.toLowerCase()))
  );

  const summaryPerKec = kecList.slice(1).map(k => {
    const arr = state.regions.filter(r => r.kec === k);
    const pot = arr.reduce((s, x) => s + Number(x.potential || 0), 0);
    const kab = arr[0]?.kab || '';
    return { kec: k, kab, count: arr.length, pot };
  });

  return `
    <div class="grid grid-3" style="margin-bottom:14px;">
      ${summaryPerKec.map(s => `
        <div class="card" style="cursor:pointer; border-color:${regionFilter.kec===s.kec?'var(--cyan)':'var(--border)'}" onclick="regionFilter.kec='${regionFilter.kec===s.kec?'Semua':s.kec}'; openModule('wilayah')">
          <div style="display:flex; justify-content:space-between; align-items:center;">
            <strong>${s.kec}</strong>
            <span class="badge b-cyan">${s.kab}</span>
          </div>
          <div class="stat-value" style="font-size:20px; color:#5eead4; margin-top:6px;">Rp ${s.pot.toFixed(1)} M</div>
          <div class="stat-sub">${s.count} Klaster Usaha Terpetakan (Klik filter)</div>
        </div>
      `).join('')}
    </div>

    <div class="grid grid-2" style="margin-bottom:14px;">
      <div class="card">
        <h3>📊 Potensi Pembiayaan per Kecamatan & Skala (Rp M)</h3>
        <div class="chart-box"><canvas id="chartRegionBar"></canvas></div>
      </div>
      <div class="card">
        <h3>🍩 Distribusi Skala Usaha Terpetakan</h3>
        <div class="chart-box"><canvas id="chartRegionScale"></canvas></div>
      </div>
    </div>

    <div class="card" style="margin-bottom:14px;">
      <h3>🔍 Filter & Pencarian Klaster Usaha</h3>
      <div class="form-grid" style="margin-bottom:0;">
        <div class="field"><label>Kecamatan</label>
          <select onchange="regionFilter.kec=this.value; openModule('wilayah')">
            ${kecList.map(k => `<option ${regionFilter.kec===k?'selected':''}>${k}</option>`).join('')}
          </select>
        </div>
        <div class="field"><label>Skala Usaha</label>
          <select onchange="regionFilter.scale=this.value; openModule('wilayah')">
            ${scaleList.map(s => `<option ${regionFilter.scale===s?'selected':''}>${s}</option>`).join('')}
          </select>
        </div>
        <div class="field"><label>Cari Jenis Usaha / Sektor</label>
          <input value="${regionFilter.q}" oninput="regionFilter.q=this.value; openModule('wilayah')" placeholder="Ketik: gula semut, bawang, semen, pasar..." />
        </div>
      </div>
    </div>

    <div class="card" style="margin-bottom:14px;">
      <h3>🗺️ Daftar Usaha Mayoritas Skala Besar s.d. Kecil (${filtered.length} Data)</h3>
      <div class="table-wrap">
        <table>
          <thead><tr><th>Wilayah</th><th>Skala</th><th>Usaha Mayoritas & Sektor</th><th>Potensi OSL</th><th>Produk Cocok</th><th>Aksi</th></tr></thead>
          <tbody>
            ${filtered.map(r => {
              const idx = state.regions.indexOf(r);
              const sb = r.scale==='Besar'?'b-gold':r.scale==='Menengah'?'b-purple':'b-green';
              return `
                <tr>
                  <td><strong>${r.kec}</strong><br><span style="font-size:11.5px; color:var(--text-muted)">${r.kab}</span></td>
                  <td><span class="badge ${sb}">${r.scale}</span></td>
                  <td><strong>${r.name}</strong><br><span class="badge b-cyan" style="margin:3px 0;">${r.sector}</span><div style="font-size:11.5px; color:var(--text-muted); margin-top:3px;">${r.note}</div></td>
                  <td class="mono" style="color:#5eead4; font-weight:700;">Rp ${Number(r.potential).toFixed(1)} M</td>
                  <td><span class="badge b-blue">${r.product}</span></td>
                  <td><button class="btn btn-danger" style="padding:4px 8px; font-size:11px;" onclick="deleteItem('regions', ${idx})">Hapus</button></td>
                </tr>
              `;
            }).join('')}
          </tbody>
        </table>
      </div>
    </div>

    <div class="card">
      <h3>➕ Tambah Data Usaha Wilayah Manual</h3>
      <form onsubmit="addRegion(event)">
        <div class="form-grid">
          <div class="field"><label>Kecamatan</label>
            <select id="rg_kec">
              <option value="Bumiayu|Kab. Brebes">Bumiayu (Kab. Brebes)</option>
              <option value="Ajibarang|Kab. Banyumas">Ajibarang (Kab. Banyumas)</option>
              <option value="Cilongok|Kab. Banyumas">Cilongok (Kab. Banyumas)</option>
              <option value="Wangon|Kab. Banyumas">Wangon (Kab. Banyumas)</option>
              <option value="Jatilawang|Kab. Banyumas">Jatilawang (Kab. Banyumas)</option>
              <option value="Sampang|Kab. Cilacap">Sampang (Kab. Cilacap)</option>
            </select>
          </div>
          <div class="field"><label>Skala Usaha</label><select id="rg_scale"><option>Besar</option><option>Menengah</option><option>Kecil/Mikro</option></select></div>
          <div class="field"><label>Sektor Ekonomi</label><input id="rg_sec" required placeholder="Misal: Perdagangan / Agribisnis" /></div>
          <div class="field"><label>Estimasi Potensi (Rp M)</label><input type="number" step="0.1" id="rg_pot" value="1.5" required /></div>
          <div class="field"><label>Rekomendasi Produk</label><select id="rg_prod"><option>Kreasi Reguler</option><option>KUR Syariah</option><option>Kreasi Ultra Mikro</option><option>Kreasi Multiguna</option></select></div>
        </div>
        <div class="form-grid">
          <div class="field"><label>Nama Klaster / Jenis Usaha</label><input id="rg_name" required placeholder="Contoh: Sentra Konveksi & Grosir..." /></div>
          <div class="field"><label>Catatan Karakteristik & Strategi Garap</label><input id="rg_note" required placeholder="Arus kas, musim ramai, kebutuhan modal..." /></div>
        </div>
        <button class="btn btn-primary" type="submit">Simpan ke Peta Wilayah</button>
      </form>
    </div>
  `;
}

function addRegion(e) {
  e.preventDefault();
  const [kec, kab] = document.getElementById('rg_kec').value.split('|');
  state.regions.unshift({
    id: Date.now(),
    kec, kab,
    scale: document.getElementById('rg_scale').value,
    sector: document.getElementById('rg_sec').value.trim(),
    potential: +document.getElementById('rg_pot').value,
    product: document.getElementById('rg_prod').value,
    name: document.getElementById('rg_name').value.trim(),
    note: document.getElementById('rg_note').value.trim()
  });
  saveState();
  openModule('wilayah');
  showToast('Data usaha wilayah ditambahkan & tersinkron ke Pusat Pemikiran!');
}

function initRegionCharts() {
  if (typeof Chart === 'undefined') return;
  const kecs = ['Bumiayu', 'Ajibarang', 'Cilongok', 'Wangon', 'Jatilawang', 'Sampang'];
  const sumScale = (sc) => kecs.map(k => +state.regions.filter(r => r.kec === k && r.scale === sc).reduce((a, b) => a + Number(b.potential || 0), 0).toFixed(1));

  const c1 = document.getElementById('chartRegionBar');
  if (c1) {
    chartInstances.push(new Chart(c1, {
      type: 'bar',
      data: {
        labels: kecs,
        datasets: [
          { label: 'Besar', data: sumScale('Besar'), backgroundColor: '#f59e0b', borderRadius: 4 },
          { label: 'Menengah', data: sumScale('Menengah'), backgroundColor: '#a855f7', borderRadius: 4 },
          { label: 'Kecil/Mikro', data: sumScale('Kecil/Mikro'), backgroundColor: '#10b981', borderRadius: 4 }
        ]
      },
      options: {
        responsive: true, maintainAspectRatio: false,
        plugins: { legend: { labels: { color: '#e2e8f0', font: { size: 11 } } } },
        scales: {
          x: { stacked: true, ticks: { color: '#94a3b8' }, grid: { color: 'rgba(148,163,184,0.1)' } },
          y: { stacked: true, ticks: { color: '#94a3b8' }, grid: { color: 'rgba(148,163,184,0.1)' } }
        }
      }
    }));
  }

  const c2 = document.getElementById('chartRegionScale');
  if (c2) {
    const counts = ['Besar', 'Menengah', 'Kecil/Mikro'].map(sc => state.regions.filter(r => r.scale === sc).reduce((a, b) => a + Number(b.potential || 0), 0));
    chartInstances.push(new Chart(c2, {
      type: 'doughnut',
      data: {
        labels: ['Skala Besar (Rp M)', 'Skala Menengah (Rp M)', 'Skala Kecil/Mikro (Rp M)'],
        datasets: [{ data: counts.map(v => +v.toFixed(1)), backgroundColor: ['#f59e0b', '#a855f7', '#10b981'], borderWidth: 0 }]
      },
      options: {
        responsive: true, maintainAspectRatio: false, cutout: '62%',
        plugins: { legend: { position: 'bottom', labels: { color: '#e2e8f0', font: { size: 11 } } } }
      }
    }));
  }
}

/* ==================== EXPORT / IMPORT / RESET ==================== */
function exportJSON() {
  const blob = new Blob([JSON.stringify(state, null, 2)], { type: 'application/json' });
  const a = document.createElement('a');
  a.href = URL.createObjectURL(blob);
  a.download = `pegadaian-orbital-brain-${new Date().toISOString().slice(0,10)}.json`;
  a.click();
  URL.revokeObjectURL(a.href);
  showToast('Data JSON berhasil diekspor! Kirim file ini ke tim untuk sinkronisasi.');
}

function importJSON(e) {
  const file = e.target.files[0];
  if (!file) return;
  const reader = new FileReader();
  reader.onload = () => {
    try {
      const data = JSON.parse(reader.result);
      if (!data.kpi || !data.regions) throw new Error('Format tidak valid');
      state = { ...structuredClone(DEFAULT_STATE), ...data };
      saveState();
      if (activeModal) openModule(activeModal);
      showToast('Data JSON berhasil dimuat!');
    } catch {
      showToast('Gagal memuat file JSON. Pastikan format sesuai.');
    }
  };
  reader.readAsText(file);
  e.target.value = '';
}

function resetDefaultData() {
  if (!confirm('Kembalikan seluruh data ke pengaturan awal?')) return;
  state = structuredClone(DEFAULT_STATE);
  saveState();
  if (activeModal) openModule(activeModal);
  showToast('Seluruh data dikembalikan ke kondisi awal.');
}

window.addEventListener('keydown', (e) => {
  if (e.key === 'Escape' && activeModal) closeModal();
});

/* Boot */
initStarfield();
initSolarSystem();
updateTelemetry();
</script>
</body>
</html>
'''

with open("index.html", "w", encoding="utf-8") as f:
    f.write(html_content)

print(f"Saved index.html successfully ({len(html_content)} bytes, {len(html_content.splitlines())} lines)")

