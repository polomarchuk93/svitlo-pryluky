<!DOCTYPE html>
<html lang="uk" style="color-scheme: dark;">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no">
<meta name="theme-color" content="#070c18">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-status-bar-style" content="black-translucent">
<link rel="manifest" href="manifest.json">
<link rel="apple-touch-icon" href="icon-192.png">
<title>Світло • Прилуки</title>
<style>
  :root {
    --bg: #070c18 !important;
    --card: rgba(19, 28, 49, 0.78);
    --card-border: rgba(148, 163, 184, 0.14);
    --text: #f8fafc;
    --muted: #94a3b8;
    --on: #10b981;
    --on-soft: rgba(16, 185, 129, 0.13);
    --on-border: rgba(16, 185, 129, 0.34);
    --off: #ef4444;
    --off-soft: rgba(239, 68, 68, 0.14);
    --off-border: rgba(239, 68, 68, 0.34);
    --maybe: #f59e0b;
    --maybe-soft: rgba(245, 158, 11, 0.14);
    --accent: #38bdf8;
    --accent-soft: rgba(56, 189, 248, 0.13);
    --btn: rgba(30, 41, 59, 0.85);
    --btn-hover: rgba(51, 65, 85, 0.9);
  }

  * {
    box-sizing: border-box;
    margin: 0;
    padding: 0;
    -webkit-tap-highlight-color: transparent;
  }

  html, body {
    background-color: #070c18 !important;
    color: #f8fafc !important;
  }

  body {
    font-family: system-ui, -apple-system, "Segoe UI", Roboto, Ubuntu, sans-serif;
    background:
      radial-gradient(circle at 12% -5%, rgba(56, 189, 248, 0.14), transparent 42%),
      radial-gradient(circle at 90% 10%, rgba(16, 185, 129, 0.1), transparent 38%),
      #070c18 !important;
    min-height: 100vh;
    padding: 14px 12px 30px;
    line-height: 1.4;
  }

  .app {
    max-width: 560px;
    margin: 0 auto;
    display: flex;
    flex-direction: column;
    gap: 12px;
  }

  .drop-overlay {
    position: fixed;
    inset: 0;
    background: rgba(7, 12, 24, 0.86);
    backdrop-filter: blur(8px);
    -webkit-backdrop-filter: blur(8px);
    border: 3px dashed var(--accent);
    z-index: 999;
    display: none;
    align-items: center;
    justify-content: center;
    flex-direction: column;
    gap: 10px;
    color: #fff;
    font-size: 1.05rem;
    font-weight: 700;
    pointer-events: none;
  }
  .drop-overlay.show { display: flex; }
  .drop-overlay span { font-size: 0.82rem; color: var(--muted); font-weight: 500; }

  .header {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 10px;
    padding: 2px 2px 4px;
  }

  .title-wrap h1 {
    font-size: 1.24rem;
    font-weight: 800;
    letter-spacing: -0.02em;
    display: flex;
    align-items: center;
    gap: 6px;
  }

  .bolt {
    display: inline-flex;
    align-items: center;
    justify-content: center;
    width: 26px;
    height: 26px;
    border-radius: 8px;
    background: linear-gradient(135deg, #facc15, #f59e0b);
    color: #0b1120;
    font-size: 0.92rem;
    box-shadow: 0 0 14px rgba(250, 204, 21, 0.35);
  }

  .subtitle {
    font-size: 0.76rem;
    color: var(--muted);
    margin-top: 3px;
  }

  .header-actions {
    display: flex;
    gap: 6px;
  }

  .icon-btn {
    background: var(--btn);
    backdrop-filter: blur(12px);
    -webkit-backdrop-filter: blur(12px);
    border: 1px solid var(--card-border);
    color: var(--text);
    border-radius: 12px;
    padding: 8px 11px;
    font-size: 0.8rem;
    font-weight: 600;
    cursor: pointer;
    display: inline-flex;
    align-items: center;
    gap: 5px;
    transition: transform 0.15s, background 0.15s, border-color 0.15s;
  }

  .icon-btn:active {
    background: var(--btn-hover);
    transform: scale(0.95);
  }

  .spin-icon {
    display: inline-block;
    transition: transform 0.3s;
  }

  .icon-btn.loading .spin-icon {
    animation: spin 0.8s linear infinite;
  }

  @keyframes spin {
    from { transform: rotate(0deg); }
    to { transform: rotate(360deg); }
  }

  .tabs {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 5px;
    background: var(--card);
    backdrop-filter: blur(14px);
    -webkit-backdrop-filter: blur(14px);
    padding: 4px;
    border-radius: 14px;
    border: 1px solid var(--card-border);
  }

  .tab-btn {
    border: none;
    background: transparent;
    color: var(--muted);
    font-size: 0.88rem;
    font-weight: 700;
    padding: 9px 10px;
    border-radius: 10px;
    cursor: pointer;
    transition: all 0.2s ease;
  }

  .tab-btn.active {
    background: linear-gradient(135deg, rgba(56, 189, 248, 0.22), rgba(14, 165, 233, 0.14));
    color: #fff;
    box-shadow: 0 2px 10px rgba(0, 0, 0, 0.28), inset 0 0 0 1px rgba(56, 189, 248, 0.35);
  }

  .notice {
    font-size: 0.78rem;
    color: #bae6fd;
    background: rgba(56, 189, 248, 0.1);
    border: 1px solid rgba(56, 189, 248, 0.25);
    border-radius: 12px;
    padding: 8px 12px;
    display: none;
    animation: fadeIn 0.2s ease;
  }
  .notice.show { display: block; }
  .notice.error {
    background: rgba(239, 68, 68, 0.12);
    border-color: rgba(239, 68, 68, 0.3);
    color: #fca5a5;
  }

  @keyframes fadeIn {
    from { opacity: 0; transform: translateY(-4px); }
    to { opacity: 1; transform: translateY(0); }
  }

  .card {
    background: var(--card);
    backdrop-filter: blur(16px);
    -webkit-backdrop-filter: blur(16px);
    border: 1px solid var(--card-border);
    border-radius: 18px;
    padding: 14px;
    display: flex;
    flex-direction: column;
    gap: 12px;
    transition: border-color 0.3s, box-shadow 0.3s;
    position: relative;
    overflow: hidden;
  }

  .card.state-on {
    border-color: rgba(16, 185, 129, 0.26);
    box-shadow: 0 8px 26px rgba(0, 0, 0, 0.28), inset 0 1px 0 rgba(16, 185, 129, 0.16);
  }

  .card.state-off {
    border-color: rgba(239, 68, 68, 0.3);
    box-shadow: 0 8px 26px rgba(0, 0, 0, 0.3), inset 0 1px 0 rgba(239, 68, 68, 0.18);
  }

  .card.state-maybe {
    border-color: rgba(245, 158, 11, 0.28);
    box-shadow: 0 8px 26px rgba(0, 0, 0, 0.28), inset 0 1px 0 rgba(245, 158, 11, 0.16);
  }

  .card-top {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 8px;
  }

  .queue-select {
    background: rgba(15, 23, 42, 0.85);
    color: var(--text);
    border: 1px solid rgba(148, 163, 184, 0.22);
    border-radius: 10px;
    padding: 6px 10px;
    font-size: 0.95rem;
    font-weight: 700;
    cursor: pointer;
    outline: none;
  }

  .status-pill {
    font-size: 0.79rem;
    font-weight: 700;
    padding: 5px 11px;
    border-radius: 999px;
    display: inline-flex;
    align-items: center;
    gap: 7px;
    white-space: nowrap;
  }

  .status-pill.on { background: var(--on-soft); color: #34d399; border: 1px solid var(--on-border); }
  .status-pill.off { background: var(--off-soft); color: #f87171; border: 1px solid var(--off-border); }
  .status-pill.maybe { background: var(--maybe-soft); color: #fbbf24; border: 1px solid rgba(245, 158, 11, 0.36); }

  .dot {
    width: 8px;
    height: 8px;
    border-radius: 50%;
    background: currentColor;
    box-shadow: 0 0 8px currentColor;
    animation: pulse 2s ease-in-out infinite;
  }

  @keyframes pulse {
    0%, 100% { opacity: 1; transform: scale(1); }
    50% { opacity: 0.55; transform: scale(0.85); }
  }

  .next-info {
    background: rgba(15, 23, 42, 0.65);
    border: 1px solid rgba(255, 255, 255, 0.06);
    border-radius: 13px;
    padding: 11px 12px;
    display: flex;
    flex-direction: column;
    gap: 8px;
  }

  .next-row {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 10px;
  }

  .next-main {
    font-size: 0.96rem;
    font-weight: 700;
  }

  .next-sub {
    font-size: 0.76rem;
    color: var(--muted);
    margin-top: 2px;
  }

  .countdown {
    font-size: 0.9rem;
    font-weight: 800;
    color: var(--accent);
    text-align: right;
    white-space: nowrap;
  }

  .progress-track {
    height: 5px;
    width: 100%;
    background: rgba(148, 163, 184, 0.14);
    border-radius: 999px;
    overflow: hidden;
  }

  .progress-fill {
    height: 100%;
    border-radius: 999px;
    transition: width 0.5s ease;
  }

  .progress-fill.on { background: linear-gradient(90deg, #059669, #34d399); }
  .progress-fill.off { background: linear-gradient(90deg, #dc2626, #f87171); }
  .progress-fill.maybe { background: linear-gradient(90deg, #d97706, #fbbf24); }

  .timeline-wrap {
    display: flex;
    flex-direction: column;
    gap: 6px;
  }

  .timeline {
    position: relative;
    display: grid;
    grid-template-columns: repeat(24, 1fr);
    gap: 2px;
    height: 26px;
    border-radius: 8px;
    overflow: hidden;
    background: rgba(15, 23, 42, 0.9);
    padding: 2px;
    border: 1px solid rgba(255, 255, 255, 0.05);
  }

  .slot {
    height: 100%;
    border-radius: 3px;
    background: var(--on);
    opacity: 0.72;
    cursor: pointer;
    transition: transform 0.12s, opacity 0.12s, box-shadow 0.12s;
  }

  .slot:active, .slot.selected {
    transform: scaleY(1.12);
    opacity: 1;
    box-shadow: 0 0 0 1.5px #fff;
    z-index: 3;
  }

  .slot.off { background: var(--off); opacity: 0.88; }
  .slot.maybe { background: var(--maybe); opacity: 0.85; }
  .slot.half-first-off { background: linear-gradient(90deg, var(--off) 50%, var(--on) 50%); opacity: 0.86; }
  .slot.half-second-off { background: linear-gradient(90deg, var(--on) 50%, var(--off) 50%); opacity: 0.86; }

  .now-line {
    position: absolute;
    top: 0;
    bottom: 0;
    width: 2px;
    background: #ffffff;
    box-shadow: 0 0 8px #ffffff;
    z-index: 5;
    pointer-events: none;
  }

  .time-ticks {
    display: flex;
    justify-content: space-between;
    font-size: 0.67rem;
    color: var(--muted);
    padding: 0 2px;
  }

  .dial-wrap {
    display: flex;
    flex-direction: column;
    align-items: center;
    gap: 6px;
    padding: 4px 0 2px;
  }

  .dial-svg {
    width: 224px;
    height: 224px;
    max-width: 100%;
    overflow: visible;
  }

  .dial-seg {
    cursor: pointer;
    transition: opacity 0.15s, stroke-width 0.15s, filter 0.15s;
  }

  .dial-seg:hover, .dial-seg.selected {
    opacity: 1 !important;
    filter: brightness(1.22) drop-shadow(0 0 4px rgba(255,255,255,0.4));
  }

  .dial-tick-text {
    fill: var(--muted);
    font-size: 10px;
    font-weight: 700;
    text-anchor: middle;
    dominant-baseline: central;
    user-select: none;
  }

  .dial-center-main {
    fill: var(--text);
    font-size: 18px;
    font-weight: 800;
    text-anchor: middle;
  }

  .dial-center-sub {
    fill: var(--muted);
    font-size: 10.5px;
    font-weight: 600;
    text-anchor: middle;
  }

  .dial-center-accent {
    fill: var(--accent);
    font-size: 12px;
    font-weight: 800;
    text-anchor: middle;
  }

  .slot-tooltip {
    font-size: 0.74rem;
    color: var(--text);
    background: rgba(15, 23, 42, 0.9);
    border: 1px solid rgba(56, 189, 248, 0.3);
    border-radius: 8px;
    padding: 5px 9px;
    display: none;
    justify-content: space-between;
    align-items: center;
    animation: fadeIn 0.15s ease;
    width: 100%;
  }
  .slot-tooltip.show { display: flex; }

  .day-summary {
    display: flex;
    justify-content: space-between;
    gap: 8px;
    font-size: 0.73rem;
    color: var(--muted);
    padding: 0 2px;
    flex-wrap: wrap;
    width: 100%;
  }

  .sum-off { color: #fca5a5; font-weight: 600; }
  .sum-on { color: #6ee7b7; font-weight: 600; }

  .intervals-row {
    display: flex;
    flex-wrap: wrap;
    gap: 6px;
    align-items: center;
  }

  .interval-chip {
    background: var(--off-soft);
    color: #fca5a5;
    border: 1px solid rgba(239, 68, 68, 0.26);
    border-radius: 8px;
    padding: 3px 8px;
    font-size: 0.75rem;
    font-weight: 700;
    display: inline-flex;
    align-items: center;
    gap: 5px;
  }

  .interval-chip.active-now {
    background: rgba(239, 68, 68, 0.24);
    color: #fff;
    border-color: rgba(248, 113, 113, 0.75);
    box-shadow: 0 0 12px rgba(239, 68, 68, 0.25);
  }

  .interval-chip .chip-dot {
    width: 6px;
    height: 6px;
    border-radius: 50%;
    background: #ff6b6b;
    animation: pulse 1.4s ease-in-out infinite;
  }

  .interval-chip.none {
    background: var(--on-soft);
    color: #6ee7b7;
    border-color: rgba(16, 185, 129, 0.28);
  }

  .card-footer {
    display: flex;
    justify-content: flex-end;
    gap: 6px;
  }

  .small-btn {
    background: var(--btn);
    border: 1px solid var(--card-border);
    color: var(--text);
    border-radius: 9px;
    padding: 6px 10px;
    font-size: 0.75rem;
    font-weight: 600;
    cursor: pointer;
    text-decoration: none;
    display: inline-flex;
    align-items: center;
    gap: 4px;
    transition: background 0.15s, transform 0.12s;
  }

  .small-btn:active {
    background: var(--btn-hover);
    transform: scale(0.96);
  }

  .small-btn.primary {
    background: linear-gradient(135deg, #0284c7, #0ea5e9);
    border-color: transparent;
    color: #fff;
  }

  .editor {
    display: none;
    border-top: 1px solid var(--card-border);
    padding-top: 12px;
    flex-direction: column;
    gap: 10px;
    animation: fadeIn 0.2s ease;
  }
  .editor.open { display: flex; }

  .editor-help {
    font-size: 0.74rem;
    color: var(--muted);
  }

  .hour-grid {
    display: grid;
    grid-template-columns: repeat(6, 1fr);
    gap: 4px;
  }

  .hour-btn {
    background: var(--on-soft);
    color: #6ee7b7;
    border: 1px solid rgba(16, 185, 129, 0.3);
    border-radius: 7px;
    padding: 6px 2px;
    font-size: 0.74rem;
    font-weight: 600;
    cursor: pointer;
    text-align: center;
  }

  .hour-btn.off {
    background: var(--off-soft);
    color: #fca5a5;
    border-color: rgba(239, 68, 68, 0.42);
  }

  .range-input {
    width: 100%;
    background: rgba(15, 23, 42, 0.9);
    border: 1px solid rgba(148, 163, 184, 0.24);
    color: var(--text);
    border-radius: 10px;
    padding: 8px 10px;
    font-size: 0.85rem;
    outline: none;
  }

  .range-input:focus {
    border-color: var(--accent);
  }

  .editor-actions {
    display: flex;
    gap: 6px;
    flex-wrap: wrap;
    justify-content: flex-end;
  }

  .file-drop {
    border: 1.5px dashed rgba(56, 189, 248, 0.38);
    background: rgba(56, 189, 248, 0.06);
    border-radius: 12px;
    padding: 10px 12px;
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 10px;
    flex-wrap: wrap;
  }

  .file-drop-text {
    font-size: 0.76rem;
    color: var(--muted);
  }

  .file-drop-text b { color: var(--text); }

  .news-card {
    background: var(--card);
    backdrop-filter: blur(16px);
    -webkit-backdrop-filter: blur(16px);
    border: 1px solid var(--card-border);
    border-radius: 18px;
    padding: 12px 14px;
    display: flex;
    flex-direction: column;
    gap: 10px;
  }

  .news-header {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 8px;
    cursor: pointer;
    user-select: none;
  }

  .news-title {
    font-size: 0.9rem;
    font-weight: 700;
    display: flex;
    align-items: center;
    gap: 7px;
    flex-wrap: wrap;
  }

  .news-count {
    font-size: 0.7rem;
    font-weight: 700;
    background: var(--accent-soft);
    color: var(--accent);
    border: 1px solid rgba(56, 189, 248, 0.3);
    padding: 1px 7px;
    border-radius: 999px;
  }

  .chevron {
    display: inline-block;
    color: var(--muted);
    font-size: 0.9rem;
    transition: transform 0.2s ease;
  }

  .news-card.open .chevron {
    transform: rotate(180deg);
  }

  .news-body {
    display: none;
    flex-direction: column;
    gap: 10px;
    animation: fadeIn 0.2s ease;
  }

  .news-card.open .news-body {
    display: flex;
  }

  .news-toolbar {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 6px;
    flex-wrap: wrap;
    padding-top: 2px;
  }

  .news-badge {
    font-size: 0.68rem;
    font-weight: 700;
    background: rgba(148, 163, 184, 0.12);
    color: var(--muted);
    padding: 3px 8px;
    border-radius: 999px;
  }

  .news-actions {
    display: flex;
    gap: 6px;
  }

  .news-list {
    display: flex;
    flex-direction: column;
    gap: 8px;
  }

  .news-item {
    background: rgba(15, 23, 42, 0.72);
    border: 1px solid rgba(255, 255, 255, 0.06);
    border-left: 3px solid var(--accent);
    border-radius: 11px;
    padding: 9px 11px;
    display: flex;
    flex-direction: column;
    gap: 4px;
    cursor: pointer;
    transition: background 0.15s;
  }

  .news-item:active {
    background: rgba(30, 41, 59, 0.85);
  }

  .news-item.urgent {
    border-left-color: var(--maybe);
    background: rgba(245, 158, 11, 0.06);
  }

  .news-meta {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 8px;
    font-size: 0.71rem;
    color: var(--muted);
  }

  .news-tag {
    font-weight: 700;
    color: var(--accent);
  }

  .news-item.urgent .news-tag {
    color: var(--maybe);
  }

  .news-text {
    font-size: 0.8rem;
    color: var(--text);
    white-space: pre-wrap;
    word-break: break-word;
    display: -webkit-box;
    -webkit-line-clamp: 2;
    -webkit-box-orient: vertical;
    overflow: hidden;
  }

  .news-item.expanded .news-text {
    display: block;
    -webkit-line-clamp: unset;
  }

  .news-expand-hint {
    font-size: 0.68rem;
    color: var(--muted);
    margin-top: 2px;
  }

  .news-empty {
    font-size: 0.78rem;
    color: var(--muted);
    background: rgba(15, 23, 42, 0.5);
    border: 1px dashed #334155;
    border-radius: 10px;
    padding: 10px 12px;
  }

  .news-editor {
    display: none;
    flex-direction: column;
    gap: 8px;
    border-top: 1px solid var(--card-border);
    padding-top: 10px;
  }
  .news-editor.open { display: flex; }

  .news-textarea {
    width: 100%;
    min-height: 68px;
    resize: vertical;
    background: rgba(15, 23, 42, 0.9);
    border: 1px solid #334155;
    color: var(--text);
    border-radius: 10px;
    padding: 8px 10px;
    font-family: inherit;
    font-size: 0.82rem;
    outline: none;
  }

  .news-del-btn {
    background: transparent;
    border: none;
    color: var(--muted);
    font-size: 0.78rem;
    cursor: pointer;
    padding: 0 4px;
  }
  .news-del-btn:hover { color: #fca5a5; }

  .settings-panel {
    display: none;
    background: var(--card);
    backdrop-filter: blur(16px);
    -webkit-backdrop-filter: blur(16px);
    border: 1px solid var(--card-border);
    border-radius: 18px;
    padding: 14px;
    flex-direction: column;
    gap: 12px;
    animation: fadeIn 0.2s ease;
  }
  .settings-panel.open { display: flex; }

  .settings-panel label {
    font-size: 0.78rem;
    color: var(--muted);
    display: block;
    margin-bottom: 4px;
  }

  .setting-row {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 10px;
    padding: 8px 10px;
    background: rgba(15, 23, 42, 0.55);
    border: 1px solid rgba(255, 255, 255, 0.05);
    border-radius: 12px;
  }

  .setting-label {
    font-size: 0.83rem;
    font-weight: 600;
    color: var(--text);
  }

  .setting-sub {
    font-size: 0.72rem;
    color: var(--muted);
  }

  .switch {
    position: relative;
    display: inline-block;
    width: 44px;
    height: 24px;
    flex-shrink: 0;
  }

  .switch input {
    opacity: 0;
    width: 0;
    height: 0;
  }

  .slider {
    position: absolute;
    cursor: pointer;
    inset: 0;
    background: rgba(71, 85, 105, 0.7);
    border-radius: 999px;
    transition: 0.2s;
  }

  .slider:before {
    position: absolute;
    content: "";
    height: 18px;
    width: 18px;
    left: 3px;
    bottom: 3px;
    background: #fff;
    border-radius: 50%;
    transition: 0.2s;
  }

  .switch input:checked + .slider {
    background: linear-gradient(135deg, #0284c7, #38bdf8);
  }

  .switch input:checked + .slider:before {
    transform: translateX(20px);
  }

  .seg-ctrl {
    display: inline-flex;
    background: rgba(15, 23, 42, 0.9);
    border: 1px solid rgba(148, 163, 184, 0.2);
    border-radius: 10px;
    padding: 3px;
    gap: 2px;
  }

  .seg-btn {
    border: none;
    background: transparent;
    color: var(--muted);
    font-size: 0.76rem;
    font-weight: 700;
    padding: 5px 10px;
    border-radius: 7px;
    cursor: pointer;
    transition: all 0.15s;
  }

  .seg-btn.active {
    background: rgba(56, 189, 248, 0.22);
    color: #fff;
    box-shadow: inset 0 0 0 1px rgba(56, 189, 248, 0.4);
  }

  .footer {
    text-align: center;
    font-size: 0.72rem;
    color: var(--muted);
    padding: 4px 4px 0;
  }

  .watermark {
    text-align: center;
    font-size: 0.64rem;
    color: var(--muted);
    opacity: 0.35;
    letter-spacing: 0.04em;
    padding: 2px 4px 6px;
    user-select: none;
  }
</style>
</head>
<body>
<div class="drop-overlay" id="dropOverlay">
  📂 Відпусти файл schedule.json
  <span>Графіки та повідомлення завантажаться миттєво</span>
</div>

<div class="app">
  <div class="header">
    <div class="title-wrap">
      <h1><span class="bolt">⚡</span> Світло • Прилуки</h1>
      <div class="subtitle" id="clockSubtitle">Завантаження...</div>
    </div>
    <div class="header-actions">
      <button class="icon-btn" id="refreshBtn" title="Оновити з JSON"><span class="spin-icon">↻</span> Оновити</button>
      <button class="icon-btn" id="settingsBtn" title="Налаштування">⚙</button>
    </div>
  </div>

  <div class="settings-panel" id="settingsPanel">
    <div style="font-size:0.9rem;font-weight:700;">Налаштування віджета</div>

    <div class="setting-row">
      <div>
        <div class="setting-label">Стиль шкали 24 год</div>
        <div class="setting-sub">Лінія для порівняння або коло-циферблат</div>
      </div>
      <div class="seg-ctrl" id="viewModeCtrl">
        <button type="button" class="seg-btn" data-mode="line">Лінія</button>
        <button type="button" class="seg-btn" data-mode="circle">Коло</button>
      </div>
    </div>

    <div class="setting-row">
      <div>
        <div class="setting-label">Показувати 2-гу чергу</div>
        <div class="setting-sub">Вимкни, якщо потрібна лише одна картка</div>
      </div>
      <label class="switch">
        <input type="checkbox" id="showSecondQueueToggle">
        <span class="slider"></span>
      </label>
    </div>

    <div class="file-drop">
      <div class="file-drop-text"><b>Імпорт з файлу</b><br>Обери або перетягни <code>schedule.json</code> на сторінку</div>
      <button type="button" class="small-btn primary" id="importJsonBtn">📂 Обрати JSON</button>
      <input type="file" id="importJsonFile" accept=".json,application/json" style="display:none;">
    </div>

    <div>
      <label for="jsonUrlInput">Пряме посилання на raw JSON (schedule.json):</label>
      <input type="text" id="jsonUrlInput" class="range-input" placeholder="https://raw.githubusercontent.com/.../schedule.json">
    </div>
    <div style="font-size:0.74rem;color:var(--muted);">
      Посилання можна вшити прямо у файл (змінна <b>DEFAULT_JSON_URL</b> на початку скрипта) — тоді достатньо просто перекинути HTML кому завгодно, і він сам підтягне графіки.
    </div>
    <div class="editor-actions">
      <button class="small-btn" id="clearAllBtn">Скинути все</button>
      <button class="small-btn primary" id="saveSettingsBtn">Зберегти</button>
    </div>
  </div>

  <div class="notice" id="noticeBox"></div>

  <div class="tabs">
    <button class="tab-btn active" data-day="today">Сьогодні</button>
    <button class="tab-btn" data-day="tomorrow">Завтра</button>
  </div>

  <div id="cardsContainer" style="display:flex;flex-direction:column;gap:12px;"></div>

  <div class="news-card" id="newsCard">
    <div class="news-header" id="newsToggleHeader">
      <div class="news-title">
        📢 Зміни з каналу
        <span class="news-count" id="newsCountBadge">0</span>
      </div>
      <span class="chevron">▾</span>
    </div>

    <div class="news-body">
      <div class="news-toolbar">
        <span class="news-badge">@CHERNIGIVOBLENERGO</span>
        <div class="news-actions">
          <a class="small-btn" href="https://t.me/s/chernigivoblenergo" target="_blank" rel="noopener">↗ Канал</a>
          <button type="button" class="small-btn" id="toggleNewsEditorBtn">+ Нотатка</button>
        </div>
      </div>

      <div class="news-list" id="newsList"></div>

      <div class="news-editor" id="newsEditor">
        <div class="editor-help">Встав текст повідомлення про зміну графіка (збережеться локально):</div>
        <textarea class="news-textarea" id="newsInput" placeholder="Наприклад: З 14:00 до 17:00 додаткові відключення для черги 1.1..."></textarea>
        <div class="editor-actions">
          <button type="button" class="small-btn" id="cancelNewsBtn">Скасувати</button>
          <button type="button" class="small-btn primary" id="addNewsBtn">Зберегти</button>
        </div>
      </div>
    </div>
  </div>

  <div class="footer" id="footerInfo">
    Автономний віджет • Чернігівська обл., Прилуки
  </div>
  <div class="watermark">by Polo</div>
</div>

<script>
(() => {
  const DEFAULT_JSON_URL = "https://raw.githubusercontent.com/polomarchuk93/svitlo-pryluky/main/schedule.json";

  const QUEUES = ["1.1","1.2","2.1","2.2","3.1","3.2","4.1","4.2","5.1","5.2","6.1","6.2"];
  const STORAGE_KEY = "svitlo_pryluky_v2";
  const PREV_KEY = "svitlo_pryluky_v1";

  function emptySchedule() {
    return new Array(48).fill(0);
  }

  function defaultState() {
    return {
      selectedQueues: ["1.1", "2.1"],
      showSecondQueue: true,
      viewMode: "line",
      jsonUrl: DEFAULT_JSON_URL,
      lastUpdated: null,
      newsOpen: false,
      schedules: { today: {}, tomorrow: {} },
      messages: []
    };
  }

  let state = loadState();
  let activeDay = "today";
  let openEditors = {};
  let selectedSlots = {};
  let expandedNewsIds = new Set();
  let showAllMessages = false;

  function loadState() {
    try {
      const raw = localStorage.getItem(STORAGE_KEY) || localStorage.getItem(PREV_KEY);
      if (!raw) return defaultState();
      const parsed = JSON.parse(raw);
      return {
        ...defaultState(),
        ...parsed,
        jsonUrl: (parsed.jsonUrl && parsed.jsonUrl.trim()) ? parsed.jsonUrl.trim() : DEFAULT_JSON_URL,
        selectedQueues: Array.isArray(parsed.selectedQueues) && parsed.selectedQueues.length === 2
          ? parsed.selectedQueues
          : ["1.1", "2.1"],
        showSecondQueue: parsed.showSecondQueue !== undefined ? !!parsed.showSecondQueue : true,
        viewMode: parsed.viewMode === "circle" ? "circle" : "line",
        newsOpen: !!parsed.newsOpen,
        schedules: {
          today: parsed.schedules?.today || {},
          tomorrow: parsed.schedules?.tomorrow || {}
        },
        messages: Array.isArray(parsed.messages) ? parsed.messages : []
      };
    } catch {
      return defaultState();
    }
  }

  function saveState() {
    try {
      localStorage.setItem(STORAGE_KEY, JSON.stringify(state));
    } catch {}
  }

  function isBeforeToday(val) {
    if (!val) return false;
    const raw = String(val).trim();
    const now = new Date();
    const todayStart = new Date(now.getFullYear(), now.getMonth(), now.getDate()).getTime();
    let d = null;

    if (/^\d{4}-\d{2}-\d{2}/.test(raw)) {
      const m = raw.match(/^(\d{4})-(\d{2})-(\d{2})/);
      d = new Date(+m[1], +m[2] - 1, +m[3]);
    } else if (/^\d{1,2}\.\d{1,2}/.test(raw)) {
      const m = raw.match(/^(\d{1,2})\.(\d{1,2})(?:\.(\d{4}))?/);
      const y = m[3] ? +m[3] : now.getFullYear();
      d = new Date(y, +m[2] - 1, +m[1]);
      if (!m[3] && d.getTime() > todayStart + 86400000) d.setFullYear(y - 1);
    }

    return d ? d.getTime() < todayStart : false;
  }

  function getSchedule(day, queue) {
    let targetDay = day;
    if (isBeforeToday(state.lastUpdated)) {
      if (day === "today") targetDay = "tomorrow";
      else return emptySchedule();
    }
    const arr = state.schedules[targetDay]?.[queue];
    if (Array.isArray(arr) && arr.length === 48) return arr;
    return emptySchedule();
  }

  function setSchedule(day, queue, arr) {
    if (!state.schedules[day]) state.schedules[day] = {};
    state.schedules[day][queue] = arr;
    saveState();
  }

  function pad(n) {
    return String(n).padStart(2, "0");
  }

  function nowStamp() {
    const d = new Date();
    return `${pad(d.getDate())}.${pad(d.getMonth() + 1)} ${pad(d.getHours())}:${pad(d.getMinutes())}`;
  }

  function slotToTime(slotIdx) {
    const totalMin = slotIdx * 30;
    return `${pad(Math.floor(totalMin / 60))}:${pad(totalMin % 60)}`;
  }

  function parseRangesToSchedule(text) {
    const arr = emptySchedule();
    if (!text || !text.trim()) return arr;
    const normalized = text.replace(/–|—/g, "-").replace(/;/g, ",");
    const parts = normalized.split(/[\s,]+/).filter(Boolean);
    for (const part of parts) {
      const m = part.match(/^(\d{1,2})(?::(\d{2}))?-(\d{1,2})(?::(\d{2}))?$/);
      if (!m) continue;
      const h1 = parseInt(m[1], 10);
      const min1 = m[2] ? parseInt(m[2], 10) : 0;
      const h2 = parseInt(m[3], 10);
      const min2 = m[4] ? parseInt(m[4], 10) : 0;
      if (!(h2 === 24 && min2 === 0) && (h1 < 0 || h1 > 23 || h2 < 0 || h2 > 24)) continue;
      const startSlot = Math.max(0, Math.min(48, Math.floor((h1 * 60 + min1) / 30)));
      const endSlot = Math.max(0, Math.min(48, Math.ceil((h2 * 60 + min2) / 30)));
      for (let i = startSlot; i < endSlot; i++) arr[i] = 1;
    }
    return arr;
  }

  function scheduleToRangesMeta(arr) {
    const ranges = [];
    let i = 0;
    while (i < 48) {
      if (arr[i] === 1) {
        const start = i;
        while (i < 48 && arr[i] === 1) i++;
        ranges.push({ start, end: i, label: `${slotToTime(start)}–${slotToTime(i)}` });
      } else {
        i++;
      }
    }
    return ranges;
  }

  function scheduleToInputText(arr) {
    return scheduleToRangesMeta(arr).map(r => r.label.replace("–", "-")).join(", ");
  }

  function formatDuration(minutes, withPrefix = true) {
    if (minutes <= 0) return "зараз";
    const h = Math.floor(minutes / 60);
    const m = minutes % 60;
    const prefix = withPrefix ? "через " : "";
    if (h === 0) return `${prefix}${m} хв`;
    if (m === 0) return `${prefix}${h} год`;
    return `${prefix}${h} год ${m} хв`;
  }

  function isUrgentText(text) {
    return /аварійн|змін|термінов|додатков|скасован|перенесен|увага|оновлен|гав|сгав/i.test(text || "");
  }

  function escapeHtml(str) {
    return String(str || "")
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;")
      .replace(/'/g, "&#39;");
  }

  function getStatusInfo(queue) {
    const now = new Date();
    const curMin = now.getHours() * 60 + now.getMinutes();
    const curSlot = Math.floor(curMin / 30);

    const todayArr = getSchedule("today", queue);
    const tomorrowArr = getSchedule("tomorrow", queue);

    if (activeDay === "tomorrow") {
      const ranges = scheduleToRangesMeta(tomorrowArr);
      return {
        pillClass: ranges.length ? "maybe" : "on",
        cardState: ranges.length ? "state-maybe" : "state-on",
        pillText: ranges.length ? `Відключень: ${ranges.length}` : "Без відключень",
        mainText: ranges.length ? `Перше вимкн.: ${slotToTime(ranges[0].start)}` : "Світло весь день",
        subText: ranges.length ? "Графік на завтра" : "Офіційних вимкнень не внесено",
        countdown: "",
        progress: null,
        curSlot: -1,
        nextTimeShort: ranges.length ? slotToTime(ranges[0].start) : "—"
      };
    }

    const curState = todayArr[curSlot];
    const isOff = curState === 1;
    const isMaybe = curState === 2;

    let startSlot = curSlot;
    while (startSlot > 0 && todayArr[startSlot - 1] === curState) startSlot--;

    let nextSlotOffset = -1;
    let targetState = null;
    for (let idx = curSlot + 1; idx < 48; idx++) {
      if (todayArr[idx] !== curState) {
        nextSlotOffset = idx;
        targetState = todayArr[idx];
        break;
      }
    }

    let minToChange = null;
    let nextTimeText = "";
    let nextTimeShort = "";
    let progress = null;

    if (nextSlotOffset !== -1) {
      minToChange = nextSlotOffset * 30 - curMin;
      nextTimeText = slotToTime(nextSlotOffset);
      nextTimeShort = nextTimeText;
      const totalBlockMin = (nextSlotOffset - startSlot) * 30;
      const elapsedMin = curMin - startSlot * 30;
      if (totalBlockMin > 0) {
        progress = Math.max(0, Math.min(100, (elapsedMin / totalBlockMin) * 100));
      }
    } else {
      for (let idx = 0; idx < 48; idx++) {
        if (tomorrowArr[idx] !== curState) {
          minToChange = (48 - curSlot) * 30 + idx * 30 - (curMin % 30);
          nextTimeText = `завтра ${slotToTime(idx)}`;
          nextTimeShort = slotToTime(idx);
          targetState = tomorrowArr[idx];
          break;
        }
      }
    }

    if (minToChange === null) {
      return {
        pillClass: isOff ? "off" : (isMaybe ? "maybe" : "on"),
        cardState: isOff ? "state-off" : (isMaybe ? "state-maybe" : "state-on"),
        pillText: isOff ? "Світла немає" : (isMaybe ? "Можливе вимкн." : "Світло є"),
        mainText: isOff ? "Поки без часу увімкнення" : "Сьогодні без відключень",
        subText: "За поточним графіком",
        countdown: "",
        progress: null,
        curSlot,
        nextTimeShort: "—"
      };
    }

    let mainText = "";
    if (isOff && targetState === 0) mainText = `Увімкн. о ${nextTimeText}`;
    else if (!isOff && targetState === 1) mainText = `Вимкн. о ${nextTimeText}`;
    else if (targetState === 2) mainText = `Можливе вимкн. о ${nextTimeText}`;
    else mainText = `Зміна о ${nextTimeText}`;

    return {
      pillClass: isOff ? "off" : (isMaybe ? "maybe" : "on"),
      cardState: isOff ? "state-off" : (isMaybe ? "state-maybe" : "state-on"),
      pillText: isOff ? "Світла немає" : (isMaybe ? "Можливе вимкн." : "Світло є"),
      mainText,
      subText: isOff ? "Триває відключення" : "Електропостачання активне",
      countdown: formatDuration(minToChange),
      progress,
      curSlot,
      nextTimeShort
    };
  }

  function showNotice(msg, isError = false) {
    const box = document.getElementById("noticeBox");
    if (!msg) {
      box.className = "notice";
      box.textContent = "";
      return;
    }
    box.className = "notice show" + (isError ? " error" : "");
    box.textContent = msg;
  }

  function updateClock() {
    const now = new Date();
    const days = ["Нд","Пн","Вт","Ср","Чт","Пт","Сб"];
    const dStr = `${days[now.getDay()]}, ${pad(now.getDate())}.${pad(now.getMonth()+1)}.${now.getFullYear()}`;
    const tStr = `${pad(now.getHours())}:${pad(now.getMinutes())}`;
    document.getElementById("clockSubtitle").textContent = `${dStr} • ${tStr}`;
  }

  function formatSourceUpdated(val) {
    if (!val) return "";
    const raw = String(val).trim();
    if (!raw) return "";
    if (/^\d{4}-\d{2}-\d{2}[T ]\d{2}:\d{2}/.test(raw)) {
      const d = new Date(raw.replace(" ", "T"));
      if (!isNaN(d.getTime())) {
        return `${pad(d.getDate())}.${pad(d.getMonth() + 1)} ${pad(d.getHours())}:${pad(d.getMinutes())}`;
      }
    }
    return raw;
  }

  function updateFooter() {
    const f = document.getElementById("footerInfo");
    const label = formatSourceUpdated(state.lastUpdated);
    if (!label) {
      f.textContent = "Автономний віджет • Чернігівська обл., Прилуки";
      return;
    }
    f.textContent = `Дані від: ${label} • Прилуки`;
  }

  function slotStatusLabel(s1, s2) {
    if (s1 === 1 && s2 === 1) return "Світла немає";
    if (s1 === 1 && s2 === 0) return "Немає перші 30 хв";
    if (s1 === 0 && s2 === 1) return "Немає другі 30 хв";
    if (s1 === 2 || s2 === 2) return "Можливе відключення";
    return "Світло є";
  }

  function renderTimeline(arr, showNowLine, cardIdx) {
    const selectedHour = selectedSlots[`${cardIdx}_${activeDay}`];
    let html = `<div class="timeline">`;
    for (let h = 0; h < 24; h++) {
      const s1 = arr[h * 2];
      const s2 = arr[h * 2 + 1];
      let cls = "slot";
      if (s1 === 1 && s2 === 1) cls += " off";
      else if (s1 === 1 && s2 === 0) cls += " half-first-off";
      else if (s1 === 0 && s2 === 1) cls += " half-second-off";
      else if (s1 === 2 || s2 === 2) cls += " maybe";
      if (selectedHour === h) cls += " selected";
      html += `<div class="${cls}" data-tl-hour="${h}" title="${pad(h)}:00–${pad(h+1)}:00"></div>`;
    }
    if (showNowLine) {
      const now = new Date();
      const pct = ((now.getHours() * 60 + now.getMinutes()) / 1440) * 100;
      html += `<div class="now-line" style="left:${pct.toFixed(2)}%;"></div>`;
    }
    html += `</div>
      <div class="time-ticks">
        <span>00</span><span>04</span><span>08</span><span>12</span><span>16</span><span>20</span><span>24</span>
      </div>`;

    if (selectedHour !== undefined && selectedHour >= 0 && selectedHour < 24) {
      const s1 = arr[selectedHour * 2];
      const s2 = arr[selectedHour * 2 + 1];
      html += `<div class="slot-tooltip show">
        <span><b>${pad(selectedHour)}:00–${pad(selectedHour + 1)}:00</b></span>
        <span>${slotStatusLabel(s1, s2)}</span>
      </div>`;
    }
    return html;
  }

  function polarToCartesian(cx, cy, r, angleDeg) {
    const rad = ((angleDeg - 90) * Math.PI) / 180;
    return { x: cx + r * Math.cos(rad), y: cy + r * Math.sin(rad) };
  }

  function arcPath(cx, cy, r, startDeg, endDeg) {
    const p1 = polarToCartesian(cx, cy, r, startDeg);
    const p2 = polarToCartesian(cx, cy, r, endDeg);
    const largeArc = endDeg - startDeg > 180 ? 1 : 0;
    return `M ${p1.x.toFixed(2)} ${p1.y.toFixed(2)} A ${r} ${r} 0 ${largeArc} 1 ${p2.x.toFixed(2)} ${p2.y.toFixed(2)}`;
  }

  function stateColor(s) {
    if (s === 1) return "#ef4444";
    if (s === 2) return "#f59e0b";
    return "#10b981";
  }

  function renderCircleDial(arr, showNowLine, cardIdx, info) {
    const cx = 120, cy = 120, r = 84;
    const strokeW = 18;
    const gapDeg = 0.8;
    const selectedHour = selectedSlots[`${cardIdx}_${activeDay}`];

    let segs = "";
    for (let s = 0; s < 48; s++) {
      const h = Math.floor(s / 2);
      const startDeg = s * 7.5 + gapDeg / 2;
      const endDeg = (s + 1) * 7.5 - gapDeg / 2;
      const col = stateColor(arr[s]);
      const isSel = selectedHour === h;
      const op = arr[s] === 1 ? 0.9 : 0.72;
      segs += `<path class="dial-seg ${isSel ? "selected" : ""}" data-tl-hour="${h}" d="${arcPath(cx, cy, r, startDeg, endDeg)}" fill="none" stroke="${col}" stroke-width="${isSel ? strokeW + 3 : strokeW}" stroke-linecap="butt" opacity="${op}" />`;
    }

    const labels = [
      { h: 0, text: "00" },
      { h: 3, text: "03" },
      { h: 6, text: "06" },
      { h: 9, text: "09" },
      { h: 12, text: "12" },
      { h: 15, text: "15" },
      { h: 18, text: "18" },
      { h: 21, text: "21" },
    ];
    let ticks = "";
    labels.forEach(lb => {
      const pos = polarToCartesian(cx, cy, r + 22, lb.h * 15);
      ticks += `<text class="dial-tick-text" x="${pos.x.toFixed(1)}" y="${pos.y.toFixed(1)}">${lb.text}</text>`;
    });

    let nowMarker = "";
    if (showNowLine) {
      const now = new Date();
      const angle = ((now.getHours() * 60 + now.getMinutes()) / 1440) * 360;
      const pInner = polarToCartesian(cx, cy, r - 12, angle);
      const pOuter = polarToCartesian(cx, cy, r + 12, angle);
      const pDot = polarToCartesian(cx, cy, r, angle);
      nowMarker = `
        <line x1="${pInner.x.toFixed(1)}" y1="${pInner.y.toFixed(1)}" x2="${pOuter.x.toFixed(1)}" y2="${pOuter.y.toFixed(1)}" stroke="#ffffff" stroke-width="2.5" stroke-linecap="round" style="filter:drop-shadow(0 0 4px #fff);" />
        <circle cx="${pDot.x.toFixed(1)}" cy="${pDot.y.toFixed(1)}" r="3.5" fill="#ffffff" />
      `;
    }

    let centerLine1 = info.nextTimeShort;
    let centerLine2 = info.pillText;
    let centerLine3 = info.countdown || "";
    if (selectedHour !== undefined && selectedHour >= 0 && selectedHour < 24) {
      const s1 = arr[selectedHour * 2];
      const s2 = arr[selectedHour * 2 + 1];
      centerLine1 = `${pad(selectedHour)}:00`;
      centerLine2 = slotStatusLabel(s1, s2);
      centerLine3 = `до ${pad(selectedHour + 1)}:00`;
    }

    let html = `<div class="dial-wrap">
      <svg class="dial-svg" viewBox="0 0 240 240" aria-label="Кругова шкала 24 год">
        <circle cx="${cx}" cy="${cy}" r="${r}" fill="none" stroke="rgba(15,23,42,0.85)" stroke-width="${strokeW + 4}" />
        ${segs}
        ${ticks}
        ${nowMarker}
        <text class="dial-center-sub" x="${cx}" y="${cy - 18}">${escapeHtml(centerLine2)}</text>
        <text class="dial-center-main" x="${cx}" y="${cy + 5}">${escapeHtml(centerLine1)}</text>
        ${centerLine3 ? `<text class="dial-center-accent" x="${cx}" y="${cy + 25}">${escapeHtml(centerLine3)}</text>` : ""}
      </svg>
    </div>`;

    if (selectedHour !== undefined && selectedHour >= 0 && selectedHour < 24) {
      const s1 = arr[selectedHour * 2];
      const s2 = arr[selectedHour * 2 + 1];
      html += `<div class="slot-tooltip show">
        <span><b>${pad(selectedHour)}:00–${pad(selectedHour + 1)}:00</b></span>
        <span>${slotStatusLabel(s1, s2)}</span>
      </div>`;
    }
    return html;
  }

  function renderNews() {
    const newsCard = document.getElementById("newsCard");
    newsCard.classList.toggle("open", !!state.newsOpen);

    const listEl = document.getElementById("newsList");
    const badgeEl = document.getElementById("newsCountBadge");
    const msgs = Array.isArray(state.messages) ? state.messages : [];
    badgeEl.textContent = String(msgs.length);

    if (!msgs.length) {
      listEl.innerHTML = `<div class="news-empty">
        Поки немає текстових повідомлень про зміни. Натисни <b>«↗ Канал»</b> або <b>«+ Нотатка»</b>.
      </div>`;
      return;
    }

    const visible = showAllMessages ? msgs : msgs.slice(0, 4);
    listEl.innerHTML = visible.map(m => {
      const urgent = !!m.urgent || isUrgentText(m.text);
      const tag = m.source === "manual" ? "Нотатка" : "@CHERNIGIVOBLENERGO";
      const timeText = escapeHtml(m.time || "");
      const isExpanded = expandedNewsIds.has(String(m.id));
      const isLong = String(m.text || "").length > 120;
      return `<div class="news-item ${urgent ? "urgent" : ""} ${isExpanded ? "expanded" : ""}" data-news-id="${escapeHtml(m.id)}">
        <div class="news-meta">
          <span><span class="news-tag">${tag}</span>${timeText ? " • " + timeText : ""}</span>
          <button type="button" class="news-del-btn" data-del-id="${escapeHtml(m.id)}" title="Видалити">✕</button>
        </div>
        <div class="news-text">${escapeHtml(m.text)}</div>
        ${isLong ? `<div class="news-expand-hint">${isExpanded ? "Згорнути" : "Торкнись, щоб читати повністю"}</div>` : ""}
      </div>`;
    }).join("");

    if (msgs.length > 4) {
      const btn = document.createElement("button");
      btn.type = "button";
      btn.className = "small-btn";
      btn.style.alignSelf = "flex-start";
      btn.textContent = showAllMessages ? "Згорнути список" : `Показати ще (${msgs.length - 4})`;
      btn.addEventListener("click", (e) => {
        e.stopPropagation();
        showAllMessages = !showAllMessages;
        renderNews();
      });
      listEl.appendChild(btn);
    }

    listEl.querySelectorAll(".news-item").forEach(item => {
      item.addEventListener("click", () => {
        const id = item.dataset.newsId;
        if (expandedNewsIds.has(id)) expandedNewsIds.delete(id);
        else expandedNewsIds.add(id);
        renderNews();
      });
    });

    listEl.querySelectorAll("[data-del-id]").forEach(btn => {
      btn.addEventListener("click", (e) => {
        e.stopPropagation();
        const id = btn.dataset.delId;
        state.messages = state.messages.filter(x => String(x.id) !== String(id));
        saveState();
        renderNews();
      });
    });
  }

  function syncSettingsUI() {
    document.getElementById("showSecondQueueToggle").checked = !!state.showSecondQueue;
    document.querySelectorAll("#viewModeCtrl .seg-btn").forEach(btn => {
      btn.classList.toggle("active", btn.dataset.mode === state.viewMode);
    });
  }

  function renderCards() {
    const container = document.getElementById("cardsContainer");
    container.innerHTML = "";

    const visibleQueues = state.showSecondQueue
      ? state.selectedQueues
      : [state.selectedQueues[0]];

    visibleQueues.forEach((queue, idx) => {
      const arr = getSchedule(activeDay, queue);
      const info = getStatusInfo(queue);
      const rangesMeta = scheduleToRangesMeta(arr);
      const isOpen = !!openEditors[`${idx}_${activeDay}`];

      const offMinutes = arr.filter(x => x === 1).length * 30;
      const onMinutes = 1440 - offMinutes;

      const card = document.createElement("div");
      card.className = `card ${info.cardState}`;

      const optionsHtml = QUEUES.map(q =>
        `<option value="${q}" ${q === queue ? "selected" : ""}>Черга ${q}</option>`
      ).join("");

      const chipsHtml = rangesMeta.length
        ? rangesMeta.map(r => {
            const isNow = activeDay === "today" && info.curSlot >= r.start && info.curSlot < r.end;
            return `<span class="interval-chip ${isNow ? "active-now" : ""}">${isNow ? '<span class="chip-dot"></span>' : ""}${r.label}</span>`;
          }).join("")
        : `<span class="interval-chip none">Відключень не заплановано</span>`;

      let hourBtns = "";
      for (let h = 0; h < 24; h++) {
        const isHourOff = arr[h * 2] === 1 && arr[h * 2 + 1] === 1;
        hourBtns += `<button type="button" class="hour-btn ${isHourOff ? "off" : ""}" data-hour="${h}">${pad(h)}:00</button>`;
      }

      const progressHtml = info.progress !== null
        ? `<div class="progress-track"><div class="progress-fill ${info.pillClass}" style="width:${info.progress.toFixed(1)}%;"></div></div>`
        : "";

      const chartHtml = state.viewMode === "circle"
        ? renderCircleDial(arr, activeDay === "today", idx, info)
        : renderTimeline(arr, activeDay === "today", idx);

      card.innerHTML = `
        <div class="card-top">
          <select class="queue-select" data-slot="${idx}">
            ${optionsHtml}
          </select>
          <div class="status-pill ${info.pillClass}">
            <span class="dot"></span>${info.pillText}
          </div>
        </div>

        <div class="next-info">
          <div class="next-row">
            <div>
              <div class="next-main">${info.mainText}</div>
              <div class="next-sub">${info.subText}</div>
            </div>
            ${info.countdown ? `<div class="countdown">${info.countdown}</div>` : ""}
          </div>
          ${progressHtml}
        </div>

        <div class="timeline-wrap">
          ${chartHtml}
          <div class="day-summary">
            <span>Без світла: <span class="sum-off">${formatDuration(offMinutes, false)}</span></span>
            <span>Зі світлом: <span class="sum-on">${formatDuration(onMinutes, false)}</span></span>
          </div>
        </div>

        <div class="intervals-row">
          ${chipsHtml}
        </div>

        <div class="card-footer">
          <button type="button" class="small-btn edit-toggle-btn" data-idx="${idx}">
            ${isOpen ? "Закрити редактор" : "✎ Змінити графік"}
          </button>
        </div>

        <div class="editor ${isOpen ? "open" : ""}" data-editor="${idx}">
          <div class="editor-help">Натискай на години або впиши інтервали (<b>08:00-11:30, 16:00-19:00</b>):</div>
          <div class="hour-grid">${hourBtns}</div>
          <input type="text" class="range-input" data-range-input="${idx}" value="${scheduleToInputText(arr)}" placeholder="08:00-11:30, 16:00-19:00">
          <div class="editor-actions">
            <button type="button" class="small-btn clear-q-btn" data-idx="${idx}">Очистити день</button>
            <button type="button" class="small-btn primary apply-range-btn" data-idx="${idx}">Застосувати текст</button>
          </div>
        </div>
      `;

      card.querySelector(".queue-select").addEventListener("change", (e) => {
        state.selectedQueues[idx] = e.target.value;
        saveState();
        renderCards();
      });

      card.querySelectorAll("[data-tl-hour]").forEach(slotEl => {
        slotEl.addEventListener("click", () => {
          const h = parseInt(slotEl.dataset.tlHour, 10);
          const key = `${idx}_${activeDay}`;
          selectedSlots[key] = selectedSlots[key] === h ? undefined : h;
          renderCards();
        });
      });

      card.querySelector(".edit-toggle-btn").addEventListener("click", () => {
        const key = `${idx}_${activeDay}`;
        openEditors[key] = !openEditors[key];
        renderCards();
      });

      card.querySelectorAll(".hour-btn").forEach(btn => {
        btn.addEventListener("click", () => {
          const h = parseInt(btn.dataset.hour, 10);
          const cur = [...getSchedule(activeDay, state.selectedQueues[idx])];
          const turnOff = !(cur[h * 2] === 1 && cur[h * 2 + 1] === 1);
          cur[h * 2] = turnOff ? 1 : 0;
          cur[h * 2 + 1] = turnOff ? 1 : 0;
          setSchedule(activeDay, state.selectedQueues[idx], cur);
          state.lastUpdated = nowStamp();
          saveState();
          renderCards();
          updateFooter();
        });
      });

      card.querySelector(".apply-range-btn").addEventListener("click", () => {
        const txt = card.querySelector(`[data-range-input="${idx}"]`).value;
        const parsed = parseRangesToSchedule(txt);
        setSchedule(activeDay, state.selectedQueues[idx], parsed);
        state.lastUpdated = nowStamp();
        saveState();
        showNotice(`Графік для черги ${state.selectedQueues[idx]} (${activeDay === "today" ? "сьогодні" : "завтра"}) оновлено.`);
        renderCards();
        updateFooter();
      });

      card.querySelector(".clear-q-btn").addEventListener("click", () => {
        setSchedule(activeDay, state.selectedQueues[idx], emptySchedule());
        state.lastUpdated = nowStamp();
        saveState();
        renderCards();
        updateFooter();
      });

      container.appendChild(card);
    });
  }

  function extractMessagesFromJson(data) {
    if (!data || typeof data !== "object") return [];
    const rawList = data.messages || data.notes || data.updates || data.alerts || data.channelMessages || null;
    const result = [];
    if (Array.isArray(rawList)) {
      rawList.forEach((item, i) => {
        if (typeof item === "string" && item.trim()) {
          result.push({
            id: `json_${i}_${item.length}`,
            text: item.trim(),
            time: data.updated || nowStamp(),
            source: "json",
            urgent: isUrgentText(item)
          });
        } else if (item && typeof item === "object" && (item.text || item.message)) {
          const txt = String(item.text || item.message).trim();
          if (!txt) return;
          result.push({
            id: item.id || `json_${i}_${txt.length}`,
            text: txt,
            time: item.time || item.date || data.updated || "",
            source: "json",
            urgent: item.urgent !== undefined ? !!item.urgent : isUrgentText(txt)
          });
        }
      });
    } else if (typeof data.message === "string" && data.message.trim()) {
      result.push({
        id: "json_single_msg",
        text: data.message.trim(),
        time: data.updated || nowStamp(),
        source: "json",
        urgent: isUrgentText(data.message)
      });
    } else if (typeof data.note === "string" && data.note.trim()) {
      result.push({
        id: "json_single_note",
        text: data.note.trim(),
        time: data.updated || nowStamp(),
        source: "json",
        urgent: isUrgentText(data.note)
      });
    }
    return result;
  }

  function tryApplyJsonData(data) {
    let applied = false;

    if (data && data.fact && data.fact.data && typeof data.fact.data === "object") {
      const keys = Object.keys(data.fact.data).sort();
      const mapDay = (dayObj, dayName) => {
        if (!dayObj || typeof dayObj !== "object") return;
        for (const [qKey, hoursObj] of Object.entries(dayObj)) {
          const cleanQ = qKey.replace(/^GPV/i, "").trim();
          if (!QUEUES.includes(cleanQ) || typeof hoursObj !== "object") continue;
          const arr = emptySchedule();
          for (const [hKey, val] of Object.entries(hoursObj)) {
            const h = parseInt(hKey, 10) - 1;
            if (h < 0 || h > 23) continue;
            const v = String(val).toLowerCase();
            if (v === "no" || v === "off" || v === "0") { arr[h * 2] = 1; arr[h * 2 + 1] = 1; }
            else if (v === "first") { arr[h * 2] = 1; arr[h * 2 + 1] = 0; }
            else if (v === "second") { arr[h * 2] = 0; arr[h * 2 + 1] = 1; }
            else if (v === "maybe" || v === "mfirst" || v === "msecond") { arr[h * 2] = 2; arr[h * 2 + 1] = 2; }
          }
          setSchedule(dayName, cleanQ, arr);
          applied = true;
        }
      };
      if (keys[0]) mapDay(data.fact.data[keys[0]], "today");
      if (keys[1]) mapDay(data.fact.data[keys[1]], "tomorrow");
    }

    if (!applied && (data.today || data.tomorrow)) {
      ["today", "tomorrow"].forEach(dayName => {
        if (!data[dayName] || typeof data[dayName] !== "object") return;
        for (const [qKey, val] of Object.entries(data[dayName])) {
          if (!QUEUES.includes(qKey)) continue;
          const txt = Array.isArray(val) ? val.join(", ") : String(val || "");
          setSchedule(dayName, qKey, parseRangesToSchedule(txt));
          applied = true;
        }
      });
    }

    const incomingMsgs = extractMessagesFromJson(data);
    if (incomingMsgs.length) {
      const manualMsgs = state.messages.filter(m => m.source === "manual");
      state.messages = [...incomingMsgs, ...manualMsgs];
      applied = true;
    }

    if (applied) {
      const srcTime = (data && data.fact && data.fact.update)
        || (data && (data.updated || data.lastUpdated || data.last_updated || data.updatedAt))
        || null;
      state.lastUpdated = srcTime ? String(srcTime).trim() : null;
    }

    return applied;
  }

  function importJsonFile(file) {
    if (!file) return;
    const reader = new FileReader();
    reader.onload = () => {
      try {
        const json = JSON.parse(String(reader.result || ""));
        const ok = tryApplyJsonData(json);
        if (!ok) {
          showNotice("Файл прочитано, але формат JSON не розпізнано.", true);
          return;
        }
        saveState();
        showNotice(`Імпортовано з файлу: ${file.name}`);
        renderCards();
        renderNews();
        updateFooter();
      } catch {
        showNotice("Помилка читання JSON. Перевір, чи це коректний файл schedule.json.", true);
      }
    };
    reader.onerror = () => showNotice("Не вдалося прочитати файл.", true);
    reader.readAsText(file, "utf-8");
  }

  async function fetchOnlineSchedule(silent = false) {
    const rawUrl = (state.jsonUrl || "").trim();
    if (!rawUrl) {
      if (!silent) showNotice("Вкажи посилання в налаштуваннях (⚙), обери файл JSON або впиши DEFAULT_JSON_URL у код.");
      return;
    }
    const refreshBtn = document.getElementById("refreshBtn");
    refreshBtn.classList.add("loading");
    if (!silent) showNotice("Завантаження графіка та повідомлень...");
    try {
      const sep = rawUrl.includes("?") ? "&" : "?";
      const resp = await fetch(`${rawUrl}${sep}t=${Date.now()}`, { cache: "no-store" });
      if (!resp.ok) throw new Error(`HTTP ${resp.status}`);
      const json = await resp.json();
      const ok = tryApplyJsonData(json);
      if (!ok) {
        if (!silent) showNotice("Файл завантажився, але формат JSON не розпізнано.", true);
        return;
      }
      saveState();
      if (!silent) showNotice("Графік і повідомлення успішно оновлено.");
      renderCards();
      renderNews();
      updateFooter();
    } catch {
      if (!silent) showNotice("Не вдалося завантажити онлайн-дані. Показую збережені.", true);
    } finally {
      refreshBtn.classList.remove("loading");
    }
  }

  const dropOverlay = document.getElementById("dropOverlay");
  let dragDepth = 0;

  window.addEventListener("dragenter", (e) => {
    e.preventDefault();
    dragDepth++;
    dropOverlay.classList.add("show");
  });

  window.addEventListener("dragover", (e) => {
    e.preventDefault();
  });

  window.addEventListener("dragleave", (e) => {
    e.preventDefault();
    dragDepth = Math.max(0, dragDepth - 1);
    if (dragDepth === 0) dropOverlay.classList.remove("show");
  });

  window.addEventListener("drop", (e) => {
    e.preventDefault();
    dragDepth = 0;
    dropOverlay.classList.remove("show");
    const file = e.dataTransfer?.files?.[0];
    if (file) importJsonFile(file);
  });

  document.querySelectorAll(".tab-btn").forEach(btn => {
    btn.addEventListener("click", () => {
      document.querySelectorAll(".tab-btn").forEach(b => b.classList.remove("active"));
      btn.classList.add("active");
      activeDay = btn.dataset.day;
      selectedSlots = {};
      renderCards();
    });
  });

  document.getElementById("refreshBtn").addEventListener("click", () => fetchOnlineSchedule(false));

  document.getElementById("settingsBtn").addEventListener("click", () => {
    const panel = document.getElementById("settingsPanel");
    panel.classList.toggle("open");
    document.getElementById("jsonUrlInput").value = state.jsonUrl || "";
    syncSettingsUI();
  });

  document.getElementById("importJsonBtn").addEventListener("click", () => {
    document.getElementById("importJsonFile").click();
  });

  document.getElementById("importJsonFile").addEventListener("change", (e) => {
    const file = e.target.files?.[0];
    if (file) importJsonFile(file);
    e.target.value = "";
  });

  document.getElementById("showSecondQueueToggle").addEventListener("change", (e) => {
    state.showSecondQueue = e.target.checked;
    saveState();
    renderCards();
  });

  document.querySelectorAll("#viewModeCtrl .seg-btn").forEach(btn => {
    btn.addEventListener("click", () => {
      state.viewMode = btn.dataset.mode;
      saveState();
      syncSettingsUI();
      renderCards();
    });
  });

  document.getElementById("saveSettingsBtn").addEventListener("click", () => {
    state.jsonUrl = document.getElementById("jsonUrlInput").value.trim() || DEFAULT_JSON_URL;
    saveState();
    document.getElementById("settingsPanel").classList.remove("open");
    if (state.jsonUrl) fetchOnlineSchedule(false);
    else showNotice("Налаштування збережено (ручний режим).");
  });

  document.getElementById("clearAllBtn").addEventListener("click", () => {
    state.schedules = { today: {}, tomorrow: {} };
    state.messages = [];
    state.lastUpdated = null;
    saveState();
    showNotice("Усі збережені графіки та повідомлення очищено.");
    renderCards();
    renderNews();
    updateFooter();
  });

  document.getElementById("newsToggleHeader").addEventListener("click", () => {
    state.newsOpen = !state.newsOpen;
    saveState();
    renderNews();
  });

  document.getElementById("toggleNewsEditorBtn").addEventListener("click", (e) => {
    e.stopPropagation();
    document.getElementById("newsEditor").classList.toggle("open");
  });

  document.getElementById("cancelNewsBtn").addEventListener("click", () => {
    document.getElementById("newsEditor").classList.remove("open");
    document.getElementById("newsInput").value = "";
  });

  document.getElementById("addNewsBtn").addEventListener("click", () => {
    const txt = document.getElementById("newsInput").value.trim();
    if (!txt) return;
    state.messages.unshift({
      id: `manual_${Date.now()}`,
      text: txt,
      time: nowStamp(),
      source: "manual",
      urgent: isUrgentText(txt)
    });
    saveState();
    document.getElementById("newsInput").value = "";
    document.getElementById("newsEditor").classList.remove("open");
    renderNews();
  });

  syncSettingsUI();
  updateClock();
  updateFooter();
  renderCards();
  renderNews();
  if (state.jsonUrl) fetchOnlineSchedule(true);
  setInterval(() => {
    updateClock();
    updateFooter();
    renderCards();
  }, 60000);

  if ("serviceWorker" in navigator) {
    navigator.serviceWorker.register("sw.js").catch(() => {});
  }
})();
</script>
</body>
</html>
