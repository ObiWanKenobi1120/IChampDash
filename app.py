import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="I-CHAMP Global Dashboard",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# 启用静态文件服务
import os
static_dir = os.path.join(os.path.dirname(__file__), "static")
if os.path.exists(static_dir):
    st.markdown(
        f"""
        <style>
            .stApp {{
                --static-base: /app/static;
            }}
        </style>
        """,
        unsafe_allow_html=True
    )

import base64
import os

def img_to_base64(path):
    if not os.path.exists(path):
        return ""
    with open(path, "rb") as f:
        return base64.b64encode(f.read()).decode()

# 读取 4 张图片
images = {
    "news1": img_to_base64("images/news1.jpg"),
    "news2": img_to_base64("images/news2.jpg"),
    "news3": img_to_base64("images/news3.jpg"),
    "news4": img_to_base64("images/news4.jpg"),
    "news5": img_to_base64("images/news5.jpg"),

}

# Read 5 MP3 songs as base64
music = {
    "song1": img_to_base64("music/song1.mp3"),
    "song2": img_to_base64("music/song2.mp3"),
    "song3": img_to_base64("music/song3.mp3"),
    "song4": img_to_base64("music/song4.mp3"),
    "song5": img_to_base64("music/song5.mp3"),
}

# ============================================================
# 读取同事头像 (自动读取 avatars 文件夹)
# ============================================================
import json
import glob

COLLEAGUES_LIST = [
    "Andrew", "Joe", "Elcon", "Kang Qian", "Jane", 
    "Lydia", "Agapus", "Alvin", "Jia Qian", "Shu Wei", 
    "Benjamin", "Lewis", "Kam Lin", "Jess", "William", 
    "Alan Lew", "Choo", "Hong", "Irwin", "Chia Ee", 
    "Jiang", "Kelvin", "Zhe", "Javier", "Roy"
]

avatars_dict = {}
for name in COLLEAGUES_LIST:
    # Search for all files that start with the name (e.g., William.jpg, William_2.jpg, William.png)
    # 只要文件名包含这个名字，就会自动抓取！
    search_pattern = os.path.join("avatars", f"{name}*.*")
    found_files = glob.glob(search_pattern)
    
    img_list = []
    for filepath in found_files:
        ext = os.path.splitext(filepath)[1].lower()
        if ext in ['.jpg', '.jpeg', '.png']:
            b64 = img_to_base64(filepath)
            mime = "image/png" if ext == ".png" else "image/jpeg"
            img_list.append(f"data:{mime};base64,{b64}")
            
    # Store the list of images. If no images found, it's an empty list.
    avatars_dict[name] = img_list

# 将字典转为 JSON 字符串
avatars_json = json.dumps(avatars_dict)

# ============================================================
# I-CHAMP GLOBAL DASHBOARD
# Page 1: World Clock
# Page 2: Upcoming Holidays
# Auto-switch: every 10 seconds
# ============================================================

dashboard_html = r"""
<!DOCTYPE html>
<html>
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">

<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:opsz,wght@14..32,300;14..32,400;14..32,500;14..32,600;14..32,700&family=JetBrains+Mono:wght@400;500;600;700&display=swap" rel="stylesheet">

<style>
    * { box-sizing: border-box; }

    html, body {
        margin: 0;
        padding: 0;
        width: 100%;
        height: 100%;
        overflow: hidden;
        background: #0b0d11;
        color: #f3f4f6;
        font-family: "Inter", "Segoe UI", Arial, Helvetica, sans-serif;
    }

    body {
        min-height: 100vh;
    }

    .app {
        width: 100%;
        min-height: 100vh;
        padding: 28px 44px 24px;
        position: relative;
        background:
            radial-gradient(circle at 82% 8%, rgba(108, 140, 255, 0.06), transparent 24%),
            radial-gradient(circle at 15% 85%, rgba(0, 212, 255, 0.04), transparent 20%),
            #0b0d11;
    }

    body, .app {
    user-select: none;
    -webkit-user-select: none;
    -moz-user-select: none;
    -ms-user-select: none;
    }

    /* ---------- Header ---------- */
    .header {
        display: flex;
        align-items: flex-end;
        justify-content: space-between;
        padding: 0 4px 20px;
        border-bottom: 1px solid rgba(255, 255, 255, 0.05);
        margin-bottom: 24px;
    }

    .brand {
        display: flex;
        align-items: center;
        gap: 14px;
    }

    .brand-mark {
        width: 44px;
        height: 44px;
        border-radius: 50%;
        display: grid;
        place-items: center;
        font-size: 20px;
        background: rgba(108, 140, 255, 0.08);
        border: 1px solid rgba(108, 140, 255, 0.12);
        box-shadow: 0 0 30px rgba(108, 140, 255, 0.04);
    }

    .brand-title {
        font-size: clamp(22px, 2vw, 34px);
        font-weight: 700;
        letter-spacing: -0.6px;
        line-height: 1;
        background: linear-gradient(135deg, #ffffff 55%, rgba(255, 255, 255, 0.4));
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
    }

    .today {
        color: rgba(255, 255, 255, 0.35);
        font-size: clamp(13px, 1vw, 16px);
        font-weight: 400;
        letter-spacing: 0.2px;
        padding-bottom: 3px;
    }

    /* ---------- Scout Mode 按钮 ---------- */
    .scout-btn {
        background: rgba(255, 255, 255, 0.03);
        border: 1px solid rgba(255, 255, 255, 0.06);
        color: rgba(255, 255, 255, 0.25);
        padding: 6px 16px;
        border-radius: 20px;
        font-size: 12px;
        font-weight: 500;
        cursor: pointer;
        transition: all 0.3s ease;
        font-family: "Inter", sans-serif;
        letter-spacing: 0.3px;
        white-space: nowrap;
    }

    .scout-btn:hover {
        border-color: rgba(108, 140, 255, 0.15);
        color: rgba(255, 255, 255, 0.5);
    }

    .scout-btn.active {
        background: rgba(108, 140, 255, 0.08);
        border-color: rgba(108, 140, 255, 0.15);
        color: rgba(108, 140, 255, 0.5);
    }

    /* ---------- Scout Mode Pop Out Window ---------- */
    .scout-toast {
        position: fixed;
        top: 50%;
        left: 50%;
        transform: translate(-50%, -50%) scale(0.9);
        background: rgba(14, 17, 22, 0.92);
        border: 1px solid rgba(108, 140, 255, 0.15);
        border-radius: 20px;
        padding: 28px 48px;
        display: flex;
        flex-direction: column;
        align-items: center;
        gap: 10px;
        z-index: 9999;
        backdrop-filter: blur(20px);
        box-shadow: 0 30px 80px rgba(0, 0, 0, 0.6), 0 0 80px rgba(108, 140, 255, 0.06);
        opacity: 0;
        pointer-events: none;
        transition: all 0.4s cubic-bezier(0.25, 0.46, 0.45, 0.94);
    }

    .scout-toast.show {
        opacity: 1;
        transform: translate(-50%, -50%) scale(1);
        pointer-events: auto;
    }

    .scout-toast .toast-icon {
        font-size: 36px;
        margin-bottom: 4px;
    }

    .scout-toast .toast-title {
        font-size: 22px;
        font-weight: 600;
        letter-spacing: -0.3px;
        color: rgba(255, 255, 255, 0.85);
    }

    .scout-toast .toast-sub {
        font-size: 13px;
        font-weight: 400;
        color: rgba(255, 255, 255, 0.25);
        letter-spacing: 0.3px;
    }

    /* 激活状态（蓝色光晕） */
    .scout-toast.active-mode {
        border-color: rgba(108, 140, 255, 0.25);
        box-shadow: 0 30px 80px rgba(0, 0, 0, 0.6), 0 0 100px rgba(108, 140, 255, 0.10);
    }

    /* 关闭状态（灰色） */
    .scout-toast.inactive-mode {
        border-color: rgba(255, 255, 255, 0.08);
        box-shadow: 0 30px 80px rgba(0, 0, 0, 0.6);
    }

    /* ---------- Page ---------- */
    .page {
        display: none;
        height: calc(100vh - 130px);
        position: relative;
    }

    .page.active {
        display: block;
    }

    .section-head {
        display: flex;
        align-items: baseline;
        justify-content: space-between;
        margin: 0 4px 16px;
    }

    .section-title {
        font-size: clamp(19px, 1.5vw, 27px);
        font-weight: 600;
        letter-spacing: -0.2px;
        color: rgba(255, 255, 255, 0.8);
    }

    .section-title .icon {
        opacity: 0.35;
        margin-right: 6px;
        font-weight: 300;
    }

    .section-subtitle {
        color: rgba(255, 255, 255, 0.2);
        font-size: 13px;
        font-weight: 400;
        letter-spacing: 0.2px;
    }

    /* --- 视图切换按钮（英文） --- */
    .view-toggle {
        display: flex;
        gap: 4px;
        background: rgba(255, 255, 255, 0.04);
        border-radius: 8px;
        padding: 3px;
        border: 1px solid rgba(255, 255, 255, 0.04);
    }

    .view-toggle button {
        background: transparent;
        border: none;
        color: rgba(255, 255, 255, 0.25);
        padding: 4px 14px;
        border-radius: 6px;
        font-size: 12px;
        font-weight: 500;
        cursor: pointer;
        transition: all 0.2s ease;
        font-family: "Inter", sans-serif;
        letter-spacing: 0.3px;
    }

    .view-toggle button:hover {
        color: rgba(255, 255, 255, 0.5);
    }

    .view-toggle button.active {
        background: rgba(108, 140, 255, 0.12);
        color: rgba(255, 255, 255, 0.75);
    }

    .view-toggle button.active:hover {
        color: rgba(255, 255, 255, 0.85);
    }

    /* ---------- Clock page ---------- */
    .clock-grid {
        display: grid;
        grid-template-columns: repeat(5, minmax(0, 1fr));
        gap: 16px;
        align-items: stretch;
        height: calc(100% - 50px);
    }

    .clock-card {
        border: 1px solid rgba(255, 255, 255, 0.04);
        border-radius: 18px;
        background: linear-gradient(145deg, rgba(255, 255, 255, 0.02), rgba(255, 255, 255, 0.005));
        padding: 18px 14px 16px;
        display: flex;
        flex-direction: column;
        align-items: center;
        justify-content: space-between;
        transition: all 0.3s cubic-bezier(0.25, 0.46, 0.45, 0.94);
        backdrop-filter: blur(2px);
        position: relative;
        overflow: hidden;
    }

    .clock-card::before {
        content: '';
        position: absolute;
        inset: -1px;
        border-radius: 18px;
        padding: 1px;
        background: linear-gradient(135deg, rgba(108, 140, 255, 0.08), transparent 60%);
        -webkit-mask: linear-gradient(#fff 0 0) content-box, linear-gradient(#fff 0 0);
        -webkit-mask-composite: xor;
        mask-composite: exclude;
        pointer-events: none;
        opacity: 0;
        transition: opacity 0.4s ease;
    }

    .clock-card:hover::before {
        opacity: 1;
    }

    .clock-card:hover {
        transform: translateY(-4px);
        border-color: rgba(108, 140, 255, 0.12);
        background: linear-gradient(145deg, rgba(255, 255, 255, 0.035), rgba(255, 255, 255, 0.008));
        box-shadow: 0 20px 50px rgba(0, 0, 0, 0.4), 0 0 60px rgba(108, 140, 255, 0.02);
    }

    .clock-name {
        width: 100%;
        display: flex;
        align-items: center;
        justify-content: center;
        gap: 6px;
        font-size: clamp(14px, 1.05vw, 18px);
        font-weight: 600;
        color: rgba(255, 255, 255, 0.75);
        letter-spacing: 0.2px;
        white-space: nowrap;
    }

    .clock-name .code {
        font-weight: 400;
        color: rgba(255, 255, 255, 0.2);
        font-size: 0.8em;
        margin-right: 4px;
    }

    .clock-face {
        width: clamp(118px, 8.8vw, 148px);
        aspect-ratio: 1;
        border-radius: 50%;
        position: relative;
        border: 2px solid rgba(255, 255, 255, 0.06);
        background: radial-gradient(circle at 40% 35%, rgba(255, 255, 255, 0.015), transparent 70%);
        box-shadow: inset 0 0 40px rgba(0, 0, 0, 0.25);
    }

    .clock-face::after {
        content: '';
        position: absolute;
        inset: 8px;
        border-radius: 50%;
        border: 1px solid rgba(255, 255, 255, 0.015);
    }

    .tick {
        position: absolute;
        left: 50%;
        top: 50%;
        width: 2px;
        height: 6px;
        background: rgba(255, 255, 255, 0.08);
        transform-origin: 50% calc(clamp(59px, 4.4vw, 74px));
    }

    .tick.major {
        width: 2.5px;
        height: 9px;
        background: rgba(255, 255, 255, 0.15);
    }

    .number {
        position: absolute;
        transform: translate(-50%, -50%);
        font-family: "Inter", sans-serif;
        font-size: 11px;
        font-weight: 500;
        color: rgba(255, 255, 255, 0.35);
    }

    .hand {
        position: absolute;
        left: 50%;
        top: 50%;
        transform-origin: 50% 100%;
        border-radius: 4px;
    }

    .hour-hand {
        width: 5px;
        height: 28%;
        background: rgba(255, 255, 255, 0.7);
        border-radius: 4px;
    }

    .minute-hand {
        width: 3.5px;
        height: 37%;
        background: rgba(255, 255, 255, 0.5);
        border-radius: 3px;
    }

    .second-hand {
        width: 2px;
        height: 40%;
        background: #6c8cff;
        border-radius: 2px;
        box-shadow: 0 0 12px rgba(108, 140, 255, 0.15);
    }

    .center-dot {
        position: absolute;
        left: 50%;
        top: 50%;
        width: 8px;
        height: 8px;
        transform: translate(-50%, -50%);
        background: #6c8cff;
        border-radius: 50%;
        border: 2px solid #0b0d11;
        z-index: 4;
        box-shadow: 0 0 16px rgba(108, 140, 255, 0.12);
    }

    .digital {
        font-family: "JetBrains Mono", "SF Mono", monospace;
        font-variant-numeric: tabular-nums;
        font-size: clamp(21px, 1.5vw, 29px);
        font-weight: 600;
        letter-spacing: 0.5px;
        color: rgba(255, 255, 255, 0.85);
    }

    .date {
        color: rgba(255, 255, 255, 0.18);
        font-size: clamp(11px, 0.75vw, 13px);
        font-weight: 400;
        letter-spacing: 0.1px;
    }

    /* ============================================================
   WINTER OVERLAY — snow accumulation + Santa + shovel crew
   ============================================================ */

    /* Snow pile at the bottom of the screen */
    #snowBank {
        position: fixed;
        left: 0;
        bottom: 0;
        width: 100%;
        height: 0;                 /* JS animates this 0 → ~90px */
        z-index: 9990;
        pointer-events: none;
        transition: height 2s ease-out;
        background:
            radial-gradient(ellipse at 10% 100%, #ffffff 0%, #e8f4ff 60%, transparent 70%),
            radial-gradient(ellipse at 30% 100%, #ffffff 0%, #dceeff 60%, transparent 70%),
            radial-gradient(ellipse at 55% 100%, #ffffff 0%, #e8f4ff 60%, transparent 70%),
            radial-gradient(ellipse at 80% 100%, #ffffff 0%, #dceeff 60%, transparent 70%),
            radial-gradient(ellipse at 100% 100%, #ffffff 0%, #e8f4ff 60%, transparent 70%);
        filter: drop-shadow(0 -6px 12px rgba(200, 225, 255, 0.4));
    }

    /* Santa + reindeer flying across the top half */
    #santaSleigh {
        position: fixed;
        top: 8%;
        left: -320px;              /* JS animates left → 110vw */
        width: 300px;
        height: 120px;
        z-index: 9995;
        pointer-events: none;
        opacity: 0;
        transition: opacity 0.6s ease;
    }

    #santaSleigh.flying {
        opacity: 1;
    }

    #santaSleigh svg {
        width: 100%;
        height: 100%;
        overflow: visible;
    }

    /* Gentle bobbing of the sleigh */
    #santaSleigh .sleigh-group {
        animation: sleighBob 1.4s ease-in-out infinite alternate;
        transform-origin: center;
    }

    @keyframes sleighBob {
        0%   { transform: translateY(0) rotate(-1.5deg); }
        100% { transform: translateY(-6px) rotate(1.5deg); }
    }

    /* Reindeer legs gallop */
    #santaSleigh .leg-front,
    #santaSleigh .leg-back {
        transform-origin: top center;
        animation: gallop 0.35s ease-in-out infinite alternate;
    }

    #santaSleigh .leg-back { animation-delay: 0.17s; }

    @keyframes gallop {
        0%   { transform: rotate(-18deg); }
        100% { transform: rotate(18deg); }
    }

    /* Sparkle trail behind the sleigh */
    #santaTrail {
        position: fixed;
        top: 12%;
        height: 4px;
        z-index: 9994;
        pointer-events: none;
        background: linear-gradient(90deg, transparent, rgba(255, 240, 180, 0.9), transparent);
        filter: blur(1px);
        opacity: 0;
    }

    #santaTrail.flying {
        opacity: 1;
    }

    /* Shovel crew */
    .shoveler {
        position: fixed;
        bottom: 40px;
        z-index: 9997;
        width: 70px;
        height: 110px;
        pointer-events: none;
        opacity: 0;
        transition: opacity 0.8s ease, transform 0.8s ease;
    }

    .shoveler.working {
        opacity: 1;
    }

    .shoveler .shovel-arm {
        transform-origin: 30% 20%;
        animation: shovelSwing 0.9s ease-in-out infinite alternate;
    }

    @keyframes shovelSwing {
        0%   { transform: rotate(-30deg); }
        100% { transform: rotate(45deg); }
    }

    /* Snow spray from the shovel */
    .snow-spray {
        position: fixed;
        bottom: 70px;
        width: 8px;
        height: 8px;
        border-radius: 50%;
        background: #ffffff;
        z-index: 9996;
        pointer-events: none;
        box-shadow: 0 0 6px rgba(255, 255, 255, 0.9);
        animation: spray 0.8s ease-out forwards;
    }

    @keyframes spray {
        0%   { transform: translate(0, 0) scale(1); opacity: 1; }
        100% { transform: translate(60px, -40px) scale(0.2); opacity: 0; }
    }

    /* Pine trees + cabin sitting on the snow bank */
    #winterScene {
        position: fixed;
        left: 0;
        bottom: 0;
        width: 100%;
        height: 140px;
        z-index: 9989;
        pointer-events: none;
    }

    /* ============================================================
       HOLIDAYS — 列表视图
       ============================================================ */
    .holiday-grid {
        height: calc(100% - 50px);
        overflow: hidden;
        display: grid;
        grid-template-columns: repeat(2, minmax(0, 1fr));
        grid-auto-rows: minmax(0, 1fr);
        gap: 12px 16px;
    }

    .holiday-grid.hidden {
        display: none;
    }

    .holiday-card {
        border: 1px solid rgba(255, 255, 255, 0.03);
        border-radius: 16px;
        background: rgba(255, 255, 255, 0.015);
        padding: 16px 20px;
        display: flex;
        flex-direction: column;
        justify-content: center;
        min-height: 0;
        transition: all 0.2s ease;
    }

    .holiday-card:hover {
        border-color: rgba(255, 255, 255, 0.06);
        background: rgba(255, 255, 255, 0.02);
        transform: translateY(-2px);
    }

    .holiday-country {
        display: flex;
        align-items: center;
        gap: 8px;
        font-size: 17px;
        font-weight: 600;
        color: rgba(255, 255, 255, 0.75);
        margin-bottom: 8px;
    }

    .country-code {
        color: rgba(255, 255, 255, 0.12);
        font-size: 11px;
        letter-spacing: 1px;
        font-weight: 600;
    }

    .holiday-row {
        display: flex;
        align-items: baseline;
        justify-content: space-between;
        gap: 14px;
        border-top: 1px solid rgba(255, 255, 255, 0.025);
        padding: 8px 0 0;
        margin-top: 6px;
    }

    .holiday-date {
        font-size: 13px;
        color: rgba(255, 255, 255, 0.45);
        white-space: nowrap;
    }

    .holiday-name {
        font-size: 13px;
        color: rgba(255, 255, 255, 0.25);
        text-align: right;
    }

    .days-left {
        color: rgba(255, 255, 255, 0.12);
        font-size: 12px;
        white-space: nowrap;
    }

    /* ============================================================
       HOLIDAYS — 月历视图（大字体 + 国家颜色）
       ============================================================ */
    .holiday-calendar {
        height: calc(100% - 50px);
        display: none;
        flex-direction: column;
        gap: 8px;
    }

    .holiday-calendar.active {
        display: flex;
    }

    .calendar-nav {
        display: flex;
        align-items: center;
        justify-content: space-between;
        padding: 0 8px;
        margin-bottom: 4px;
    }

    .calendar-nav .month-label {
        font-size: 24px;
        font-weight: 600;
        color: rgba(255, 255, 255, 0.6);
    }

    .calendar-nav .nav-btn {
        background: transparent;
        border: 1px solid rgba(255, 255, 255, 0.04);
        color: rgba(255, 255, 255, 0.2);
        width: 38px;
        height: 38px;
        border-radius: 50%;
        cursor: pointer;
        font-size: 20px;
        transition: all 0.2s ease;
        display: grid;
        place-items: center;
    }

    .calendar-nav .nav-btn:hover {
        border-color: rgba(108, 140, 255, 0.15);
        color: rgba(255, 255, 255, 0.5);
    }

    .calendar-grid {
        display: grid;
        grid-template-columns: repeat(7, 1fr);
        gap: 4px;
        flex: 1;
    }

    .calendar-grid .day-header {
        font-size: 16px;
        font-weight: 500;
        color: rgba(255, 255, 255, 0.15);
        text-align: center;
        padding: 6px 0;
        text-transform: uppercase;
        letter-spacing: 0.5px;
    }

    .calendar-grid .day-cell {
        border-radius: 10px;
        padding: 8px 10px;
        min-height: 0;
        display: flex;
        flex-direction: column;
        background: rgba(255, 255, 255, 0.01);
        transition: all 0.15s ease;
        overflow: hidden;
        position: relative;
        border: 1px solid transparent;
    }

    .calendar-grid .day-cell .day-number {
        font-size: 22px;
        font-weight: 500;
        color: rgba(255, 255, 255, 0.25);
        line-height: 1.4;
    }

    .calendar-grid .day-cell .day-number.today {
        color: rgba(108, 140, 255, 0.7);
        font-weight: 700;
    }

    .calendar-grid .day-cell .day-number.other-month {
        color: rgba(255, 255, 255, 0.05);
    }

    .calendar-grid .day-cell .event-dot {
        font-size: 13px;
        line-height: 1.4;
        white-space: nowrap;
        overflow: hidden;
        text-overflow: ellipsis;
        margin-top: 2px;
        padding: 1px 6px;
        border-radius: 4px;
        font-weight: 500;
    }

    .calendar-grid .day-cell .event-dot.has-event {
        font-size: 13px;
        font-weight: 500;
        padding: 1px 8px;
        border-radius: 4px;
        margin-top: 2px;
    }

    /* 国家颜色方案 */
    .calendar-grid .day-cell .event-dot.country-SG { color: #ff6b6b; background: rgba(255, 107, 107, 0.08); }
    .calendar-grid .day-cell .event-dot.country-MY { color: #feca57; background: rgba(254, 202, 87, 0.08); }
    .calendar-grid .day-cell .event-dot.country-US { color: #48dbfb; background: rgba(72, 219, 251, 0.08); }
    .calendar-grid .day-cell .event-dot.country-JP { color: #ff9ff3; background: rgba(255, 159, 243, 0.08); }
    .calendar-grid .day-cell .event-dot.country-CN { color: #ff6b6b; background: rgba(255, 107, 107, 0.08); }
    .calendar-grid .day-cell .event-dot.country-TW { color: #f368e0; background: rgba(243, 104, 224, 0.08); }
    .calendar-grid .day-cell .event-dot.country-HK { color: #00d2d3; background: rgba(0, 210, 211, 0.08); }
    .calendar-grid .day-cell .event-dot.country-DE { color: #f9ca24; background: rgba(249, 202, 36, 0.08); }
    .calendar-grid .day-cell .event-dot.country-TH { color: #e056a0; background: rgba(224, 86, 160, 0.08); }
    .calendar-grid .day-cell .event-dot.country-UK { color: #54a0ff; background: rgba(84, 160, 255, 0.08); }
    .calendar-grid .day-cell .event-dot.country-KO { color: #1dd1a1; background: rgba(29, 209, 161, 0.08); }

    .calendar-grid .day-cell:hover {
        background: rgba(255, 255, 255, 0.02);
        border-color: rgba(255, 255, 255, 0.02);
    }

    /* ============================================================
       SHIPMENT — 卡片视图
       ============================================================ */
    .shipment-wrapper {
        height: calc(100% - 50px);
        display: flex;
        align-items: center;
        justify-content: center;
        position: relative;
        overflow: hidden;
        touch-action: pan-y;
        user-select: none;
        -webkit-user-select: none;
        -moz-user-select: none;
        -ms-user-select: none;
    }

    .shipment-wrapper.hidden {
        display: none;
    }

    .shipment-track {
        display: flex;
        flex-direction: row;
        gap: 28px;
        transition: transform 0.5s cubic-bezier(0.25, 0.46, 0.45, 0.94);
        will-change: transform;
        padding: 0 20px;
        align-items: stretch;
    }

    .shipment-card {
        min-width: 300px;
        max-width: 360px;
        flex: 0 0 auto;
        border: 1px solid rgba(255, 255, 255, 0.05);
        border-radius: 16px;
        background: linear-gradient(145deg, rgba(255, 255, 255, 0.02), rgba(255, 255, 255, 0.005));
        padding: 30px 28px 26px;
        backdrop-filter: blur(2px);
        transition: all 0.3s ease;
        display: flex;
        flex-direction: column;
        height: auto;
        min-height: auto;
        justify-content: center;
        position: relative;
        overflow: hidden;
    }

    .shipment-card:hover {
        border-color: rgba(108, 140, 255, 0.10);
        transform: translateY(-3px);
        box-shadow: 0 20px 50px rgba(0, 0, 0, 0.3);
    }

    .shipment-eta-label {
        font-size: 11px;
        font-weight: 400;
        color: rgba(255, 255, 255, 0.15);
        letter-spacing: 1px;
        text-transform: uppercase;
        margin-bottom: 8px;
    }

    .shipment-company {
        font-size: 24px;
        font-weight: 600;
        color: rgba(255, 255, 255, 0.85);
        letter-spacing: -0.3px;
        margin-bottom: 6px;
    }

    .shipment-date {
        font-family: "JetBrains Mono", monospace;
        font-size: 16px;
        font-weight: 400;
        color: rgba(255, 255, 255, 0.40);
        margin-bottom: 16px;
    }

    .shipment-cargo {
        font-size: 14px;
        font-weight: 400;
        color: rgba(255, 255, 255, 0.30);
        line-height: 1.6;
        border-top: 1px solid rgba(255, 255, 255, 0.04);
        padding-top: 14px;
        margin-top: 4px;
    }

    .shipment-dots {
        position: absolute;
        bottom: 10px;
        left: 50%;
        transform: translateX(-50%);
        display: flex;
        gap: 8px;
        z-index: 5;
    }

    .shipment-dots .sdot {
        width: 6px;
        height: 6px;
        border-radius: 50%;
        background: rgba(255, 255, 255, 0.08);
        transition: all 0.3s ease;
        cursor: pointer;
    }

    .shipment-dots .sdot.active {
        background: rgba(108, 140, 255, 0.4);
        width: 18px;
        border-radius: 3px;
    }

    /* ============================================================
       SHIPMENT — 月历 + 时间轴
       ============================================================ */
    .shipment-calendar-view {
        height: calc(100% - 50px);
        display: none;
        flex-direction: column;
        gap: 6px;
        overflow: hidden;
    }

    .shipment-calendar-view.active {
        display: flex;
    }

    /* 月历内状态点 */
    .status-dot {
        display: inline-block;
        width: 10px;
        height: 10px;
        border-radius: 50%;
        margin-right: 4px;
        vertical-align: middle;
        animation: none;
    }

    .status-dot.on-time {
        background: #00ff88;
        box-shadow: 0 0 12px rgba(0, 255, 136, 0.3);
        animation: blink-green 1.2s ease-in-out infinite;
    }

    .status-dot.delayed {
        background: #ffcc00;
        box-shadow: 0 0 12px rgba(255, 204, 0, 0.2);
        animation: blink-yellow 1.5s ease-in-out infinite;
    }

    .status-dot.critical {
        background: #ff3355;
        box-shadow: 0 0 16px rgba(255, 51, 85, 0.3);
        animation: blink-red 0.8s ease-in-out infinite;
    }

    .status-dot.unknown {
        background: #888888;
        box-shadow: none;
        animation: none;
    }

    .status-dot.arrived {
        background: #00d2d3;
        box-shadow: 0 0 12px rgba(0, 210, 211, 0.4);
        animation: none; 
    }

    @keyframes blink-green {
        0%, 100% { opacity: 1; transform: scale(1); }
        50% { opacity: 0.3; transform: scale(0.85); }
    }

    @keyframes blink-yellow {
        0%, 100% { opacity: 1; transform: scale(1); }
        50% { opacity: 0.4; transform: scale(0.85); }
    }

    @keyframes blink-red {
        0%, 100% { opacity: 1; transform: scale(1); }
        50% { opacity: 0.2; transform: scale(0.8); }
    }

    /* 时间轴（只显示货运） */
    .shipment-timeline {
        flex: 1;
        overflow-y: auto;
        display: flex;
        flex-direction: column;
        gap: 8px;
        padding-right: 4px;
    }

    .shipment-timeline::-webkit-scrollbar {
        width: 3px;
    }

    .shipment-timeline::-webkit-scrollbar-track {
        background: rgba(255, 255, 255, 0.02);
        border-radius: 3px;
    }

    .shipment-timeline::-webkit-scrollbar-thumb {
        background: rgba(255, 255, 255, 0.06);
        border-radius: 3px;
    }

    .timeline-item {
        display: grid;
        grid-template-columns: 24px 180px 240px 1fr 100px;
        align-items: center;
        gap: 20px;
        padding: 14px 20px;
        border-radius: 12px;
        background: rgba(255, 255, 255, 0.01);
        border: 1px solid rgba(255, 255, 255, 0.02);
        transition: all 0.15s ease;
    }

    .timeline-item:hover {
        background: rgba(255, 255, 255, 0.015);
        border-color: rgba(255, 255, 255, 0.04);
    }

    .timeline-item .tl-status {
        display: flex;
        align-items: center;
        justify-content: center;
    }

    .timeline-item .tl-date {
        font-family: "JetBrains Mono", monospace;
        font-size: 18px;
        font-weight: 400;
        color: rgba(255, 255, 255, 0.30);
        white-space: nowrap;
    }

    .timeline-item .tl-company {
        font-size: 20px;
        font-weight: 500;
        color: rgba(255, 255, 255, 0.75);
        white-space: nowrap;
        overflow: hidden;
        text-overflow: ellipsis;
    }

    .timeline-item .tl-cargo {
        font-size: 16px;
        color: rgba(255, 255, 255, 0.25);
        white-space: nowrap;
        overflow: hidden;
        text-overflow: ellipsis;
    }

    .timeline-item .tl-eta-label {
        font-size: 13px;
        font-weight: 500;
        color: rgba(255, 255, 255, 0.08);
        background: rgba(255, 255, 255, 0.02);
        padding: 4px 14px;
        border-radius: 14px;
        border: 1px solid rgba(255, 255, 255, 0.02);
        font-family: "Inter", sans-serif;
        letter-spacing: 0.5px;
        text-transform: uppercase;
        text-align: center;
        justify-self: end;
    }

/* ============================================================
   PAGE 4 — TODAY NEWS
   ============================================================ */
    .news-wrapper {
        height: calc(100% - 50px);
        display: flex;
        align-items: center;
        justify-content: center;
        position: relative;
        overflow: hidden;
        border-radius: 20px;
        
        /* 纯 CSS 画的圣诞夜空和雪地！ */
        background: 
            radial-gradient(circle at 50% 120%, #ffffff 0%, #e0f2fe 20%, transparent 60%), /* 底部雪地 */
            radial-gradient(circle at 10% 10%, rgba(255, 0, 0, 0.15), transparent 40%), /* 左上角红光 */
            radial-gradient(circle at 90% 10%, rgba(0, 255, 0, 0.1), transparent 40%), /* 右上角绿光 */
            linear-gradient(to bottom, #0f172a, #1e3a8a); /* 深蓝天空 */
            
        border: 4px solid rgba(255, 255, 255, 0.3);
        box-shadow: 0 10px 40px rgba(0, 0, 0, 0.4), inset 0 0 60px rgba(255, 255, 255, 0.1);
    }

    .news-wrapper::before {
        content: '';
        position: absolute;
        top: 0; left: 0; width: 100%; height: 100%;
        background-image: 
            radial-gradient(circle, rgba(255,255,255,0.2) 2px, transparent 3px),
            radial-gradient(circle, rgba(255,255,255,0.15) 4px, transparent 5px);
        background-size: 100px 100px, 200px 200px;
        background-position: 0 0, 50px 50px;
        opacity: 0.8;
        pointer-events: none;
    }

    .xmas-card {
        position: relative;
        width: 85%;
        max-width: 1100px;
        height: 80%;
        display: flex;
        align-items: center;
        justify-content: center;
        /* 毛玻璃质感 */
        background: rgba(255, 255, 255, 0.1); 
        backdrop-filter: blur(10px);            
        border-radius: 16px;
        padding: 10px;
        box-shadow: 0 10px 30px rgba(0, 0, 0, 0.5), 
                    0 0 30px rgba(255, 215, 0, 0.3); /* 金色光晕 */
        border: 2px solid rgba(255, 215, 0, 0.4); /* 金色边框 */
        z-index: 2;
    }

    .news-image {
        width: 100%;
        height: 100%;
        object-fit: contain; 
        border-radius: 8px;
        transition: opacity 1s ease;
        opacity: 0;
        position: absolute;
        top: 0;
        left: 0;
        padding: 10px; /* 让图片不要贴死毛玻璃边缘 */
    }

    .news-image.active {
        opacity: 1;
        filter: drop-shadow(0 8px 16px rgba(0,0,0,0.5));
    }

    .news-dots {
        position: absolute;
        bottom: 25px;
        left: 50%;
        transform: translateX(-50%);
        display: flex;
        gap: 10px;
        z-index: 5;
    }

    .news-dots .ndot {
        width: 12px;
        height: 12px;
        border-radius: 50%;
        background: rgba(0, 0, 0, 0.3); /* 在白雪上要深色才看得清 */
        transition: all 0.3s ease;
    }

    .news-dots .ndot.active {
        background: #FFD700; /* 金色 */
        width: 32px;
        border-radius: 6px;
        box-shadow: 0 0 15px rgba(255, 215, 0, 1);
    }

    /* ---------- Side navigation ---------- */
    .nav-arrow {
        position: fixed;
        top: 50%;
        width: 40px;
        height: 40px;
        border-radius: 50%;
        border: 1px solid rgba(255, 255, 255, 0.04);
        background: rgba(14, 17, 22, 0.7);
        color: rgba(255, 255, 255, 0.25);
        font-size: 20px;
        line-height: 1;
        cursor: pointer;
        z-index: 50;
        display: grid;
        place-items: center;
        transition: all 0.2s ease;
        backdrop-filter: blur(8px);
    }

    .nav-arrow:hover {
        border-color: rgba(108, 140, 255, 0.2);
        background: rgba(14, 17, 22, 0.9);
        color: rgba(255, 255, 255, 0.6);
        transform: scale(1.06);
    }

    .nav-left { left: 16px; }
    .nav-right { right: 16px; }

    .page-indicator {
        position: fixed;
        bottom: 16px;
        left: 50%;
        transform: translateX(-50%);
        color: rgba(255, 255, 255, 0.1);
        font-size: 11px;
        letter-spacing: 0.5px;
        z-index: 20;
        font-weight: 400;
    }

    .dot {
        display: inline-block;
        width: 6px;
        height: 6px;
        margin: 0 4px;
        border-radius: 50%;
        background: rgba(255, 255, 255, 0.05);
        vertical-align: middle;
        transition: background 0.3s ease;
    }

    .dot.active {
        background: rgba(108, 140, 255, 0.35);
    }


    /* ---------- 响应式 ---------- */
    @media (min-width: 1600px) {
        .app { padding-left: 56px; padding-right: 56px; }
        .clock-grid { gap: 18px; }
        .shipment-card { min-width: 340px; max-width: 400px; }
        .calendar-grid .day-cell { padding: 10px 14px; }
        .calendar-grid .day-cell .day-number { font-size: 26px; }
        .calendar-grid .day-cell .event-dot { font-size: 15px; }
        .calendar-grid .day-cell .event-dot.has-event { font-size: 15px; }
    }

    @media (min-width: 1600px) {
    .timeline-item {
        grid-template-columns: 28px 200px 280px 1fr 120px;
        padding: 16px 24px;
        gap: 24px;
    }
    .timeline-item .tl-date { font-size: 20px; }
    .timeline-item .tl-company { font-size: 22px; }
    .timeline-item .tl-cargo { font-size: 18px; }
    .timeline-item .tl-eta-label { font-size: 14px; }
    }

    @media (max-width: 1100px) {
        .clock-grid { grid-template-columns: repeat(4, minmax(0, 1fr)); }
        .page { overflow-y: auto; }
        .shipment-card { min-width: 260px; max-width: 300px; padding: 22px 20px; }
        .holiday-grid { grid-template-columns: repeat(2, minmax(0, 1fr)); }
        .calendar-grid .day-cell { padding: 4px 6px; }
        .calendar-grid .day-cell .day-number { font-size: 18px; }
        .calendar-grid .day-cell .event-dot { font-size: 11px; }
        .calendar-grid .day-cell .event-dot.has-event { font-size: 11px; }
        .timeline-item .tl-company { min-width: 100px; font-size: 15px; }
        .timeline-item .tl-date { min-width: 100px; font-size: 14px; }
        .timeline-item .tl-cargo { font-size: 13px; }
    }


    @media (max-width: 760px) {
        .clock-grid { grid-template-columns: repeat(3, minmax(0, 1fr)); }
        .app { padding: 16px 18px; }
        .header { flex-direction: column; align-items: flex-start; gap: 6px; }
        .holiday-grid { grid-template-columns: 1fr; }
        .shipment-card { min-width: 200px; max-width: 260px; padding: 18px 16px; }
        .calendar-grid .day-cell .day-number { font-size: 14px; }
        .calendar-grid .day-cell .event-dot { font-size: 9px; }
        .calendar-grid .day-cell .event-dot.has-event { font-size: 9px; }
        .timeline-item { flex-wrap: wrap; gap: 4px 12px; }
        .timeline-item .tl-date { min-width: 80px; font-size: 12px; }
        .timeline-item .tl-company { min-width: 80px; font-size: 13px; }
        .timeline-item .tl-cargo { white-space: normal; font-size: 12px; }
        .view-toggle button { font-size: 10px; padding: 3px 8px; }
        .calendar-nav .month-label { font-size: 18px; }
        .calendar-nav .nav-btn { width: 30px; height: 30px; font-size: 16px; }
        .calendar-grid .day-header { font-size: 12px; }
    }

    @media (max-width: 500px) {
        .clock-grid { grid-template-columns: repeat(2, minmax(0, 1fr)); }
        .holiday-grid { grid-template-columns: 1fr; }
        .shipment-card { min-width: 160px; max-width: 200px; padding: 14px 12px; }
        .calendar-grid .day-cell { padding: 2px 4px; }
        .calendar-grid .day-cell .day-number { font-size: 12px; }
        .calendar-grid .day-cell .event-dot { font-size: 8px; }
        .calendar-grid .day-cell .event-dot.has-event { font-size: 8px; }
        .shipment-dots { bottom: 4px; }
        .calendar-nav .month-label { font-size: 14px; }
        .calendar-grid .day-header { font-size: 10px; }
    }

    /* ---------- Auto-hide cursor ---------- */
    body.hide-cursor,
    body.hide-cursor * {
        cursor: none !important;
    }

    /* ============================================================
       PAGE 5 — MYSTERIOUS WHEEL (图2风格)
       ============================================================ */
    .wheel-container {
        display: flex;
        height: calc(100% - 50px);
        gap: 40px;
        align-items: center;
        justify-content: space-between;
        padding: 0 40px;
    }

    .wheel-area {
        flex: 1;
        display: flex;
        justify-content: center;
        align-items: center;
        position: relative;
    }

    #wheelCanvas {
        width: min(650px, 70vh);
        height: min(650px, 70vh);
        border-radius: 50%;
        box-shadow: 0 0 50px rgba(0, 0, 0, 0.5);
        /* 改这里！4.5s 的动画，最后会变得极慢 */
        transition: transform 4.5s cubic-bezier(0.1, 0.9, 0.2, 1);
        border: 2px solid rgba(255, 255, 255, 0.1);
    }

    .wheel-pointer {
        position: absolute;
        top: -5px;
        left: 50%;
        transform: translateX(-50%);
        width: 0;
        height: 0;
        border-left: 25px solid transparent;
        border-right: 25px solid transparent;
        border-top: 50px solid #4a90e2; /* 蓝色指针 */
        filter: drop-shadow(0 5px 10px rgba(0,0,0,0.5));
        z-index: 10;
    }

    /* 中心透明按钮区 */
    .spin-btn {
        position: absolute;
        top: 50%;
        left: 50%;
        transform: translate(-50%, -50%); /* 移除倾斜 */
        width: 180px;
        height: 180px;
        border-radius: 50%;
        background: transparent;
        border: none;
        color: #ffffff;
        font-family: "Inter", sans-serif;
        font-size: 22px;
        font-weight: 900;
        cursor: pointer;
        z-index: 20;
        display: flex;
        flex-direction: column;
        align-items: center;
        justify-content: center;
        line-height: 1.2;
        /* 加深阴影，让白字在亮色背景上能看清 */
        text-shadow: 0 3px 10px rgba(0, 0, 0, 1), 0 1px 3px rgba(0,0,0,1);
        transition: all 0.2s ease;
    }

    .spin-btn:hover {
        transform: translate(-50%, -50%) scale(1.1);
        text-shadow: 0 0 20px #ffffff, 0 3px 10px rgba(0, 0, 0, 1);
    }

    .spin-btn:active {
        transform: translate(-50%, -50%) scale(0.95);
    }

    .spin-btn:disabled {
        opacity: 0.7;
        cursor: not-allowed;
        transform: translate(-50%, -50%) scale(1);
    }

    .spin-btn span {
        font-size: 34px;
        letter-spacing: 2px;
        margin: 4px 0;
    }

    /* 排行榜区域 */
    .rank-area {
        width: 420px;
        height: 85%;
        display: flex;
        flex-direction: column;
    }

    .rank-title {
        font-size: 26px;
        font-weight: 700;
        background: linear-gradient(135deg, #ffffff, #6c8cff);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 24px;
        text-align: center;
        letter-spacing: 2px;
    }

    .rank-list {
        display: flex;
        flex-direction: column;
        gap: 8px;
        overflow-y: auto;
        padding-right: 10px;
    }

    .rank-list::-webkit-scrollbar { width: 4px; }
    .rank-list::-webkit-scrollbar-track { background: transparent; }
    .rank-list::-webkit-scrollbar-thumb { background: rgba(108, 140, 255, 0.3); border-radius: 4px; }

    .rank-item {
        display: flex;
        align-items: center;
        padding: 10px 20px;
        border-radius: 12px;
        background: rgba(255, 255, 255, 0.02);
        border: 1px solid rgba(255, 255, 255, 0.03);
        transition: all 0.4s ease;
    }

    .rank-item .rank-num {
        font-family: "JetBrains Mono", monospace;
        font-size: 16px;
        font-weight: 700;
        color: rgba(255, 255, 255, 0.2);
        width: 35px;
    }

    .rank-item .rank-name {
        flex: 1;
        font-size: 18px;
        font-weight: 500;
        transition: all 0.4s ease;
    }

    .rank-item .rank-score {
        font-family: "JetBrains Mono", monospace;
        font-size: 16px;
        font-weight: 600;
        color: #6c8cff;
    }

    /* 排行榜顶部高亮 */
    .rank-item.top-1 {
        background: linear-gradient(90deg, rgba(108, 140, 255, 0.15), transparent);
        border-color: rgba(108, 140, 255, 0.3);
        box-shadow: 0 4px 20px rgba(108, 140, 255, 0.1);
    }
    .rank-item.top-1 .rank-num { color: #6c8cff; }
    .rank-item.top-1 .rank-name { color: #ffffff; font-weight: 700; font-size: 20px; }
    .rank-item.top-1 .rank-score { color: #ffffff; }

    .rank-item.top-2 { border-left: 3px solid rgba(108, 140, 255, 0.6); }
    .rank-item.top-3 { border-left: 3px solid rgba(108, 140, 255, 0.4); }

    /* 中奖弹窗样式 */

    /* 头像样式 */
    .winner-avatar-container {
        margin: 20px auto;
        width: 180px;
        height: 180px;
        border-radius: 50%;
        padding: 4px;
        background: linear-gradient(135deg, #6c8cff, #ffffff);
        box-shadow: 0 0 30px rgba(108, 140, 255, 0.5);
        display: flex;
        align-items: center;
        justify-content: center;
        animation: pulseAvatar 2s infinite alternate;
    }

    .winner-avatar {
        width: 100%;
        height: 100%;
        border-radius: 50%;
        object-fit: cover;
        border: 4px solid #1a1d24; /* 内圈深色边，增加立体感 */
    }

    /* 如果没有照片，隐藏相框 */
    .winner-avatar-container:has(img[style*="display: none"]) {
        display: none;
    }

    @keyframes pulseAvatar {
        0% { transform: scale(1); box-shadow: 0 0 20px rgba(108, 140, 255, 0.3); }
        100% { transform: scale(1.05); box-shadow: 0 0 50px rgba(108, 140, 255, 0.8); }
    }
    
    /* ==========================================
       中奖弹窗大改版：巨型正方形
       ========================================== */
    .winner-modal {
        position: fixed;
        top: 0; left: 0; width: 100%; height: 100%;
        background: rgba(0, 0, 0, 0.85);
        backdrop-filter: blur(15px);
        display: flex;
        align-items: center;
        justify-content: center;
        z-index: 9999;
        opacity: 0;
        pointer-events: none;
        transition: opacity 0.5s ease;
    }

    .winner-modal.show {
        opacity: 1;
        pointer-events: auto;
    }

    .winner-content {
        background: linear-gradient(135deg, #1a1d24, #0b0d11);
        border: 4px solid #6c8cff;
        border-radius: 20px;
        padding: 40px 80px;
        text-align: center;
        box-shadow: 0 40px 150px rgba(108, 140, 255, 0.6), inset 0 0 50px rgba(108, 140, 255, 0.2);
        transform: scale(0.8) translateY(20px);
        transition: transform 0.6s cubic-bezier(0.175, 0.885, 0.32, 1.275);
        position: relative;
        overflow: hidden;
        min-width: 60vw; /* 弹窗宽度至少占屏幕 60% */
        max-width: 90vw;
    }

    /* 背景旋转光效 */
    .winner-content::before {
        content: '';
        position: absolute;
        top: -50%; left: -50%;
        width: 200%; height: 200%;
        background: conic-gradient(transparent, rgba(108, 140, 255, 0.15), transparent 30%);
        animation: rotateGlow 4s linear infinite;
        z-index: -1;
    }

    .winner-modal.show .winner-content {
        transform: scale(1) translateY(0);
    }

    .winner-icon {
        font-size: 80px;
        margin-bottom: 10px;
        animation: bouncePop 1s infinite alternate;
    }

    .winner-text {
        font-size: 28px;
        font-weight: 600;
        color: rgba(255, 255, 255, 0.8);
        letter-spacing: 5px;
        margin-bottom: 20px;
        text-transform: uppercase;
    }

    /* 🚨 巨型正方形相框 */
    .winner-avatar-container {
        margin: 20px auto;
        width: 450px;        /* 照片宽度 */
        height: 450px;       /* 照片高度，和宽度一样就是正方形 */
        border-radius: 10px; /* 微微的圆角，看起来不那么死板 */
        padding: 5px;
        background: linear-gradient(135deg, #6c8cff, #ffffff, #6c8cff);
        box-shadow: 0 0 80px rgba(108, 140, 255, 0.8);
        display: flex;
        align-items: center;
        justify-content: center;
        animation: pulseAvatar 2s infinite alternate;
    }

    .winner-avatar {
        width: 100%;
        height: 100%;
        border-radius: 8px; /* 内图圆角 */
        object-fit: cover;  /* 确保照片填满正方形且不变形 */
        border: 6px solid #1a1d24;
    }

    /* 名字更大更亮 */
    .winner-name {
        font-size: 80px; 
        font-weight: 900;
        background: linear-gradient(135deg, #ffffff 30%, #6c8cff);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        text-shadow: 0 10px 60px rgba(108, 140, 255, 0.8);
        margin-top: 10px;
        margin-bottom: 10px;
        animation: glowText 2s infinite alternate;
    }

    /* 动画 */
    @keyframes bouncePop {
        0% { transform: translateY(0) scale(1); }
        100% { transform: translateY(-15px) scale(1.15); }
    }

    @keyframes glowText {
        0% { filter: drop-shadow(0 0 10px rgba(108, 140, 255, 0.3)); }
        100% { filter: drop-shadow(0 0 30px rgba(108, 140, 255, 0.8)); }
    }

</style>

<script src="https://www.youtube.com/iframe_api"></script>

</head>

<body>

    <!-- Local Music Player -->
    <audio id="lunchMusic" preload="auto"></audio>

    <canvas id="snowCanvas" style="position: fixed; top: 0; left: 0; width: 100%; height: 100%; pointer-events: none; z-index: 9998;"></canvas>
    <div class="app">
    <!-- ===== WINTER SCENE (snow bank + trees + cabin) ===== -->
    <div id="snowBank"></div>

    <div id="winterScene">
        <svg viewBox="0 0 1600 140" preserveAspectRatio="xMidYMax slice" style="width:100%;height:100%;">
            <!-- Cabin -->
            <g transform="translate(120, 40)">
                <rect x="0" y="30" width="90" height="60" fill="#6b4226" rx="3"/>
                <polygon points="-8,30 45,-5 98,30" fill="#8b1a1a"/>
                <rect x="12" y="48" width="18" height="18" fill="#ffe680"/>
                <rect x="58" y="48" width="18" height="18" fill="#ffe680"/>
                <rect x="36" y="60" width="18" height="30" fill="#3d2414"/>
                <!-- Smoke -->
                <circle cx="70" cy="10" r="5" fill="rgba(255,255,255,0.35)">
                    <animate attributeName="cy" values="10;0;-8" dur="3s" repeatCount="indefinite"/>
                    <animate attributeName="opacity" values="0.4;0.2;0" dur="3s" repeatCount="indefinite"/>
                </circle>
            </g>
            <!-- Pine trees -->
            <g fill="#1f4d2e">
                <polygon points="300,110 330,50 360,110"/>
                <polygon points="300,80 330,30 360,80" fill="#2a6b3d"/>
                <polygon points="420,120 455,55 490,120"/>
                <polygon points="420,85 455,30 490,85" fill="#2a6b3d"/>
                <polygon points="560,115 590,60 620,115"/>
                <polygon points="560,85 590,40 620,85" fill="#2a6b3d"/>
                <polygon points="1300,110 1335,45 1370,110"/>
                <polygon points="1300,75 1335,25 1370,75" fill="#2a6b3d"/>
                <polygon points="1450,120 1480,55 1510,120"/>
            </g>
            <!-- Snow caps on trees -->
            <g fill="#ffffff">
                <polygon points="312,95 330,55 348,95"/>
                <polygon points="432,100 455,60 478,100"/>
                <polygon points="572,95 590,65 608,95"/>
                <polygon points="1312,95 1335,50 1358,95"/>
            </g>
        </svg>
    </div>

    <!-- ===== SANTA + REINDEER SLEIGH ===== -->
    <div id="santaTrail"></div>
    <div id="santaSleigh" aria-hidden="true">
        <svg viewBox="0 0 300 120">
            <g class="sleigh-group">
                <!-- Reindeer body -->
                <ellipse cx="80" cy="70" rx="34" ry="18" fill="#8b5a2b"/>
                <!-- Reindeer head -->
                <ellipse cx="48" cy="52" rx="14" ry="11" fill="#8b5a2b"/>
                <!-- Antlers -->
                <path d="M42 44 L38 30 M42 44 L50 30 M42 44 L34 36" stroke="#5a3616" stroke-width="2" fill="none" stroke-linecap="round"/>
                <!-- Red nose -->
                <circle cx="36" cy="54" r="3.5" fill="#ff2d2d"/>
                <!-- Eye -->
                <circle cx="44" cy="48" r="1.2" fill="#111"/>
                <!-- Legs (front, back) -->
                <line class="leg-front" x1="66" y1="85" x2="66" y2="108" stroke="#5a3616" stroke-width="3" stroke-linecap="round"/>
                <line class="leg-front" x1="74" y1="85" x2="74" y2="108" stroke="#5a3616" stroke-width="3" stroke-linecap="round"/>
                <line class="leg-back"  x1="96" y1="85" x2="96" y2="108" stroke="#5a3616" stroke-width="3" stroke-linecap="round"/>
                <line class="leg-back"  x1="104" y1="85" x2="104" y2="108" stroke="#5a3616" stroke-width="3" stroke-linecap="round"/>
                <!-- Reins -->
                <path d="M60 56 Q110 40 150 55" stroke="#a0522d" stroke-width="1.5" fill="none"/>
                <!-- Sleigh -->
                <path d="M140 70 Q150 90 190 90 L230 90 Q250 90 250 70 L250 55 L140 55 Z" fill="#c0392b"/>
                <!-- Sleigh runner -->
                <path d="M140 92 Q170 100 230 96 L260 92" stroke="#b8860b" stroke-width="3" fill="none" stroke-linecap="round"/>
                <!-- Gift bag -->
                <rect x="200" y="40" width="28" height="24" rx="3" fill="#2e8b57"/>
                <path d="M205 40 L205 32 Q214 20 223 32 L223 40" fill="none" stroke="#ffd700" stroke-width="1.5"/>
                <!-- Santa -->
                <circle cx="175" cy="38" r="10" fill="#ffd9b3"/>                     <!-- face -->
                <circle cx="175" cy="38" r="11" fill="none" stroke="#fff" stroke-width="2"/>
                <path d="M165 34 Q175 24 185 34 L185 40 Q175 34 165 40 Z" fill="#c0392b"/>  <!-- hat -->
                <circle cx="175" cy="23" r="3" fill="#fff"/>                          <!-- pom-pom -->
                <circle cx="171" cy="37" r="1.3" fill="#111"/>                        <!-- eye -->
                <circle cx="179" cy="37" r="1.3" fill="#111"/>
                <path d="M171 42 Q175 45 179 42" stroke="#fff" stroke-width="2" fill="none" stroke-linecap="round"/> <!-- beard -->
                <path d="M160 48 L190 48 L185 62 L165 62 Z" fill="#c0392b"/>          <!-- coat -->
                <rect x="172" y="48" width="6" height="14" fill="#fff"/>              <!-- coat trim -->
                <!-- Arm holding reins -->
                <path d="M160 52 Q145 52 150 56" stroke="#c0392b" stroke-width="4" fill="none" stroke-linecap="round"/>
            </g>
        </svg>
    </div>

    <!-- Shoveler 1 -->
    <div class="shoveler" id="shoveler1" style="left: 18%;">
        <svg viewBox="0 0 70 110" width="100%" height="100%">
            <!-- Head -->
            <circle cx="35" cy="22" r="12" fill="#ffd9b3"/>
            <!-- Hat -->
            <path d="M20 18 Q35 2 50 18 Z" fill="#2e8b57"/>
            <rect x="18" y="16" width="34" height="6" fill="#2e8b57" rx="2"/>
            <circle cx="35" cy="6" r="3" fill="#fff"/>
            <!-- Eyes -->
            <circle cx="31" cy="22" r="1.5" fill="#111"/>
            <circle cx="39" cy="22" r="1.5" fill="#111"/>
            <!-- Scarf -->
            <rect x="26" y="32" width="18" height="5" fill="#c0392b" rx="2"/>
            <!-- Body -->
            <path d="M24 38 L46 38 L48 70 L22 70 Z" fill="#c0392b"/>
            <!-- Legs -->
            <rect x="26" y="70" width="7" height="32" fill="#2c2c2c"/>
            <rect x="37" y="70" width="7" height="32" fill="#2c2c2c"/>
            <!-- Arm + shovel -->
            <g class="shovel-arm" style="transform-origin: 46px 40px;">
                <rect x="42" y="38" width="20" height="4" fill="#8b5a2b" rx="2"/>
                <rect x="58" y="36" width="8" height="12" fill="#b0b0b0" rx="1"/>
            </g>
        </svg>
    </div>

    <!-- Shoveler 2 (mirrored) -->
    <div class="shoveler" id="shoveler2" style="right: 18%;">
        <svg viewBox="0 0 70 110" width="100%" height="100%" style="transform: scaleX(-1);">
            <circle cx="35" cy="22" r="12" fill="#ffd9b3"/>
            <path d="M20 18 Q35 2 50 18 Z" fill="#2e8b57"/>
            <rect x="18" y="16" width="34" height="6" fill="#2e8b57" rx="2"/>
            <circle cx="35" cy="6" r="3" fill="#fff"/>
            <circle cx="31" cy="22" r="1.5" fill="#111"/>
            <circle cx="39" cy="22" r="1.5" fill="#111"/>
            <rect x="26" y="32" width="18" height="5" fill="#c0392b" rx="2"/>
            <path d="M24 38 L46 38 L48 70 L22 70 Z" fill="#c0392b"/>
            <rect x="26" y="70" width="7" height="32" fill="#2c2c2c"/>
            <rect x="37" y="70" width="7" height="32" fill="#2c2c2c"/>
            <g class="shovel-arm" style="transform-origin: 46px 40px;">
                <rect x="42" y="38" width="20" height="4" fill="#8b5a2b" rx="2"/>
                <rect x="58" y="36" width="8" height="12" fill="#b0b0b0" rx="1"/>
            </g>
        </svg>
    </div>

    <header class="header">
        <div class="brand">
            <div class="brand-mark">✦</div>
            <div class="brand-title">GLOBAL TIMES</div>
        </div>
        <div style="display:flex;align-items:center;gap:16px;">
            <button id="scoutBtn" class="scout-btn" onclick="toggleScoutMode()">
                👁️ Scout Mode: OFF
            </button>
            <div class="today" id="today"></div>
        </div>
        <!-- Scout Mode Pop Out Window -->
        <div class="scout-toast" id="scoutToast">
            <div class="toast-icon" id="toastIcon">👁️</div>
            <div class="toast-title" id="toastTitle">Scout Mode Activated</div>
            <div class="toast-sub" id="toastSub">Shipment page will be skipped</div>
        </div>
    </header>

    <!-- ============================================================
         PAGE 1 — WORLD CLOCK
         ============================================================ -->
    <section class="page active" id="clockPage">
        <div class="section-head">
            <div class="section-title"><span class="icon">◷</span> World Clock</div>
            <div class="section-subtitle">Local time across I-CHAMP offices</div>
        </div>
        <div class="clock-grid" id="clockGrid"></div>
    </section>

    <!-- ============================================================
         PAGE 2 — HOLIDAYS
         ============================================================ -->
    <section class="page" id="holidayPage">
        <div class="section-head">
            <div class="section-title"><span class="icon">◫</span> Upcoming Holidays</div>
            <div style="display:flex;align-items:center;gap:12px;">
                <div class="view-toggle" id="holidayToggle">
                    <button data-view="list">📋 List</button>
                    <button class="active" data-view="calendar">📅 Calendar</button>
                </div>
            </div>
        </div>

        <div class="holiday-grid" id="holidayGrid"></div>
        <div class="holiday-calendar" id="holidayCalendar"></div>
    </section>

    <!-- ============================================================
         PAGE 3 — SHIPMENT
         ============================================================ -->
    <section class="page" id="shipmentPage">
        <div class="section-head">
            <div class="section-title"><span class="icon">▣</span> Shipment Tracker</div>
            <div style="display:flex;align-items:center;gap:12px;">
                <div class="view-toggle" id="shipmentToggle">
                    <button data-view="cards">🃏 Cards</button>
                    <button data-view="calendar">📅 Calendar</button>
                    <button class="active" data-view="timeline">📋 Timeline</button>
                </div>
            </div>
        </div>

        <div class="shipment-wrapper" id="shipmentWrapper">
            <div class="shipment-track" id="shipmentTrack"></div>
            <div class="shipment-dots" id="shipmentDots"></div>
        </div>

        <div class="shipment-calendar-view" id="shipmentCalendarView">
            <div id="shipmentCalendarContainer" style="flex:1;display:none;flex-direction:column;gap:4px;"></div>
            <div class="shipment-timeline" id="shipmentTimeline" style="display:flex;"></div>
        </div>
    </section>

    <!-- ============================================================
     PAGE 4 — TODAY NEWS
     ============================================================ -->
    <section class="page" id="newsPage">
        <div class="section-head">
            <div class="section-title"><span class="icon">🎄</span> Season's Greetings</div>
            <div class="section-subtitle" style="font-size: 20px; font-weight: 700; color: #FFD700; letter-spacing: 0.3px; text-shadow: 0 0 15px rgba(255, 215, 0, 0.4);">
            🎅 Merry Christmas & Ready for Happy New Year! 🎁
            </div>
        </div>

        <div class="news-wrapper" id="newsWrapper"> 
            <div class="xmas-card">
                <img class="news-image active" id="newsImg0" src="" alt="News 1" />
                <img class="news-image" id="newsImg1" src="" alt="News 2" />
                <img class="news-image" id="newsImg2" src="" alt="News 3" />
                <img class="news-image" id="newsImg3" src="" alt="News 4" />
                <img class="news-image" id="newsImg4" src="" alt="News 5" />
            </div>

            <div class="news-dots" id="newsDots" style="bottom: 30px; z-index: 10;">
                <span class="ndot active"></span>
                <span class="ndot"></span>
                <span class="ndot"></span>
                <span class="ndot"></span>
                <span class="ndot"></span>
            </div>
        </div>
    </section>

    <!-- ============================================================
         PAGE 5 — MYSTERIOUS WHEEL
         ============================================================ -->
    <section class="page" id="wheelPage">
        <div class="section-head">
            <div class="section-title"><span class="icon">🔮</span> Mysterious Wheel</div>
            <div class="section-subtitle">Who will be the chosen one?</div>
        </div>

        <div class="wheel-container">
            <div class="wheel-area">
                <div class="wheel-pointer"></div>
                <!-- 图2风格的中心文字按钮 -->
                <button class="spin-btn" id="spinBtn" onclick="spinWheel()">
                    Click to<br><span>SPIN</span><br>or press<br>ctrl+enter
                </button>
                <canvas id="wheelCanvas" width="1200" height="1200"></canvas>
            </div>

            <div class="rank-area">
                <div class="rank-title">MYSTERYBOARD</div>
                <div class="rank-list" id="rankList"></div>
            </div>
        </div>

        <!-- 中奖弹窗 -->
        <div class="winner-modal" id="winnerModal">
            <div class="winner-content">
                <div class="winner-icon">🎉</div>
                <div class="winner-text">Picture Selected</div>
                
                <!-- 新增：头像展示区 -->
                <div class="winner-avatar-container">
                    <img id="winnerAvatar" class="winner-avatar" src="" alt="Winner" style="display:none;">
                </div>

                <div class="winner-name" id="winnerName">Name</div>
                <div style="margin-top: 20px; font-size: 14px; color: rgba(255,255,255,0.4); letter-spacing: 2px;">
                    * Your 30 Oct's Avatar *
                </div>
            </div>
        </div>
    </section>

    <!-- ===== 页面切换按钮 ===== -->
        <button class="nav-arrow nav-left" onclick="changePage(-1)" aria-label="Previous page">‹</button>
        <button class="nav-arrow nav-right" onclick="changePage(1)" aria-label="Next page">›</button>

        <div class="page-indicator">
            <span class="dot active" id="dot0"></span>
            <span class="dot" id="dot1"></span>
            <span class="dot" id="dot2"></span>
            <span class="dot" id="dot3"></span>
            <span class="dot" id="dot4"></span>
            &nbsp; <span id="pageLabel">World Clock</span>
        </div>
    </div>
</div>



<script>
/* ============================================================
   DATA
   ============================================================ */

   /* ============================================================
   WINTER SCENE CONTROLLER
   - Snow accumulates over time (snowBank height grows)
   - Every 30 min: Santa + sleigh + reindeer fly across the top
   - Every 10 min: two shovelers come out, clear snow, leave
   ============================================================ */

    (function () {
        const snowBank   = document.getElementById('snowBank');
        const santa      = document.getElementById('santaSleigh');
        const santaTrail = document.getElementById('santaTrail');
        const shoveler1  = document.getElementById('shoveler1');
        const shoveler2  = document.getElementById('shoveler2');

        const MAX_SNOW_HEIGHT = 90;       // px — how high the snow bank can get
        const SNOW_TICK_MS    = 5000;     // how often snow grows
        const SNOW_GROWTH     = 0.6;      // px per tick → ~7px/min, caps in ~13 min

        const SANTA_INTERVAL_MS   = 30 * 60 * 1000;   // 30 minutes
        const SHOVEL_INTERVAL_MS  = 10 * 60 * 1000;   // 10 minutes

        let snowHeight = 12;              // start with a small drift

        /* -------- Snow accumulation -------- */
        function growSnow() {
            if (snowHeight < MAX_SNOW_HEIGHT) {
                snowHeight = Math.min(MAX_SNOW_HEIGHT, snowHeight + SNOW_GROWTH);
                snowBank.style.height = snowHeight + 'px';
            }
        }
        setInterval(growSnow, SNOW_TICK_MS);

        /* -------- Santa flyby -------- */
        let santaFlying = false;

        function flySanta() {
            if (santaFlying) return;      // don't overlap if timer fires while in flight
            santaFlying = true;

            const startLeft = -320;
            const endLeft   = window.innerWidth + 40;
            const duration  = 9000;       // 9 seconds to cross the screen
            const startTime = performance.now();

            santa.style.transition = 'none';
            santa.style.left = startLeft + 'px';
            santaTrail.style.left = startLeft + 'px';
            santaTrail.style.width = '300px';
            santa.classList.add('flying');
            santaTrail.classList.add('flying');

            function step(now) {
                const t = Math.min(1, (now - startTime) / duration);
                const eased = t; // linear feels right for a flyby
                const left = startLeft + (endLeft - startLeft) * eased;
                santa.style.left = left + 'px';
                santaTrail.style.left = (left - 260) + 'px';
                santaTrail.style.width = '260px';

                if (t < 1) {
                    requestAnimationFrame(step);
                } else {
                    santa.classList.remove('flying');
                    santaTrail.classList.remove('flying');
                    santaFlying = false;
                }
            }
            requestAnimationFrame(step);
        }

        /* -------- Shovelers -------- */
        let shoveling = false;

        function spawnSnowSpray(originX, originY) {
            for (let i = 0; i < 6; i++) {
                const p = document.createElement('div');
                p.className = 'snow-spray';
                p.style.left = originX + 'px';
                p.style.bottom = originY + 'px';
                p.style.animationDelay = (i * 60) + 'ms';
                document.body.appendChild(p);
                setTimeout(() => p.remove(), 1000);
            }
        }

        function clearSnow() {
            if (shoveling) return;
            shoveling = true;

            // Fade in the shovel crew
            shoveler1.classList.add('working');
            shoveler2.classList.add('working');

            // Wait a beat, then start clearing (animated shrink of the snow bank)
            setTimeout(() => {
                let current = snowHeight;
                const target = 8;                 // leave a thin layer
                const stepAmount = 2;
                const clearTimer = setInterval(() => {
                    if (current > target) {
                        current -= stepAmount;
                        snowHeight = Math.max(target, current);
                        snowBank.style.height = snowHeight + 'px';
                    } else {
                        clearInterval(clearTimer);
                    }
                }, 120);

                // Snow spray puffs at each shoveler
                const sprayTimer = setInterval(() => {
                    const r1 = shoveler1.getBoundingClientRect();
                    const r2 = shoveler2.getBoundingClientRect();
                    spawnSnowSpray(r1.left + 50, window.innerHeight - 60);
                    spawnSnowSpray(r2.right - 50, window.innerHeight - 60);
                }, 300);

                // Stop shoveling after 6 seconds
                setTimeout(() => {
                    clearInterval(sprayTimer);
                    shoveler1.classList.remove('working');
                    shoveler2.classList.remove('working');
                    shoveling = false;
                }, 6000);
            }, 800);
        }

        /* -------- Schedules -------- */
        // First flyby a bit sooner than 30 min so it's visible on load.
        // (Remove this setTimeout if you want strict 30-min cadence.)
        setTimeout(flySanta, 20000);
        setInterval(flySanta, SANTA_INTERVAL_MS);

        // First shovel crew a bit sooner than 10 min.
        setTimeout(clearSnow, 25000);
        setInterval(clearSnow, SHOVEL_INTERVAL_MS);

        // React to resize so the flyby end position is correct
        window.addEventListener('resize', () => {
            // nothing to update mid-flight; the next flyby will use the new width
        });

        // Kick off snow at the starting height
        snowBank.style.height = snowHeight + 'px';
    })();

const CLOCKS = [
    { code: "TH", name: "Thailand",      tz: "Asia/Bangkok",       countryCode: "th" },
    { code: "SG", name: "Singapore",     tz: "Asia/Singapore",     countryCode: "sg" },
    { code: "MY", name: "Malaysia",      tz: "Asia/Kuala_Lumpur",  countryCode: "my" },
    { code: "CN", name: "China",         tz: "Asia/Shanghai",      countryCode: "cn" },
    { code: "JP", name: "Japan",         tz: "Asia/Tokyo",         countryCode: "jp" },
    { code: "US", name: "USA",           tz: "America/New_York",   countryCode: "us" },
    { code: "UK", name: "United Kingdom",tz: "Europe/London",      countryCode: "gb" },
    { code: "DE", name: "Germany",       tz: "Europe/Berlin",      countryCode: "de" }
];

const HOLIDAYS = [
    // ============================================================
    // 2026 Remaining Holidays
    // ============================================================
    { code:"SG", country:"Singapore", date:"2026-11-08", name:"Deepavali" },
    { code:"MY", country:"Malaysia", date:"2026-11-08", name:"Deepavali" },
    { code:"US", country:"USA", date:"2026-11-11", name:"Veterans Day" },
    { code:"US", country:"USA", date:"2026-11-26", name:"Thanksgiving Day" },
    { code:"SG", country:"Singapore", date:"2026-12-25", name:"Christmas Day" },
    { code:"MY", country:"Malaysia", date:"2026-12-25", name:"Christmas Day" },
    { code:"UK", country:"United Kingdom", date:"2026-12-25", name:"Christmas Day" },
    { code:"TH", country:"Thailand", date:"2026-12-31", name:"New Year's Eve" },

    // ============================================================
    // 2027 Public Holidays (Enhanced)
    // ============================================================
    
    // --- January ---
    { code:"TH", country:"Thailand", date:"2027-01-01", name:"New Year's Day" },
    { code:"SG", country:"Singapore", date:"2027-01-01", name:"New Year's Day" },
    { code:"CN", country:"China", date:"2027-01-01", name:"New Year's Day" },
    { code:"JP", country:"Japan", date:"2027-01-01", name:"New Year's Day" },
    { code:"US", country:"USA", date:"2027-01-01", name:"New Year's Day" },
    { code:"UK", country:"United Kingdom", date:"2027-01-01", name:"New Year's Day" },
    { code:"DE", country:"Germany", date:"2027-01-01", name:"New Year's Day" },
    { code:"JP", country:"Japan", date:"2027-01-11", name:"Coming of Age Day" },
    { code:"US", country:"USA", date:"2027-01-18", name:"Martin Luther King Jr. Day" },
    { code:"KO", country:"South Korea", date:"2027-01-01", name:"New Year's Day" },
    { code:"TW", country:"Taiwan", date:"2027-01-01", name:"Founding Day / New Year's Day" },

    // --- February ---
    { code:"CN", country:"China", date:"2027-02-05", name:"Spring Festival / CNY" },
    { code:"SG", country:"Singapore", date:"2027-02-06", name:"Chinese New Year" },
    { code:"MY", country:"Malaysia", date:"2027-02-06", name:"Chinese New Year" },
    { code:"SG", country:"Singapore", date:"2027-02-08", name:"CNY (Substitute)" },
    { code:"JP", country:"Japan", date:"2027-02-11", name:"National Foundation Day" },
    { code:"US", country:"USA", date:"2027-02-15", name:"Presidents' Day" },
    { code:"TH", country:"Thailand", date:"2027-02-22", name:"Makha Bucha Day" },
    { code:"JP", country:"Japan", date:"2027-02-23", name:"Emperor's Birthday" },
    { code:"KO", country:"South Korea", date:"2027-02-06", name:"Seollal / Lunar New Year" },
     { code:"TW", country:"Taiwan", date:"2027-02-04", name:"Lunar New Year" },
      { code:"TW", country:"Taiwan", date:"2027-02-27", name:"Peace Memorial Day" },

    // --- March ---
    { code:"SG", country:"Singapore", date:"2027-03-10", name:"Hari Raya Puasa" },
    { code:"MY", country:"Malaysia", date:"2027-03-10", name:"Hari Raya Aidilfitri" },
    { code:"SG", country:"Singapore", date:"2027-03-26", name:"Good Friday" },
    { code:"DE", country:"Germany", date:"2027-03-26", name:"Good Friday" },
    { code:"UK", country:"United Kingdom", date:"2027-03-26", name:"Good Friday" },
    { code:"DE", country:"Germany", date:"2027-03-29", name:"Easter Monday" },
    { code:"UK", country:"United Kingdom", date:"2027-03-29", name:"Easter Monday" },
    { code:"KO", country:"South Korea", date:"2027-03-01", name:"Independence Movement Day" },

    // --- April ---
    { code:"CN", country:"China", date:"2027-04-03", name:"Qingming Festival" },
    { code:"TH", country:"Thailand", date:"2027-04-06", name:"Chakri Memorial Day" },
    { code:"TH", country:"Thailand", date:"2027-04-13", name:"Songkran Festival" },
    { code:"TW", country:"Taiwan", date:"2027-04-03", name:"Children's Day & Tomb-Sweeping" },
    { code:"TW", country:"Taiwan", date:"2027-04-30", name:"Labour Day" },

    // --- May ---
    { code:"SG", country:"Singapore", date:"2027-05-01", name:"Labour Day" },
    { code:"MY", country:"Malaysia", date:"2027-05-01", name:"Labour Day" },
    { code:"DE", country:"Germany", date:"2027-05-01", name:"Labour Day" },
    { code:"CN", country:"China", date:"2027-05-01", name:"Labour Day" },
    { code:"TH", country:"Thailand", date:"2027-05-03", name:"Labour Day" },
    { code:"TH", country:"Thailand", date:"2027-05-04", name:"Coronation Day" },
    { code:"UK", country:"United Kingdom", date:"2027-05-03", name:"Early May Bank Holiday" },
    { code:"SG", country:"Singapore", date:"2027-05-17", name:"Hari Raya Haji" },
    { code:"MY", country:"Malaysia", date:"2027-05-17", name:"Hari Raya Haji" },
    { code:"DE", country:"Germany", date:"2027-05-17", name:"Whit Monday" },
    { code:"SG", country:"Singapore", date:"2027-05-20", name:"Vesak Day" },
    { code:"MY", country:"Malaysia", date:"2027-05-20", name:"Wesak Day" },
    { code:"TH", country:"Thailand", date:"2027-05-20", name:"Visakha Bucha Day" },
    { code:"US", country:"USA", date:"2027-05-31", name:"Memorial Day" },
    { code:"UK", country:"United Kingdom", date:"2027-05-31", name:"Spring Bank Holiday" },
    { code:"KO", country:"South Korea", date:"2027-05-01", name:"Labour Day" },
    { code:"KO", country:"South Korea", date:"2027-05-05", name:"Children's Day" },
    { code:"KO", country:"South Korea", date:"2027-05-13", name:"Buddha's Birthday" },

    // --- June ---
    { code:"TH", country:"Thailand", date:"2027-06-03", name:"Queen Suthida's Birthday" },
    { code:"CN", country:"China", date:"2027-06-09", name:"Dragon Boat Festival" },
    { code:"MY", country:"Malaysia", date:"2027-06-07", name:"Agong's Birthday" },
    { code:"US", country:"USA", date:"2027-06-18", name:"Juneteenth" },
    { code:"KO", country:"South Korea", date:"2027-06-06", name:"Memorial Day" },
     { code:"TW", country:"Taiwan", date:"2027-06-09", name:"Dragon Boat Festival" },

    // --- July ---
    { code:"US", country:"USA", date:"2027-07-05", name:"Independence Day (Obs)" },
    { code:"JP", country:"Japan", date:"2027-07-19", name:"Marine Day" },
    { code:"TH", country:"Thailand", date:"2027-07-19", name:"Asanha Bucha Day" },
    { code:"TH", country:"Thailand", date:"2027-07-28", name:"King's Birthday" },
    { code:"KO", country:"South Korea", date:"2027-07-17", name:"Constitution Day" },

    // --- August ---
    { code:"SG", country:"Singapore", date:"2027-08-09", name:"National Day" },
    { code:"JP", country:"Japan", date:"2027-08-11", name:"Mountain Day" },
    { code:"TH", country:"Thailand", date:"2027-08-12", name:"Mother's Day" },
    { code:"MY", country:"Malaysia", date:"2027-08-31", name:"Merdeka Day" },
    { code:"UK", country:"United Kingdom", date:"2027-08-30", name:"Summer Bank Holiday" },
    { code:"KO", country:"South Korea", date:"2027-08-15", name:"Liberation Day" },

    // --- September ---
    { code:"US", country:"USA", date:"2027-09-06", name:"Labor Day" },
    { code:"CN", country:"China", date:"2027-09-15", name:"Mid-Autumn Festival" },
    { code:"MY", country:"Malaysia", date:"2027-09-16", name:"Malaysia Day" },
    { code:"JP", country:"Japan", date:"2027-09-20", name:"Respect for the Aged Day" },
    { code:"JP", country:"Japan", date:"2027-09-23", name:"Autumnal Equinox Day" },
    { code:"KO", country:"South Korea", date:"2027-09-14", name:"Chuseok / Korean Thanksgiving" },
    { code:"TW", country:"Taiwan", date:"2027-09-15", name:"Mid-Autumn Festival" },
    { code:"TW", country:"Taiwan", date:"2027-09-28", name:"Teachers' Day" },

    // --- October ---
    { code:"CN", country:"China", date:"2027-10-01", name:"National Day" },
    { code:"DE", country:"Germany", date:"2027-10-03", name:"German Unity Day" },
    { code:"US", country:"USA", date:"2027-10-11", name:"Columbus Day" },
    { code:"JP", country:"Japan", date:"2027-10-11", name:"Sports Day" },
    { code:"TH", country:"Thailand", date:"2027-10-13", name:"King Bhumibol Memorial" },
    { code:"TH", country:"Thailand", date:"2027-10-25", name:"Chulalongkorn Day" },
    { code:"SG", country:"Singapore", date:"2027-10-28", name:"Deepavali" },
    { code:"MY", country:"Malaysia", date:"2027-10-28", name:"Deepavali" },
    { code:"KO", country:"South Korea", date:"2027-10-03", name:"National Foundation Day" },
    { code:"KO", country:"South Korea", date:"2027-10-09", name:"Hangul Day" },
    { code:"TW", country:"Taiwan", date:"2027-10-09", name:"National Day" },
    { code:"TW", country:"Taiwan", date:"2027-10-23", name:"Taiwan Retrocession Day" },

    // --- November ---
    { code:"JP", country:"Japan", date:"2027-11-03", name:"Culture Day" },
    { code:"US", country:"USA", date:"2027-11-11", name:"Veterans Day" },
    { code:"JP", country:"Japan", date:"2027-11-23", name:"Labour Thanksgiving Day" },
    { code:"US", country:"USA", date:"2027-11-25", name:"Thanksgiving Day" },

    // --- December ---
    { code:"TH", country:"Thailand", date:"2027-12-06", name:"Father's Day" },
    { code:"TH", country:"Thailand", date:"2027-12-10", name:"Constitution Day" },
    { code:"US", country:"USA", date:"2027-12-24", name:"Christmas Day (Obs)" },
    { code:"SG", country:"Singapore", date:"2027-12-25", name:"Christmas Day" },
    { code:"MY", country:"Malaysia", date:"2027-12-25", name:"Christmas Day" },
    { code:"DE", country:"Germany", date:"2027-12-25", name:"Christmas Day" },
    { code:"DE", country:"Germany", date:"2027-12-26", name:"Second Day of Christmas" },
    { code:"UK", country:"United Kingdom", date:"2027-12-27", name:"Christmas Day (Sub)" },
    { code:"UK", country:"United Kingdom", date:"2027-12-28", name:"Boxing Day (Sub)" },
    { code:"TH", country:"Thailand", date:"2027-12-31", name:"New Year's Eve" },
    { code:"KO", country:"South Korea", date:"2027-12-25", name:"Christmas Day" },
    { code:"TW", country:"Taiwan", date:"2027-12-24", name:"Constitution Day" },
     { code:"TW", country:"Taiwan", date:"2027-12-31", name:"New Year's Day 2028 (Sub)" },
];

const SHIPMENTS = [
    // ─── Kept (future dates) ─────────────────────────────────
    {
        company: "CDZ",
        eta: "2026-12-28",
        po: "CDZ Batch 16",
        cargoDetails: "Scan Shipping Ocean · ETD DEHAM: 15 Nov · ETA SGSIN: 28 Dec",
        mode: "sea",
        tracking: "",
        status: "on-time"
    },
    {
        company: "Digikey",
        eta: "TBA",
        po: "",
        cargoDetails: "",
        mode: "air",
        tracking: "552448430158",
        status: "on-time"
    },
    {
        company: "CD2",
        eta: "2026-12-03",
        po: "CD2 batch 22",
        cargoDetails: "ETD 3 Dec · 260.00 KG",
        mode: "air",
        tracking: "880084294078",
        status: "on-time"
    },
    {
        company: "CDZ",
        eta: "2026-12-03",
        po: "CDZ batch 23",
        cargoDetails: "ETD 3 Dec · 265 KG",
        mode: "air",
        tracking: "880097689210",
        status: "on-time"
    },
    {
        company: "Southco",
        eta: "TBA",
        po: "",
        cargoDetails: "",
        mode: "air",
        tracking: "880142923298",
        status: "on-time"
    },
    {
        company: "Bollhoff FedEx",
        eta: "TBA",
        po: "",
        cargoDetails: "ETD 27 Nov > ETD 26 Nov",
        mode: "air",
        tracking: "880095390109",
        status: "on-time"
    },
    // ─── Arrived (ETA passed) ────────────────────────────────
    {
        company: "WUXI HQT TECHNOLOGY",
        eta: "2026-11-23",
        po: "",
        cargoDetails: "ETD CNSHA: 05 Nov > 09 Nov · ETA SGSIN: TBA > 19 Nov > 22 Nov > 23 Nov · Volume: 10 packages / 5756.72 kgs / 8.337 m3",
        mode: "sea",
        tracking: "",
        status: "arrived"
    },
    {
        company: "Rivetech Fasteners",
        eta: "2026-11-22",
        po: "",
        cargoDetails: "ETD TWKAO: 10 Nov > 16 Nov > 17 Nov · ETD SGSIN: 15 Nov > 21 Nov > 22 Nov · Volume: 1 pallet / 559 kgs / 1 m3",
        mode: "sea",
        tracking: "",
        status: "arrived"
    },
    {
        company: "DONGGUAN NOEGEM PLASTIC PRODUCTS",
        eta: "2026-11-21",
        po: "",
        cargoDetails: "ETD CNSZX: 09 Nov > 13 Nov > 17 Nov · ETA SGSIN: 14 Nov > 21 Nov · Volume: 2 pallets / 1418.43 kgs / 1.5 m3",
        mode: "sea",
        tracking: "",
        status: "arrived"
    },
    {
        company: "Rivetech Fasteners",
        eta: "2026-11-23",
        po: "",
        cargoDetails: "ETD TWKAO: 10 Nov > 16 Nov > 17 Nov · ETD SGSIN: 15 Nov > 21 Nov > 22 Nov > 23 Nov · Volume: 1 pallet / 559 kgs / 1 m3",
        mode: "sea",
        tracking: "",
        status: "arrived"
    },
];

/* ============================================================
   UTILITY
   ============================================================ */

function dateOnly(iso) {
    if (!iso) return new Date(8640000000000000);   // far future → sorts last
    const [y,m,d] = iso.split("-").map(Number);
    return new Date(y, m - 1, d);
}

function formatDate(iso) {
    if (!iso) return "Unknown Date";
    const d = dateOnly(iso);
    return d.toLocaleDateString("en-GB", {
        day: "2-digit",
        month: "long",
        year: "numeric"
    });
}

/* Build the standard cargo line: PO + Cargo Details + (MODE) + Tracking */
function buildCargoLine(s) {
    const parts = [];
    if (s.po) parts.push("PO " + s.po);
    if (s.cargoDetails) parts.push(s.cargoDetails);
    if (s.mode) parts.push("(" + s.mode.toUpperCase() + ")");
    if (s.tracking) parts.push(s.tracking);
    return parts.join(" · ");
}

function formatShortDate(iso) {
    const d = dateOnly(iso);
    return d.toLocaleDateString("en-GB", {
        day: "2-digit",
        month: "short",
        year: "numeric"
    });
}

function daysUntil(iso) {
    const now = new Date();
    now.setHours(0,0,0,0);
    const target = dateOnly(iso);
    return Math.ceil((target - now) / 86400000);
}

function getMonthDays(year, month) {
    return new Date(year, month + 1, 0).getDate();
}

function getFirstDayOfMonth(year, month) {
    return new Date(year, month, 1).getDay();
}

function isToday(iso) {
    const now = new Date();
    now.setHours(0,0,0,0);
    const d = dateOnly(iso);
    return d.getTime() === now.getTime();
}

/* ============================================================
   CLOCK 逻辑
   ============================================================ */

const clockGrid = document.getElementById("clockGrid");

function makeClockCard(item) {
    const card = document.createElement("div");
    card.className = "clock-card";
    card.dataset.tz = item.tz;

    card.innerHTML = `
        <div class="clock-name">
            <img 
                src="https://flagcdn.com/24x18/${item.countryCode}.png"
                srcset="https://flagcdn.com/48x36/${item.countryCode}.png 2x"
                alt="${item.name}"
                style="width:32px;height:auto;border-radius:3px;vertical-align:middle;margin-right:10px;"
            />
            <span class="code">${item.code}</span>
            ${item.name}
        </div>
        <div class="clock-face">
            <div class="tick major" style="transform:translate(-50%,-50%) rotate(0deg)"></div>
            <div class="tick" style="transform:translate(-50%,-50%) rotate(30deg)"></div>
            <div class="tick" style="transform:translate(-50%,-50%) rotate(60deg)"></div>
            <div class="tick major" style="transform:translate(-50%,-50%) rotate(90deg)"></div>
            <div class="tick" style="transform:translate(-50%,-50%) rotate(120deg)"></div>
            <div class="tick" style="transform:translate(-50%,-50%) rotate(150deg)"></div>
            <div class="tick major" style="transform:translate(-50%,-50%) rotate(180deg)"></div>
            <div class="tick" style="transform:translate(-50%,-50%) rotate(210deg)"></div>
            <div class="tick" style="transform:translate(-50%,-50%) rotate(240deg)"></div>
            <div class="tick major" style="transform:translate(-50%,-50%) rotate(270deg)"></div>
            <div class="tick" style="transform:translate(-50%,-50%) rotate(300deg)"></div>
            <div class="tick" style="transform:translate(-50%,-50%) rotate(330deg)"></div>
            <span class="number" style="left:50%;top:13%">12</span>
            <span class="number" style="left:87%;top:50%">3</span>
            <span class="number" style="left:50%;top:87%">6</span>
            <span class="number" style="left:13%;top:50%">9</span>
            <div class="hand hour-hand"></div>
            <div class="hand minute-hand"></div>
            <div class="hand second-hand"></div>
            <div class="center-dot"></div>
        </div>
        <div class="digital">--:--:--</div>
        <div class="date">--</div>
    `;

    clockGrid.appendChild(card);
}

CLOCKS.forEach(makeClockCard);

function getParts(tz) {
    const now = new Date();
    const parts = new Intl.DateTimeFormat("en-GB", {
        timeZone: tz,
        hour12: false,
        year: "numeric",
        month: "2-digit",
        day: "2-digit",
        hour: "2-digit",
        minute: "2-digit",
        second: "2-digit",
        weekday: "long"
    }).formatToParts(now);
    const obj = {};
    parts.forEach(p => obj[p.type] = p.value);
    return {
        year: Number(obj.year),
        month: Number(obj.month),
        day: Number(obj.day),
        hour: Number(obj.hour),
        minute: Number(obj.minute),
        second: Number(obj.second),
        weekday: obj.weekday
    };
}

function updateClocks() {
    document.querySelectorAll(".clock-card").forEach(card => {
        const p = getParts(card.dataset.tz);
        const h = p.hour % 12;
        const hourDeg = h * 30 + p.minute * 0.5;
        const minuteDeg = p.minute * 6 + p.second * 0.1;
        const secondDeg = p.second * 6;
        card.querySelector(".hour-hand").style.transform = `translate(-50%, -100%) rotate(${hourDeg}deg)`;
        card.querySelector(".minute-hand").style.transform = `translate(-50%, -100%) rotate(${minuteDeg}deg)`;
        card.querySelector(".second-hand").style.transform = `translate(-50%, -100%) rotate(${secondDeg}deg)`;
        const time = [
            String(p.hour).padStart(2,"0"),
            String(p.minute).padStart(2,"0"),
            String(p.second).padStart(2,"0")
        ].join(":");
        const date = new Date(p.year, p.month - 1, p.day);
        const dateText = date.toLocaleDateString("en-GB", {
            weekday:"long",
            day:"2-digit",
            month:"long",
            year:"numeric"
        });
        card.querySelector(".digital").textContent = time;
        card.querySelector(".date").textContent = dateText;
    });
    const local = new Date();
    document.getElementById("today").textContent =
        local.toLocaleDateString("en-US", {
            weekday:"long",
            month:"long",
            day:"2-digit",
            year:"numeric"
        });
}

setInterval(updateClocks, 1000);
updateClocks();

/* ============================================================
   HOLIDAYS — 列表
   ============================================================ */

const holidayGrid = document.getElementById("holidayGrid");

function renderHolidays() {
    holidayGrid.innerHTML = "";
    const today = new Date();
    today.setHours(0,0,0,0);
    const future = HOLIDAYS
        .filter(h => dateOnly(h.date) >= today)
        .sort((a,b) => dateOnly(a.date) - dateOnly(b.date));
    future.forEach(h => {
        const card = document.createElement("div");
        card.className = "holiday-card";
        const d = daysUntil(h.date);
        const countdown = d === 0 ? "Today" : (d === 1 ? "Tomorrow" : `${d} days`);
        card.innerHTML = `
            <div class="holiday-country">
                <span class="country-code">${h.code}</span>
                ${h.country}
            </div>
            <div class="holiday-row">
                <div>
                    <div class="holiday-date">▣ &nbsp;${formatDate(h.date)}</div>
                    <div class="holiday-name" style="text-align:left;margin-top:4px">${h.name}</div>
                </div>
                <div class="days-left">${countdown}</div>
            </div>
        `;
        holidayGrid.appendChild(card);
    });
}

renderHolidays();

/* ============================================================
   HOLIDAYS — 月历（大字体 + 国家颜色）
   ============================================================ */

const holidayCalendar = document.getElementById("holidayCalendar");
let holidayCalMonth = new Date().getMonth();
let holidayCalYear = new Date().getFullYear();

function renderHolidayCalendar() {
    const firstDay = getFirstDayOfMonth(holidayCalYear, holidayCalMonth);
    const daysInMonth = getMonthDays(holidayCalYear, holidayCalMonth);
    const today = new Date();
    today.setHours(0,0,0,0);

    // 按国家分组假期
    const holidayMap = {};
    HOLIDAYS.forEach(h => {
        const d = dateOnly(h.date);
        if (d.getFullYear() === holidayCalYear && d.getMonth() === holidayCalMonth) {
            const key = d.getDate();
            if (!holidayMap[key]) holidayMap[key] = [];
            holidayMap[key].push(h);
        }
    });

    let html = `
        <div class="calendar-nav">
            <button class="nav-btn" onclick="changeHolidayMonth(-1)">‹</button>
            <span class="month-label">${new Date(holidayCalYear, holidayCalMonth).toLocaleDateString("en-US", { month:"long", year:"numeric" })}</span>
            <button class="nav-btn" onclick="changeHolidayMonth(1)">›</button>
        </div>
        <div class="calendar-grid">
    `;

    const weekdays = ["Sun","Mon","Tue","Wed","Thu","Fri","Sat"];
    weekdays.forEach(d => {
        html += `<div class="day-header">${d}</div>`;
    });

    for (let i = 0; i < firstDay; i++) {
        html += `<div class="day-cell"></div>`;
    }

    for (let d = 1; d <= daysInMonth; d++) {
        const isTodayFlag = (holidayCalYear === today.getFullYear() &&
                             holidayCalMonth === today.getMonth() &&
                             d === today.getDate());
        const events = holidayMap[d] || [];

        html += `<div class="day-cell">`;
        html += `<div class="day-number${isTodayFlag ? ' today' : ''}">${d}</div>`;

        if (events.length > 0) {
            const display = events.slice(0, 2);
            display.forEach(h => {
                const codeClass = 'country-' + h.code;
                html += `<div class="event-dot has-event ${codeClass}">● ${h.country} · ${h.name}</div>`;
            });
            if (events.length > 2) {
                html += `<div class="event-dot has-event" style="color:rgba(255,255,255,0.08);font-size:11px;">+${events.length - 2} more</div>`;
            }
        }

        html += `</div>`;
    }

    html += `</div>`;
    holidayCalendar.innerHTML = html;
}

function changeHolidayMonth(delta) {
    holidayCalMonth += delta;
    if (holidayCalMonth < 0) { holidayCalMonth = 11; holidayCalYear--; }
    if (holidayCalMonth > 11) { holidayCalMonth = 0; holidayCalYear++; }
    renderHolidayCalendar();
}

/* ============================================================
   SHIPMENT — 卡片视图
   ============================================================ */

const shipmentTrack = document.getElementById('shipmentTrack');
const shipmentDots = document.getElementById('shipmentDots');
let shipmentIndex = 0;
let isShipmentInteracting = false;

// 状态颜色映射
const statusMap = {
    'on-time': { label: 'ETA', color: '#00ff88', dotClass: 'on-time' },
    'delayed': { label: 'DELAYED', color: '#ffcc00', dotClass: 'delayed' },
    'critical': { label: 'CRITICAL', color: '#ff3355', dotClass: 'critical' },
    'unknown': { label: 'UNKNOWN',  color: '#888888', dotClass: 'unknown'  },
    'arrived': { label: 'ARRIVED',  color: '#00d2d3', dotClass: 'arrived'  }
};


function renderShipments() {
    shipmentTrack.innerHTML = '';
    shipmentDots.innerHTML = '';

    SHIPMENTS.forEach((s, i) => {
        const status = statusMap[s.status] || statusMap['on-time'];
        const card = document.createElement('div');
        card.className = 'shipment-card';
        card.innerHTML = `
            <div class="shipment-eta-label" style="color:${status.color};">${status.label}</div>
            <div class="shipment-company">${s.company}</div>
            <div class="shipment-date">${formatDate(s.eta)}</div>
            <div class="shipment-cargo">${buildCargoLine(s)}</div>
        `;
        shipmentTrack.appendChild(card);

        const dot = document.createElement('span');
        dot.className = 'sdot' + (i === 0 ? ' active' : '');
        dot.dataset.index = i;
        dot.addEventListener('click', () => { goToShipment(i); });
        shipmentDots.appendChild(dot);
    });

    updateShipmentPosition();
}

function updateShipmentPosition() {
    const cards = shipmentTrack.querySelectorAll('.shipment-card');
    const total = cards.length;
    if (total === 0) return;
    if (shipmentIndex < 0) shipmentIndex = 0;
    if (shipmentIndex >= total) shipmentIndex = total - 1;

    const cardWidth = cards[0].offsetWidth + 28;
    const wrapperWidth = document.getElementById('shipmentWrapper').offsetWidth;
    const offset = (wrapperWidth - cardWidth) / 2 - shipmentIndex * cardWidth;
    shipmentTrack.style.transform = `translateX(${offset}px)`;

    document.querySelectorAll('.sdot').forEach((dot, i) => {
        dot.classList.toggle('active', i === shipmentIndex);
    });
}

function goToShipment(index) {
    const total = SHIPMENTS.length;
    shipmentIndex = (index + total) % total;
    updateShipmentPosition();
    resetShipmentAutoTimer();
}

function nextShipment() { goToShipment(shipmentIndex + 1); }
function prevShipment() { goToShipment(shipmentIndex - 1); }

// 触摸/鼠标拖拽支持
let touchStartX = 0, touchEndX = 0;
const shipmentWrapper = document.getElementById('shipmentWrapper');

shipmentWrapper.addEventListener('touchstart', (e) => {
    touchStartX = e.changedTouches[0].screenX;
}, { passive: true });

shipmentWrapper.addEventListener('touchend', (e) => {
    touchEndX = e.changedTouches[0].screenX;
    const diff = touchStartX - touchEndX;
    if (Math.abs(diff) > 30) {
        if (diff > 0) nextShipment();
        else prevShipment();
    }
}, { passive: true });

let mouseDown = false, mouseStartX = 0, isDragging = false;

shipmentWrapper.addEventListener('mousedown', (e) => {
    mouseDown = true;
    mouseStartX = e.screenX;
    isDragging = false;
});

shipmentWrapper.addEventListener('mousemove', () => {
    if (mouseDown) isDragging = true;
});

shipmentWrapper.addEventListener('mouseup', (e) => {
    if (!mouseDown) return;
    mouseDown = false;
    if (isDragging) {
        const diff = mouseStartX - e.screenX;
        if (Math.abs(diff) > 30) {
            if (diff > 0) nextShipment();
            else prevShipment();
        }
    }
});

shipmentWrapper.addEventListener('pointerdown', () => {
    isShipmentInteracting = true;
    clearInterval(shipmentAutoTimer);
});

shipmentWrapper.addEventListener('pointerup', () => {
    isShipmentInteracting = false;
    resetShipmentAutoTimer();
});

window.addEventListener('resize', () => { setTimeout(updateShipmentPosition, 200); });

let shipmentAutoTimer;
function resetShipmentAutoTimer() {
    clearInterval(shipmentAutoTimer);
    shipmentAutoTimer = setInterval(() => {
        if (!isShipmentInteracting) nextShipment();
    }, 5000);
}

renderShipments();
resetShipmentAutoTimer();

/* ============================================================
   SHIPMENT — 月历（带状态闪烁点）
   ============================================================ */

const shipmentCalendarContainer = document.getElementById('shipmentCalendarContainer');
const shipmentTimeline = document.getElementById('shipmentTimeline');
let shipmentCalMonth = new Date().getMonth();
let shipmentCalYear = new Date().getFullYear();

function renderShipmentCalendar() {
    const firstDay = getFirstDayOfMonth(shipmentCalYear, shipmentCalMonth);
    const daysInMonth = getMonthDays(shipmentCalYear, shipmentCalMonth);
    const today = new Date();
    today.setHours(0,0,0,0);

    const shipmentMap = {};
    SHIPMENTS.forEach(s => {
    if (!s.eta) return;   // skip unknown-date shipments in calendar view
    const d = dateOnly(s.eta);
    if (d.getFullYear() === shipmentCalYear && d.getMonth() === shipmentCalMonth) {
            const key = d.getDate();
            if (!shipmentMap[key]) shipmentMap[key] = [];
            shipmentMap[key].push(s);
        }
    });

    let html = `
        <div class="calendar-nav">
            <button class="nav-btn" onclick="changeShipmentMonth(-1)">‹</button>
            <span class="month-label">${new Date(shipmentCalYear, shipmentCalMonth).toLocaleDateString("en-US", { month:"long", year:"numeric" })}</span>
            <button class="nav-btn" onclick="changeShipmentMonth(1)">›</button>
        </div>
        <div class="calendar-grid">
    `;

    const weekdays = ["Sun","Mon","Tue","Wed","Thu","Fri","Sat"];
    weekdays.forEach(d => {
        html += `<div class="day-header">${d}</div>`;
    });

    for (let i = 0; i < firstDay; i++) {
        html += `<div class="day-cell"></div>`;
    }

    for (let d = 1; d <= daysInMonth; d++) {
        const isTodayFlag = (shipmentCalYear === today.getFullYear() &&
                             shipmentCalMonth === today.getMonth() &&
                             d === today.getDate());
        const shipments = shipmentMap[d] || [];

        html += `<div class="day-cell">`;
        html += `<div class="day-number${isTodayFlag ? ' today' : ''}">${d}</div>`;

        if (shipments.length > 0) {
            const display = shipments.slice(0, 2);
            display.forEach(s => {
                const status = statusMap[s.status] || statusMap['on-time'];
                const dotClass = status.dotClass;
                html += `<div class="event-dot has-event" style="font-size:13px;color:rgba(255,255,255,0.4);">
                    <span class="status-dot ${dotClass}"></span> ${s.company}
                </div>`;
            });
            if (shipments.length > 2) {
                html += `<div class="event-dot" style="color:rgba(255,255,255,0.08);font-size:11px;">+${shipments.length - 2} more</div>`;
            }
        }

        html += `</div>`;
    }

    html += `</div>`;
    shipmentCalendarContainer.innerHTML = html;
}

function changeShipmentMonth(delta) {
    shipmentCalMonth += delta;
    if (shipmentCalMonth < 0) { shipmentCalMonth = 11; shipmentCalYear--; }
    if (shipmentCalMonth > 11) { shipmentCalMonth = 0; shipmentCalYear++; }
    renderShipmentCalendar();
    renderShipmentTimeline();
}

/* ============================================================
   SHIPMENT — 时间轴（只显示货运）
   ============================================================ */

function renderShipmentTimeline() {
    const now = new Date();
    now.setHours(0,0,0,0);

    // 不做 filter，全部显示，没有 eta 的（如 Unknown Date）会排到最后
    const sortedShipments = SHIPMENTS
        .sort((a, b) => dateOnly(a.eta) - dateOnly(b.eta));

    if (sortedShipments.length === 0) {
        shipmentTimeline.innerHTML = `<div style="text-align:center;color:rgba(255,255,255,0.05);padding:40px 0;">No upcoming shipments</div>`;
        return;
    }

    let html = '';
    sortedShipments.forEach(s => {
        const status = statusMap[s.status] || statusMap['on-time'];
        const dotClass = status.dotClass;
        html += `
            <div class="timeline-item">
                <span class="tl-status"><span class="status-dot ${dotClass}"></span></span>
                <span class="tl-date">${formatDate(s.eta)}</span>
                <span class="tl-company">${s.company}</span>
                <span class="tl-cargo">${buildCargoLine(s)}</span>
                <span class="tl-eta-label" style="color:${status.color};">${status.label}</span>
            </div>
        `;
    });

    shipmentTimeline.innerHTML = html;
}

/* ============================================================
   视图切换逻辑
   ============================================================ */

// ---- Holiday 切换 ----
document.querySelectorAll('#holidayToggle button').forEach(btn => {
    btn.addEventListener('click', function() {
        document.querySelectorAll('#holidayToggle button').forEach(b => b.classList.remove('active'));
        this.classList.add('active');
        const view = this.dataset.view;

        if (view === 'list') {
            document.getElementById('holidayGrid').classList.remove('hidden');
            document.getElementById('holidayGrid').style.display = 'grid';
            document.getElementById('holidayCalendar').classList.remove('active');
            document.getElementById('holidayCalendar').style.display = 'none';
        } else {
            document.getElementById('holidayGrid').classList.add('hidden');
            document.getElementById('holidayGrid').style.display = 'none';
            document.getElementById('holidayCalendar').classList.add('active');
            document.getElementById('holidayCalendar').style.display = 'flex';
            renderHolidayCalendar();
        }
    });
});

// ---- Shipment 切换 ----
document.querySelectorAll('#shipmentToggle button').forEach(btn => {
    btn.addEventListener('click', function() {
        document.querySelectorAll('#shipmentToggle button').forEach(b => b.classList.remove('active'));
        this.classList.add('active');
        const view = this.dataset.view;

        const wrapper = document.getElementById('shipmentWrapper');
        const calendarView = document.getElementById('shipmentCalendarView');

        if (view === 'cards') {
            wrapper.classList.remove('hidden');
            wrapper.style.display = 'flex';
            calendarView.classList.remove('active');
            calendarView.style.display = 'none';
            setTimeout(updateShipmentPosition, 300);
        } else if (view === 'calendar') {
            wrapper.classList.add('hidden');
            wrapper.style.display = 'none';
            calendarView.classList.add('active');
            calendarView.style.display = 'flex';
            document.getElementById('shipmentTimeline').style.display = 'none';
            document.getElementById('shipmentCalendarContainer').style.display = 'flex';
            renderShipmentCalendar();
        } else if (view === 'timeline') {
            wrapper.classList.add('hidden');
            wrapper.style.display = 'none';
            calendarView.classList.add('active');
            calendarView.style.display = 'flex';
            document.getElementById('shipmentCalendarContainer').style.display = 'none';
            document.getElementById('shipmentTimeline').style.display = 'flex';
            renderShipmentTimeline();
        }
    });
});

// 初始化
renderHolidayCalendar();
renderShipmentCalendar();
renderShipmentTimeline();

document.addEventListener('DOMContentLoaded', () => {
    document.querySelector('#holidayToggle button[data-view="calendar"]').click();
    document.querySelector('#shipmentToggle button[data-view="timeline"]').click();
    setTimeout(updateShipmentPosition, 500);
});

/* ============================================================
   SCOUT MODE
   ============================================================ */

let scoutMode = false;

function toggleScoutMode() {
    // 直接检查哪个页面正在显示
    const shipmentPageVisible = document.getElementById('shipmentPage').classList.contains('active');

    scoutMode = !scoutMode;
    const btn = document.getElementById('scoutBtn');
    const toast = document.getElementById('scoutToast');
    const toastIcon = document.getElementById('toastIcon');
    const toastTitle = document.getElementById('toastTitle');
    const toastSub = document.getElementById('toastSub');

    if (scoutMode) {
        btn.classList.add('active');
        btn.textContent = '👁️ Scout Mode: ON';
        toast.classList.remove('inactive-mode');
        toast.classList.add('active-mode');
        toastIcon.textContent = '👁️';
        toastTitle.textContent = 'Scout Mode Activated';
        toastSub.textContent = 'Shipment page & News pages will be skipped';
    } else {
        btn.classList.remove('active');
        btn.textContent = '👁️ Scout Mode: OFF';
        toast.classList.remove('active-mode');
        toast.classList.add('inactive-mode');
        toastIcon.textContent = '👁️';
        toastTitle.textContent = 'Scout Mode Deactivated';
        toastSub.textContent = 'All pages will be shown';
    }

    // 如果当前显示的是第三页，立即跳回第一页
    if (shipmentPageVisible) {
        showPage(0);
    }

    resetAutoSwitch();

    // 显示弹窗
    toast.classList.add('show');
    clearTimeout(window.scoutToastTimer);
    window.scoutToastTimer = setTimeout(() => {
        toast.classList.remove('show');
    }, 1800);
}

/* ============================================================
   NEWS PAGE — 图片轮换
   ============================================================ */

const NEWS_IMAGES = [
    "data:image/jpeg;base64,__NEWS1__",
    "data:image/jpeg;base64,__NEWS2__",
    "data:image/jpeg;base64,__NEWS3__",
    "data:image/jpeg;base64,__NEWS4__",
    "data:image/jpeg;base64,__NEWS5__",
];

let newsIndex = 0;

// 注入图片数据
NEWS_IMAGES.forEach((src, i) => {
    const img = document.getElementById('newsImg' + i);
    if (img && src && src.length > 100) {
        img.src = src;
    }
});

function showNewsImage(index) {
    const total = 5; 
    newsIndex = ((index % total) + total) % total;

    // 切换图片
    for (let i = 0; i < total; i++) {
        const img = document.getElementById('newsImg' + i);
        if (img) img.classList.toggle('active', i === newsIndex);
    }

    // 切换圆点
    const dots = document.querySelectorAll('#newsDots .ndot');
    dots.forEach((dot, i) => {
        dot.classList.toggle('active', i === newsIndex);
    });
}

function nextNewsImage() {
    showNewsImage(newsIndex + 1);
}

// 👈 6 张图 × 8 秒 = 48 秒
setInterval(nextNewsImage, 8000);

/* ============================================================
   PAGE NAVIGATION（4页，Scout Mode 跳过第3页）
   ============================================================ */

let currentPage = 0;

const allPages = [
    document.getElementById("clockPage"),
    document.getElementById("holidayPage"),
    document.getElementById("shipmentPage"),
    document.getElementById("newsPage"),
    document.getElementById("wheelPage")    // ← 新增
];

function getActivePages() {
    if (scoutMode) {
        return [
            document.getElementById("clockPage"),
            document.getElementById("holidayPage")
        ];
    }
    return allPages;
}

function showPage(index) {
    const activePages = getActivePages();
    const total = activePages.length;
    let safeIndex = ((index % total) + total) % total;

    allPages.forEach(page => page.classList.remove('active'));
    activePages[safeIndex].classList.add('active');

    const labels = scoutMode
        ? ["World Clock", "Upcoming Holidays"]
        : ["World Clock", "Upcoming Holidays", "Shipment Tracker", "Gallery", "Mysterious Wheel"];

    document.getElementById('pageLabel').textContent = labels[safeIndex];

    // Update dots — hide extras in Scout Mode
    const dots = document.querySelectorAll('.page-indicator .dot');
    dots.forEach((dot, i) => {
        if (i < total) {
            dot.style.display = 'inline-block';
            dot.classList.toggle('active', i === safeIndex);
        } else {
            dot.style.display = 'none';
        }
    });

        // 切到 News 页时，重置为第 1 张
    if (activePages[safeIndex] === document.getElementById('newsPage')) {
        showNewsImage(0);   // ← 重置到第一张
    }

    // 切到 Shipment 页时重新定位卡片
    if (activePages[safeIndex] === document.getElementById('shipmentPage')) {
        setTimeout(updateShipmentPosition, 300);
    }
}

function changePage(direction) {
    const activePages = getActivePages();
    const total = activePages.length;
    let currentActiveIndex = 0;
    for (let i = 0; i < total; i++) {
        if (activePages[i].classList.contains('active')) {
            currentActiveIndex = i;
            break;
        }
    }
    const newIndex = ((currentActiveIndex + direction) % total + total) % total;
    showPage(newIndex);
    resetAutoSwitch();
}

let autoTimer = null;

function resetAutoSwitch() {
    // 清理旧的计时器
    if (autoTimer !== null) {
        clearTimeout(autoTimer);
        autoTimer = null;
    }

    // 获取当前激活的页面
    const activePages = getActivePages();
    let currentActiveIndex = 0;
    for (let i = 0; i < activePages.length; i++) {
        if (activePages[i].classList.contains('active')) {
            currentActiveIndex = i;
            break;
        }
    }

    // 基础时间：30 秒
    let duration = 30000;
    const currentPageElement = activePages[currentActiveIndex];

    // 针对特定页面延长停留时间（News 和 Wheel 停留 60 秒）
    if (currentPageElement === document.getElementById('newsPage') || 
        currentPageElement === document.getElementById('wheelPage')) {
        duration = 60000; 
    }

    // 使用 setTimeout 确保每次切页都会重新计算准确的时间
    autoTimer = setTimeout(() => {
        const nextIndex = (currentActiveIndex + 1) % activePages.length;
        showPage(nextIndex);
        resetAutoSwitch(); // 切页后，重新评估下一页的时间
    }, duration);
}

showPage(0);
resetAutoSwitch();

document.addEventListener("keydown", (e) => {
    if (e.key === "ArrowLeft") changePage(-1);
    if (e.key === "ArrowRight") changePage(1);
});

setInterval(renderHolidays, 60000);

/* ============================================================
   MYSTERIOUS WHEEL LOGIC (PAGE 5) - 手动点击版
   ============================================================ */

// 1. 更新你的名单 (25人)
const COLLEAGUES = [
    "Andrew", "Joe", "Elcon", "Kang Qian", "Jane", 
    "Lydia", "Agapus", "Alvin", "Jia Qian", "Shu Wei", 
    "Benjamin", "Lewis", "Kam Lin", "Jess", "William", 
    "Alan Lew", "Choo", "Hong", "Irwin", "Chia Ee", 
    "Jiang", "Kelvin", "Zhe", "Javier", "Roy"
];

const AVATARS = __AVATARS_JSON__;

let scores = {};
COLLEAGUES.forEach(name => scores[name] = 0);

const canvas = document.getElementById('wheelCanvas');
const ctx = canvas.getContext('2d');
const numSlices = COLLEAGUES.length;
const sliceAngle = (Math.PI * 2) / numSlices;
const radius = canvas.width / 2;
const center = { x: radius, y: radius };

const colors = [
    '#e53935', '#1e88e5', '#fdd835', '#43a047', '#d81b60', 
    '#00acc1', '#ffb300', '#8e24aa', '#ff5252', '#448aff'
];

let currentRotation = 0;
let isSpinning = false;

function drawWheel() {
    if (!canvas) return;
    ctx.clearRect(0, 0, canvas.width, canvas.height);
    
    for (let i = 0; i < numSlices; i++) {
        // 画扇形背景
        ctx.beginPath();
        ctx.moveTo(center.x, center.y);
        ctx.arc(center.x, center.y, radius, i * sliceAngle, (i + 1) * sliceAngle);
        ctx.fillStyle = colors[i % colors.length];
        ctx.fill();
        ctx.lineWidth = 2;
        ctx.strokeStyle = 'rgba(0,0,0,0.2)'; // 深色分割线
        ctx.stroke();

        // ==========================================
        // 画水平文字 (不旋转)
        // ==========================================
        // 计算文字的中心点坐标
        const angle = i * sliceAngle + sliceAngle / 2;
        // 把文字放在半径的 75% 处
        const textRadius = radius * 0.75; 
        const x = center.x + Math.cos(angle) * textRadius;
        const y = center.y + Math.sin(angle) * textRadius;

        ctx.save();
        ctx.translate(x, y);
        // ⚠️ 这里去掉了 ctx.rotate，让文字永远水平
        
        ctx.textAlign = "center";
        ctx.textBaseline = "middle";
        ctx.fillStyle = "#ffffff"; 
        // 人数多，字号必须小，否则会重叠
        ctx.font = "bold 22px Inter, sans-serif"; 

        // 加阴影防止字看不清
        ctx.shadowColor = "rgba(0,0,0,0.8)";
        ctx.shadowBlur = 4;
        ctx.shadowOffsetX = 1;
        ctx.shadowOffsetY = 1;

        ctx.fillText(COLLEAGUES[i], 0, 0);
        ctx.restore();
    }
    
    // 画中间的白圈底（调整半径以配合按钮）
    ctx.beginPath();
    ctx.arc(center.x, center.y, 100, 0, Math.PI * 2);
    ctx.fillStyle = '#ffffff';
    ctx.fill();
}

drawWheel();

function spinWheel() {
    if (isSpinning) return;
    isSpinning = true;
    
    const btn = document.getElementById('spinBtn');
    btn.disabled = true;

    // 隐藏之前的弹窗（如果有的话）
    const modal = document.getElementById('winnerModal');
    modal.classList.remove('show');

    const randomIndex = Math.floor(Math.random() * numSlices);
    const spins = 6;
    
    // 1. 瞬间归零
    canvas.style.transition = 'none'; 
    currentRotation = 0;
    canvas.style.transform = `rotate(0rad)`;
    void canvas.offsetWidth; 
    
    // 恢复 CSS 动画（注意这里是 4.5s，对应 CSS）
    canvas.style.transition = 'transform 4.5s cubic-bezier(0.1, 0.9, 0.2, 1)';

    // 2. 计算角度
    let targetAngle = (Math.PI * 1.5) - (randomIndex * sliceAngle) - (sliceAngle / 2);
    if (targetAngle < 0) targetAngle += Math.PI * 2;
    const finalRotation = (spins * Math.PI * 2) + targetAngle;

    // 3. 执行旋转
    setTimeout(() => {
        currentRotation = finalRotation;
        canvas.style.transform = `rotate(${currentRotation}rad)`;
    }, 10);

    // ==========================================
    // 4. 时间线控制：让悬念拉满
    // ==========================================
    
    // ⏳ 4.5秒后：转盘其实已经停了，但先不给结果，干瞪眼等 2 秒
    setTimeout(() => {
        // 这 2 秒内，画面是静止的，观众会盯着指针看
    }, 4500);

    // ⏳ 转盘转 4.5 秒。我们在 5.0 秒时弹出窗口（即停下后只等 0.5 秒）
    setTimeout(() => {
        // 加分
        const selectedName = COLLEAGUES[randomIndex];
        scores[selectedName] += 1;
        updateLeaderboard();

        // 判断：如果用户已经切到别的页面了，就不弹窗
        const isStillOnWheelPage = document.getElementById('wheelPage').classList.contains('active');
        
        if (isStillOnWheelPage) {
            // 显示中奖弹窗
            document.getElementById('winnerName').textContent = selectedName;
            
            const avatarImg = document.getElementById('winnerAvatar');
            const personPics = AVATARS[selectedName]; 
            
            if (personPics && personPics.length > 0) {
                const randomPicIndex = Math.floor(Math.random() * personPics.length);
                avatarImg.src = personPics[randomPicIndex];
                avatarImg.style.display = 'block';
            } else {
                avatarImg.src = '';
                avatarImg.style.display = 'none';
            }

            modal.classList.add('show');
        }

        // 弹窗停留 4 秒后关闭
        setTimeout(() => {
            // 关闭弹窗
            modal.classList.remove('show');
            
            // 闪回 0 度，准备下一次（瞬间归零，不要动画）
            canvas.style.transition = 'none';
            currentRotation = 0;
            canvas.style.transform = `rotate(0rad)`;
            
            // 50ms 后恢复动画
            setTimeout(() => {
                canvas.style.transition = 'transform 4.5s cubic-bezier(0.1, 0.9, 0.2, 1)';
                isSpinning = false;
                btn.disabled = false;
            }, 50);

        }, 4000); 

    }, 5000); // 👈 关键修改：从 8500 改成了 5000（转盘 4.5s 结束，0.5s 后弹窗）
}

// 更新排行榜
function updateLeaderboard() {
    const rankList = document.getElementById('rankList');
    if (!rankList) return;
    rankList.innerHTML = '';

    // 排序：分数高的在前；同分按名字字母顺序
    const sortedNames = Object.keys(scores).sort((a, b) => {
        if (scores[b] !== scores[a]) return scores[b] - scores[a];
        return a.localeCompare(b); 
    });

    const maxScore = Math.max(...Object.values(scores));
    const minScore = Math.min(...Object.values(scores));

    sortedNames.forEach((name, index) => {
        const score = scores[name];
        
        // 计算透明度：分越高越清晰，分越低越暗
        let opacity = 1;
        if (maxScore !== minScore) {
            opacity = 0.15 + ((score - minScore) / (maxScore - minScore)) * 0.85;
        } else if (maxScore === 0) {
            opacity = 0.6; // 刚开始大家全 0 分时，保持中等亮度
        }

        const item = document.createElement('div');
        // 前三名加特殊类名
        let rankClass = '';
        if (index === 0 && score > 0) rankClass = 'top-1';
        else if (index === 1 && score > 0) rankClass = 'top-2';
        else if (index === 2 && score > 0) rankClass = 'top-3';

        item.className = `rank-item ${rankClass}`;
        item.innerHTML = `
            <div class="rank-num">${index + 1}</div>
            <div class="rank-name" style="opacity: ${opacity};">${name}</div>
            <div class="rank-score">${score}</div>
        `;
        rankList.appendChild(item);
    });
}

// 初始化排行榜
updateLeaderboard();


/* ============================================================
   单击两次检测（替代 dblclick，兼容性更好）
   ============================================================ */

let clickCount = 0;
let clickTimer = null;

document.addEventListener('click', function(e) {
    // 忽略按钮、链接、输入框等交互元素
    if (e.target.closest('button') ||
        e.target.closest('a') ||
        e.target.closest('input') ||
        e.target.closest('select') ||
        e.target.closest('.view-toggle') ||
        e.target.closest('.nav-arrow') ||
        e.target.closest('.scout-btn')) {
        return;
    }

    clickCount++;

    if (clickCount === 1) {
        clickTimer = setTimeout(() => {
            clickCount = 0;
        }, 400);
    } else if (clickCount === 2) {
        clearTimeout(clickTimer);
        clickCount = 0;
        toggleScoutMode();
    }
});


/* ============================================================
   Auto-hide Cursor (5 seconds of inactivity)
   ============================================================ */

let cursorTimer = null;

function hideCursor() {
    document.body.classList.add('hide-cursor');
}

function showCursor() {
    document.body.classList.remove('hide-cursor');
    clearTimeout(cursorTimer);
    cursorTimer = setTimeout(hideCursor, 5000);   // 5 秒后隐藏
}

// 监听鼠标移动
document.addEventListener('mousemove', showCursor);

// 监听触摸（触屏设备）
document.addEventListener('touchstart', showCursor);
document.addEventListener('touchmove', showCursor);

// 页面加载后立即开始计时
showCursor();

/* ============================================================
   Ctrl+Enter Shortcut for Wheel
   ============================================================ */
document.addEventListener('keydown', function(e) {
    if (e.ctrlKey && e.key === 'Enter') {
        // 确保在第五页并且没在旋转
        if (document.getElementById('wheelPage').classList.contains('active') && !isSpinning) {
            e.preventDefault();
            spinWheel();
        }
    }
});

/* ============================================================
   SNOW EFFECT (Everyday snows get thicker until Christmas)
   ============================================================ */

const snowCanvas = document.getElementById('snowCanvas');
const snowCtx = snowCanvas.getContext('2d');
let snowWidth = window.innerWidth;
let snowHeight = window.innerHeight;
snowCanvas.width = snowWidth;
snowCanvas.height = snowHeight;

// 监听窗口大小变化
window.addEventListener('resize', () => {
    snowWidth = window.innerWidth;
    snowHeight = window.innerHeight;
    snowCanvas.width = snowWidth;
    snowCanvas.height = snowHeight;
});

// 1. 计算积雪厚度（日期逻辑）
// 假设 12 月 1 日开始有积雪，到 12 月 25 日积雪最深
function calculateSnowAccumulation() {
    const now = new Date();
    const year = now.getFullYear();
    const christmas = new Date(year, 11, 25); // 12月25日 (月份从0开始，所以11是12月)
    const startDate = new Date(year, 11, 1);  // 12月1日
    
    // 如果还没到12月，厚度为0
    if (now < startDate) return 0;
    // 如果已经过了圣诞节，保持最厚的状态
    if (now > christmas) return 60; // 最大厚度 60px
    
    // 计算从12月1日到25日的时间进度 (0.0 到 1.0)
    const totalTime = christmas - startDate;
    const currentTime = now - startDate;
    const progress = currentTime / totalTime;
    
    // 最大厚度 60 像素，按比例逐渐变厚
    return progress * 60; 
}

let currentSnowHeight = calculateSnowAccumulation(); 
let currentDrawSnowHeight = currentSnowHeight; // 用于平滑动画过渡

// 2. 雪花粒子系统
const maxSnowflakes = 150; // 雪花数量
const snowflakes = [];

class Snowflake {
    constructor() {
        this.x = Math.random() * snowWidth;
        this.y = Math.random() * snowHeight;
        this.size = Math.random() * 3 + 1; // 雪花大小 1-4px
        this.speedY = Math.random() * 1 + 0.5; // 下落速度
        this.speedX = Math.random() * 1 - 0.5; // 左右飘动
        this.opacity = Math.random() * 0.5 + 0.3;
    }
    
    update() {
        this.y += this.speedY;
        this.x += this.speedX;
        
        // 落地检测：如果雪花碰到了积雪，就重置到顶部
        if (this.y > snowHeight - currentDrawSnowHeight) {
            this.y = -10;
            this.x = Math.random() * snowWidth;
        }
        // 超出左右边界重置
        if (this.x > snowWidth) this.x = 0;
        if (this.x < 0) this.x = snowWidth;
    }
    
    draw() {
        snowCtx.beginPath();
        snowCtx.arc(this.x, this.y, this.size, 0, Math.PI * 2);
        snowCtx.fillStyle = `rgba(255, 255, 255, ${this.opacity})`;
        snowCtx.fill();
    }
}

// 初始化雪花
for (let i = 0; i < maxSnowflakes; i++) {
    snowflakes.push(new Snowflake());
}

// 3. 动画主循环
function animateSnow() {
    // 清除上一帧
    snowCtx.clearRect(0, 0, snowWidth, snowHeight);
    
    // 平滑过渡积雪高度（防止刷新时突然跳变）
    currentDrawSnowHeight += (currentSnowHeight - currentDrawSnowHeight) * 0.05;
    
    // 画底部的积雪层
    if (currentDrawSnowHeight > 0) {
        snowCtx.fillStyle = '#ffffff';
        snowCtx.beginPath();
        snowCtx.moveTo(0, snowHeight);
        
        // 画一点起伏感（三个波峰）
        const waveOffset = Date.now() / 2000; // 随时间微微晃动
        for (let x = 0; x <= snowWidth; x += 10) {
            let y = snowHeight - currentDrawSnowHeight + Math.sin(x / 100 + waveOffset) * 10 + Math.cos(x / 50 + waveOffset) * 5;
            snowCtx.lineTo(x, y);
        }
        snowCtx.lineTo(snowWidth, snowHeight);
        snowCtx.closePath();
        
        // 加一点微弱的光晕让积雪更真实
        snowCtx.shadowColor = '#ffffff';
        snowCtx.shadowBlur = 10;
        snowCtx.fill();
        snowCtx.shadowBlur = 0; // 重置阴影
    }
    
    // 更新并绘制所有雪花
    snowflakes.forEach(flake => {
        flake.update();
        flake.draw();
    });
    
    requestAnimationFrame(animateSnow);
}

// 启动雪花动画
animateSnow();

/* ============================================================
   LUNCH TIME MUSIC (12:30 PM - 1:00 PM) — local MP3
   ============================================================ */
(function () {
    const SONGS = [
        "data:audio/mpeg;base64,__SONG1__",
        "data:audio/mpeg;base64,__SONG2__",
        "data:audio/mpeg;base64,__SONG3__",
        "data:audio/mpeg;base64,__SONG4__",
        "data:audio/mpeg;base64,__SONG5__"
    ];

    const audio = document.getElementById('lunchMusic');
    let isPlaying = false;
    let songIndex = 0;

    audio.src = SONGS[0];

    audio.addEventListener('ended', () => {
        songIndex = (songIndex + 1) % SONGS.length;
        audio.src = SONGS[songIndex];
        if (isPlaying) audio.play();
    });

    function checkLunchTime() {
        const now = new Date();
        const hours = now.getHours();
        const minutes = now.getMinutes();

        // 12:30 PM (12:30) to 1:00 PM (13:00)
        //const isLunchTime = (hours === 12 && minutes >= 30) || (hours === 13 && minutes < 0);
        const isLunchTime = true; // TEMP: force play for testing

        if (isLunchTime && !isPlaying) {
            audio.volume = 0.6;
            audio.play().then(() => {
                isPlaying = true;
                console.log('Lunch music started 🎵');
            }).catch(err => {
                console.warn('Autoplay blocked:', err);
            });
        } else if (!isLunchTime && isPlaying) {
            audio.pause();
            audio.currentTime = 0;
            isPlaying = false;
            console.log('Lunch music stopped 🔇');
        }
    }

    setInterval(checkLunchTime, 30000);
    checkLunchTime();

    // Fallback: play on first click if TV browser blocked autoplay
    document.body.addEventListener('click', () => {
        if (!isPlaying) checkLunchTime();
    }, { once: true });
})();

    /* ============================================================
       AUTO-REFRESH — picks up new GitHub deploys without interrupting music
       ============================================================ */
    setInterval(() => {
        const now = new Date();
        const h = now.getHours(), m = now.getMinutes();
        const inMusicWindow = (h === 12 && m >= 30) || (h === 13 && m < 0);
        if (!inMusicWindow) location.reload();
    }, 30 * 60 * 1000)

</script>
</body>
</html>
"""

# ============================================================
# 替换占位符 ← 放这里
# ============================================================
dashboard_html = dashboard_html.replace("__NEWS1__", images["news1"])
dashboard_html = dashboard_html.replace("__NEWS2__", images["news2"])
dashboard_html = dashboard_html.replace("__NEWS3__", images["news3"])
dashboard_html = dashboard_html.replace("__NEWS4__", images["news4"])
dashboard_html = dashboard_html.replace("__NEWS5__", images["news5"])
# AVATARS
dashboard_html = dashboard_html.replace("__AVATARS_JSON__", avatars_json)


# Hide Streamlit's normal page chrome so the TV looks like a dedicated dashboard.
st.markdown("""
<style>
    [data-testid="stAppViewContainer"] {
        background: #0b0d11;
    }
    [data-testid="stHeader"] {
        background: transparent;
    }
    [data-testid="stToolbar"] {
        display: none;
    }
    [data-testid="stDecoration"] {
        display: none;
    }
    .block-container {
        padding: 0 !important;
        max-width: none !important;
    }
    iframe {
        border: none !important;
        display: block;
    }
</style>
""", unsafe_allow_html=True)

# 注入图片 Base64 数据
for key, val in images.items():
    placeholder = "__" + key.upper() + "__"
    dashboard_html = dashboard_html.replace(placeholder, val)

# Inject base64 songs into the HTML
for i in range(1, 6):
    dashboard_html = dashboard_html.replace(f"__SONG{i}__", music[f"song{i}"])

# Also inject news images if you haven't already:
for i in range(1, 6):
    dashboard_html = dashboard_html.replace(f"__NEWS{i}__", images[f"news{i}"])

components.html(dashboard_html, height=1030, scrolling=False)
