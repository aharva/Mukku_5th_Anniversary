"""
Five Years of Us — A Cinematic 5th Anniversary Surprise for Mukku ❤️
"""

import base64
import html
import json
from pathlib import Path
import streamlit as st
import streamlit.components.v1 as components

# ==============================================================================
# EASY CONFIGURATION SECTION (Edit captions, letters, and messages here!)
# ==============================================================================

APP_TITLE = "Five Years of Us — For Mukku ❤️"

# Scene 4: Captions for the 10 memory photographs (assets/first_page.jpg .. tenth_page.jpg)
TEN_MEMORY_FILENAMES = [
    "first_page.jpg",
    "second_page.jpg",
    "third_page.jpg",
    "fourth_page.jpg",
    "fifth_page.jpg",
    "sixth_page.jpg",
    "seventh_page.jpg",
    "eighth_page.jpg",
    "ninth_page.jpg",
    "tenth_page.jpg",
]

TEN_MEMORIES_CAPTIONS = {
    1: "Our first little adventure.",
    2: "Another beautiful memory.",
    3: "Smiles that I never want to forget.",
    4: "My favourite company.",
    5: "Just another perfect day.",
    6: "The little moments.",
    7: "More memories with my favourite person.",
    8: "Our silly moments.",
    9: "Another page of happiness.",
    10: "And the story keeps going.",
}

# Scene 5: 10 Little Things I Love About You
TEN_THINGS_I_LOVE = [
    "Your smile makes my day better.",
    "I love our endless gossip sessions.",
    "I love spending time with you.",
    "You make ordinary days extraordinary.",
    "I love how comfortable I feel around you.",
    "Your little expressions.",
    "Our silly conversations.",
    "The way we understand each other.",
    "Every little memory we create.",
    "Simply because you are my Mukku.",
]

# Scene 6: Secret Love Letters (Add as many dictionaries as you want!)
LOVE_LETTERS = [
    {
        "label": "Letter I",
        "subtitle": "Five Years Ago",
        "message": "If I could go back five years, I would still choose you.",
    },
    {
        "label": "Letter II",
        "subtitle": "My Favourite Place",
        "message": "My favourite place is not a location. It is anywhere I get to spend time with you.",
    },
    {
        "label": "Letter III",
        "subtitle": "Always Grateful",
        "message": "Thank you for being my happiness, my gossip partner and my favourite person.",
    },
]

# Scene 2: Gossip Game Questions
QUIZ_QUESTIONS = [
    {
        "question": "Q1. What is our favourite activity together?",
        "options": ["Sleeping", "Gossiping", "Studying"],
        "correct": "Gossiping",
        "correct_response": "HAHA! Obviously gossiping. Nobody can compete with our gossip sessions! 😂❤️",
        "wrong_responses": {
            "Sleeping": "Sleeping?! Mukku, we barely sleep when we start talking! Try again 😂",
            "Studying": "Studying?! Nice try, Miss Innocent! Think about what we ACTUALLY do best 😜",
        },
    },
    {
        "question": "Q2. What is my favourite way to spend time?",
        "options": ["Going out alone", "Spending time with you", "Watching random videos"],
        "correct": "Spending time with you",
        "correct_response": "Correct! Honestly, even doing absolutely nothing feels special when I'm with you.",
        "wrong_responses": {
            "Going out alone": "Alone?! Who would I annoy and gossip with then? Try again! 🥺",
            "Watching random videos": "Only if you're sitting right next to me! Pick the real answer ❤️",
        },
    },
    {
        "question": "Q3. What is our most important ingredient?",
        "options": ["Food", "Gossip", "Us being together"],
        "correct": "Us being together",
        "correct_response": "Exactly! Because every ordinary moment becomes special with you.",
        "wrong_responses": {
            "Food": "Okay, food is a close second... but there's something even better! 🍕❤️",
            "Gossip": "Gossip is our superpower, yes, but what makes it magic? Try again! ✨",
        },
    },
]

# Asset paths (resolved relative to app.py for local & Streamlit Community Cloud)
ASSETS_DIR = Path(__file__).resolve().parent / "assets"
FIRST_PHOTO_PATH = ASSETS_DIR / "first_photo.jpg"
FINAL_KISS_PATH = ASSETS_DIR / "final_kiss.jpg"
MUSIC_PATH = ASSETS_DIR / "romantic_music.mp3"

# ==============================================================================
# ASSET HELPERS
# ==============================================================================


@st.cache_data(show_spinner=False)
def load_file_base64(file_path_str: str) -> str | None:
    """Read a binary file and return its base64 string, or None if missing."""
    path = Path(file_path_str)
    if not path.is_file():
        return None
    data = path.read_bytes()
    if not data:
        return None
    return base64.b64encode(data).decode("utf-8")


def _detect_image_mime(path: Path) -> str | None:
    """Verify image file header and return its MIME type, or None if invalid."""
    try:
        header = path.read_bytes()[:16]
    except OSError:
        return None
    if header.startswith(b"\xff\xd8\xff"):
        return "image/jpeg"
    if header.startswith(b"\x89PNG\r\n\x1a\n"):
        return "image/png"
    if header[:4] == b"RIFF" and header[8:12] == b"WEBP":
        return "image/webp"
    if header.startswith((b"GIF87a", b"GIF89a")):
        return "image/gif"
    ext = path.suffix.lower().lstrip(".")
    if ext in ("jpg", "jpeg"):
        return "image/jpeg"
    if ext in ("png", "webp", "gif"):
        return f"image/{ext}"
    return None


def get_image_data_uri(path: Path) -> str | None:
    """Verify image exists and format is valid, then return a base64 data URI."""
    if not path.is_file():
        return None
    mime = _detect_image_mime(path)
    if not mime:
        return None
    b64 = load_file_base64(str(path))
    if not b64:
        return None
    return f"data:{mime};base64,{b64}"


def get_audio_data_uri(path: Path) -> str | None:
    """Return a data URI for an MP3 audio file if it exists."""
    b64 = load_file_base64(str(path))
    if not b64:
        return None
    return f"data:audio/mpeg;base64,{b64}"


# ==============================================================================
# PAGE CONFIG & SESSION STATE
# ==============================================================================

st.set_page_config(
    page_title=APP_TITLE,
    page_icon="💖",
    layout="wide",
    initial_sidebar_state="collapsed",
)


def init_state() -> None:
    """Initialize Streamlit session state without resetting on reruns."""
    defaults = {
        "scene": 1,
        "max_scene_reached": 1,
        "quiz_index": 0,
        "quiz_answered_correctly": False,
        "quiz_feedback": "",
        "quiz_feedback_is_correct": False,
        "quiz_completed": False,
        "music_playing": False,
    }
    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value


init_state()


def go_to_scene(scene_num: int) -> None:
    """Navigate to a scene and update max unlocked scene."""
    st.session_state.scene = scene_num
    if scene_num > st.session_state.max_scene_reached:
        st.session_state.max_scene_reached = scene_num


# ==============================================================================
# GLOBAL ROMANTIC SCRAPBOOK THEME & STREAMLIT OVERRIDES
# ==============================================================================

GLOBAL_CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,500;0,600;0,700;1,500&family=Dancing+Script:wght@600;700&family=Quicksand:wght@400;500;600;700&display=swap');

:root {
    --pink-soft: #ffe6ee;
    --pink-blush: #ffc2d4;
    --pink-rose: #ff7597;
    --pink-deep: #d6336c;
    --lavender: #f3e8ff;
    --cream: #fff9f5;
    --paper: #fffdf9;
    --text-main: #4a2535;
    --text-muted: #7a4c5e;
}

/* Hide Streamlit default chrome */
#MainMenu, header[data-testid="stHeader"], footer,
[data-testid="stToolbar"], [data-testid="stDecoration"],
[data-testid="stStatusWidget"], .stDeployButton {
    display: none !important;
    visibility: hidden !important;
}

/* Full-screen dreamy pastel canvas */
html, body, .stApp, [data-testid="stAppViewContainer"] {
    background: linear-gradient(135deg, #fff5f8 0%, #ffe6ef 38%, #f8edff 75%, #fff9f5 100%) !important;
    background-attachment: fixed !important;
    color: var(--text-main) !important;
    font-family: 'Quicksand', sans-serif !important;
    overflow-x: hidden !important;
}

.block-container {
    padding-top: 1.2rem !important;
    padding-bottom: 4.5rem !important;
    padding-left: clamp(0.75rem, 3vw, 2.5rem) !important;
    padding-right: clamp(0.75rem, 3vw, 2.5rem) !important;
    max-width: 980px !important;
    margin: 0 auto !important;
}

/* Handwritten & Romantic Headings */
.font-script {
    font-family: 'Dancing Script', cursive !important;
}
.font-serif {
    font-family: 'Cormorant Garamond', serif !important;
}

/* Scene Progress Pill Bar */
.scene-nav-bar {
    display: flex;
    justify-content: center;
    align-items: center;
    gap: 8px;
    flex-wrap: wrap;
    margin: 0 auto 1rem auto;
    padding: 8px 16px;
    background: rgba(255, 255, 255, 0.72);
    backdrop-filter: blur(12px);
    -webkit-backdrop-filter: blur(12px);
    border-radius: 999px;
    border: 1px solid rgba(255, 117, 151, 0.25);
    box-shadow: 0 6px 20px rgba(214, 51, 108, 0.08);
    width: fit-content;
}
.scene-dot {
    width: 11px;
    height: 11px;
    border-radius: 50%;
    background: #f5cbd8;
    transition: all 0.35s ease;
}
.scene-dot.active {
    width: 28px;
    border-radius: 999px;
    background: linear-gradient(90deg, #ff7597, #d6336c);
    box-shadow: 0 0 10px rgba(255, 117, 151, 0.55);
}
.scene-dot.done {
    background: #ff9ebb;
}
.scene-label {
    font-size: 0.82rem;
    font-weight: 600;
    color: var(--text-muted);
    margin-left: 6px;
    letter-spacing: 0.03em;
}

/* Custom Styling for Streamlit Buttons */
div.stButton > button {
    background: linear-gradient(135deg, #ff7597 0%, #e84a7f 100%) !important;
    color: #ffffff !important;
    border: none !important;
    border-radius: 999px !important;
    padding: 0.75rem 1.8rem !important;
    font-family: 'Quicksand', sans-serif !important;
    font-weight: 700 !important;
    font-size: 1rem !important;
    letter-spacing: 0.02em !important;
    box-shadow: 0 10px 24px rgba(232, 74, 127, 0.28), 0 0 0 3px rgba(255, 255, 255, 0.6) !important;
    transition: transform 0.25s cubic-bezier(0.22, 1, 0.36, 1), box-shadow 0.25s ease !important;
    width: 100%;
    min-height: 50px;
}
div.stButton > button:hover {
    transform: translateY(-2px) scale(1.015) !important;
    box-shadow: 0 14px 28px rgba(232, 74, 127, 0.38), 0 0 0 4px rgba(255, 224, 234, 0.9) !important;
    color: #ffffff !important;
}
div.stButton > button:active {
    transform: translateY(1px) scale(0.99) !important;
}

/* Scrapbook Card Container */
.scrapbook-card {
    background: rgba(255, 253, 249, 0.92);
    background-image: radial-gradient(rgba(255, 182, 203, 0.16) 1px, transparent 1px);
    background-size: 20px 20px;
    border-radius: 26px;
    padding: clamp(1.4rem, 4vw, 2.6rem);
    border: 1.5px solid rgba(255, 175, 200, 0.45);
    box-shadow: 0 18px 45px rgba(173, 72, 108, 0.12), inset 0 0 30px rgba(255, 230, 238, 0.4);
    text-align: center;
    position: relative;
    overflow: hidden;
    animation: fadeSlideUp 0.65s cubic-bezier(0.22, 1, 0.36, 1) both;
}

@keyframes fadeSlideUp {
    from { opacity: 0; transform: translateY(18px) scale(0.98); }
    to { opacity: 1; transform: translateY(0) scale(1); }
}

/* Quiz Answer Option Styling */
.quiz-question-title {
    font-family: 'Cormorant Garamond', serif;
    font-size: clamp(1.5rem, 3.8vw, 2.15rem);
    font-weight: 700;
    color: #5b2339;
    margin: 0.6rem 0 1.2rem 0;
    line-height: 1.3;
}
.quiz-progress-text {
    font-size: 0.88rem;
    font-weight: 700;
    color: #d6336c;
    text-transform: uppercase;
    letter-spacing: 0.1em;
}
.feedback-box {
    margin-top: 1.2rem;
    padding: 1rem 1.3rem;
    border-radius: 18px;
    font-size: 1.05rem;
    font-weight: 600;
    animation: popIn 0.4s cubic-bezier(0.34, 1.56, 0.64, 1) both;
}
.feedback-correct {
    background: linear-gradient(135deg, #fff0f5, #ffe3ec);
    border: 1.5px solid #ff8fab;
    color: #8f1d44;
    box-shadow: 0 8px 22px rgba(255, 117, 151, 0.18);
}
.feedback-wrong {
    background: #fff8f0;
    border: 1.5px dashed #f4a261;
    color: #7c4223;
}

@keyframes popIn {
    from { opacity: 0; transform: scale(0.9); }
    to { opacity: 1; transform: scale(1); }
}

/* Remove iframe border */
iframe {
    border: none !important;
    border-radius: 22px !important;
}
</style>
"""

st.markdown(GLOBAL_CSS, unsafe_allow_html=True)


# ==============================================================================
# PERSISTENT MUSIC PLAYER (SURVIVES STREAMLIT RERUNS VIA PARENT DOM)
# ==============================================================================


def mount_persistent_music_player() -> None:
    """Mount a persistent floating music player on window.parent.document so audio
    continues playing smoothly across Streamlit scene transitions."""
    audio_uri = get_audio_data_uri(MUSIC_PATH)
    has_audio = "true" if audio_uri else "false"
    audio_src_js = json.dumps(audio_uri or "")

    player_script = f"""
    <!DOCTYPE html>
    <html>
    <head>
    <meta charset="utf-8">
    <link href="https://fonts.googleapis.com/css2?family=Quicksand:wght@600;700&display=swap" rel="stylesheet">
    <style>
        * {{ box-sizing: border-box; margin: 0; padding: 0; }}
        body {{
            background: transparent;
            font-family: 'Quicksand', system-ui, sans-serif;
            display: flex;
            justify-content: center;
            align-items: center;
            height: 54px;
            overflow: hidden;
        }}
        .inline-bar {{
            display: flex;
            align-items: center;
            gap: 10px;
            background: rgba(255, 250, 252, 0.92);
            border: 1.5px solid rgba(255, 117, 151, 0.45);
            border-radius: 999px;
            padding: 6px 14px;
            box-shadow: 0 6px 18px rgba(214, 51, 108, 0.14);
        }}
        .inline-btn {{
            display: inline-flex;
            align-items: center;
            gap: 6px;
            background: linear-gradient(135deg, #ff7597, #e84a7f);
            color: #fff;
            border: none;
            border-radius: 999px;
            padding: 6px 14px;
            font-size: 13px;
            font-weight: 700;
            cursor: pointer;
        }}
        .inline-vol {{
            width: 72px;
            accent-color: #e84a7f;
            cursor: pointer;
        }}
    </style>
    </head>
    <body>
    <div class="inline-bar" id="inlineMusicBar">
        <button class="inline-btn" id="inlineMusicBtn" title="Toggle background music">
            <span id="inlineIcon">🎵</span>
            <span id="inlineLabel">Play Music</span>
        </button>
        <input class="inline-vol" id="inlineVol" type="range" min="0" max="1" step="0.05" value="0.65" title="Volume">
    </div>
    <script>
    (function() {{
        const hasAudio = {has_audio};
        const audioSrc = {audio_src_js};

        let targetDoc = document;
        let targetWin = window;
        let sameOriginParent = false;
        try {{
            if (window.parent && window.parent.document && window.parent.document.body) {{
                targetDoc = window.parent.document;
                targetWin = window.parent;
                sameOriginParent = true;
            }}
        }} catch (e) {{
            targetDoc = document;
            targetWin = window;
            sameOriginParent = false;
        }}

        const inlineBtn = document.getElementById('inlineMusicBtn');
        const inlineIcon = document.getElementById('inlineIcon');
        const inlineLabel = document.getElementById('inlineLabel');
        const inlineVol = document.getElementById('inlineVol');

        function setupController(docRef, winRef) {{
            let ctrl = winRef.__mukkuAudioCtrl;
            if (!ctrl) {{
                const audio = docRef.createElement('audio');
                audio.id = 'mukku-bg-audio';
                audio.loop = true;
                audio.preload = 'auto';
                audio.volume = 0;
                if (hasAudio && audioSrc) {{
                    audio.src = audioSrc;
                    audio.dataset.srcLen = String(audioSrc.length);
                }}
                docRef.body.appendChild(audio);

                let fadeTimer = null;
                function fadeVolume(toVol, onDone) {{
                    if (fadeTimer) clearInterval(fadeTimer);
                    const startVol = audio.volume;
                    const steps = 16;
                    let step = 0;
                    fadeTimer = setInterval(() => {{
                        step++;
                        const next = startVol + (toVol - startVol) * (step / steps);
                        audio.volume = Math.max(0, Math.min(1, next));
                        if (step >= steps) {{
                            clearInterval(fadeTimer);
                            fadeTimer = null;
                            if (onDone) onDone();
                        }}
                    }}, 30);
                }}

                ctrl = {{
                    audio: audio,
                    hasAudio: hasAudio,
                    isPlaying: false,
                    targetVol: 0.65,
                    play: function() {{
                        if (!this.hasAudio) return false;
                        audio.play().then(() => {{
                            this.isPlaying = true;
                            fadeVolume(this.targetVol);
                            this.syncUI();
                        }}).catch(() => {{}});
                        return true;
                    }},
                    pause: function() {{
                        this.isPlaying = false;
                        fadeVolume(0, () => {{ audio.pause(); }});
                        this.syncUI();
                    }},
                    toggle: function() {{
                        if (this.isPlaying) this.pause();
                        else this.play();
                    }},
                    setVolume: function(v) {{
                        this.targetVol = Math.max(0, Math.min(1, parseFloat(v)));
                        if (this.isPlaying) audio.volume = this.targetVol;
                    }},
                    syncUI: function() {{
                        const text = !this.hasAudio ? 'No Music File' : (this.isPlaying ? 'Playing' : 'Play Music');
                        const ico = this.isPlaying ? '🎶' : '🎵';
                        inlineIcon.textContent = ico;
                        inlineLabel.textContent = text;
                        const pBtn = docRef.getElementById('mukku-music-toggle-btn');
                        const pIcon = docRef.getElementById('mukku-music-icon');
                        const pLabel = docRef.getElementById('mukku-music-label');
                        if (pBtn && pIcon && pLabel) {{
                            pIcon.textContent = ico;
                            pLabel.textContent = text;
                            pBtn.classList.toggle('playing', this.isPlaying);
                        }}
                    }}
                }};
                winRef.__mukkuAudioCtrl = ctrl;
            }} else if (hasAudio && audioSrc && ctrl.audio.dataset.srcLen !== String(audioSrc.length)) {{
                const wasPlaying = ctrl.isPlaying;
                ctrl.audio.src = audioSrc;
                ctrl.audio.dataset.srcLen = String(audioSrc.length);
                ctrl.hasAudio = true;
                if (wasPlaying) ctrl.audio.play().catch(() => {{}});
            }}
            return ctrl;
        }}

        const ctrl = setupController(targetDoc, targetWin);

        inlineBtn.addEventListener('click', () => {{
            ctrl.toggle();
        }});
        inlineVol.addEventListener('input', (e) => {{
            ctrl.setVolume(e.target.value);
        }});

        if (sameOriginParent && !targetDoc.getElementById('mukku-music-player-root')) {{
            const style = targetDoc.createElement('style');
            style.id = 'mukku-music-player-style';
            style.textContent = `
                #mukku-music-player-root {{
                    position: fixed;
                    bottom: 16px;
                    right: 16px;
                    z-index: 999999;
                    display: flex;
                    align-items: center;
                    gap: 10px;
                    background: rgba(255, 250, 252, 0.92);
                    backdrop-filter: blur(14px);
                    -webkit-backdrop-filter: blur(14px);
                    border: 1.5px solid rgba(255, 117, 151, 0.45);
                    border-radius: 999px;
                    padding: 7px 14px;
                    box-shadow: 0 10px 28px rgba(214, 51, 108, 0.18);
                    font-family: 'Quicksand', system-ui, sans-serif;
                }}
                #mukku-music-toggle-btn {{
                    display: flex;
                    align-items: center;
                    gap: 6px;
                    background: linear-gradient(135deg, #ff7597, #e84a7f);
                    color: white;
                    border: none;
                    border-radius: 999px;
                    padding: 6px 13px;
                    font-size: 13px;
                    font-weight: 700;
                    cursor: pointer;
                }}
                #mukku-music-toggle-btn.playing {{
                    animation: mukkuPulse 2s infinite;
                }}
                @keyframes mukkuPulse {{
                    0%, 100% {{ box-shadow: 0 0 0 0 rgba(255, 117, 151, 0.55); }}
                    50% {{ box-shadow: 0 0 0 8px rgba(255, 117, 151, 0); }}
                }}
                #mukku-music-vol {{
                    width: 68px;
                    accent-color: #e84a7f;
                    cursor: pointer;
                }}
            `;
            targetDoc.head.appendChild(style);
            const root = targetDoc.createElement('div');
            root.id = 'mukku-music-player-root';
            root.innerHTML = `
                <button id="mukku-music-toggle-btn" title="Toggle romantic background music">
                    <span id="mukku-music-icon">🎵</span>
                    <span id="mukku-music-label">Play Music</span>
                </button>
                <input id="mukku-music-vol" type="range" min="0" max="1" step="0.05" value="0.65" title="Volume">
            `;
            targetDoc.body.appendChild(root);
            targetDoc.getElementById('mukku-music-toggle-btn').addEventListener('click', () => ctrl.toggle());
            targetDoc.getElementById('mukku-music-vol').addEventListener('input', (e) => ctrl.setVolume(e.target.value));
        }}

        ctrl.syncUI();
    }})();
    </script>
    </body>
    </html>
    """
    components.html(player_script, height=56)


# ==============================================================================
# SCENE PROGRESS HEADER
# ==============================================================================

SCENE_TITLES = {
    1: "Welcome",
    2: "Gossip Game",
    3: "First Picture",
    4: "Ten Memories",
    5: "Little Things",
    6: "Love Letters",
    7: "Final Surprise",
}


def get_active_scenes() -> list[int]:
    """Return active scene numbers (skip Scene 3 if first_photo.jpg is absent)."""
    if FIRST_PHOTO_PATH.is_file():
        return [1, 2, 3, 4, 5, 6, 7]
    return [1, 2, 4, 5, 6, 7]


def render_scene_header() -> None:
    """Render a delicate progress indicator at the top of the experience."""
    active_scenes = get_active_scenes()
    current = st.session_state.scene
    if current not in active_scenes:
        current = active_scenes[0]
    current_pos = active_scenes.index(current) + 1
    dots_html = []
    for s in active_scenes:
        cls = "scene-dot"
        if s == current:
            cls += " active"
        elif s < current:
            cls += " done"
        dots_html.append(f'<span class="{cls}" title="{SCENE_TITLES[s]}"></span>')

    st.markdown(
        f"""
        <div class="scene-nav-bar">
            {''.join(dots_html)}
            <span class="scene-label">Chapter {current_pos} of {len(active_scenes)} · {SCENE_TITLES[current]}</span>
        </div>
        """,
        unsafe_allow_html=True,
    )


# ==============================================================================
# SCENE 1 — ROMANTIC WELCOME
# ==============================================================================


def render_scene_1() -> None:
    audio_uri = get_audio_data_uri(MUSIC_PATH)
    has_music = "true" if audio_uri else "false"
    audio_src_js = json.dumps(audio_uri or "")
    welcome_html = f"""
    <!DOCTYPE html>
    <html>
    <head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,600;0,700;1,500&family=Dancing+Script:wght@700&family=Quicksand:wght@500;600;700&display=swap" rel="stylesheet">
    <style>
        * {{ box-sizing: border-box; margin: 0; padding: 0; }}
        body {{
            font-family: 'Quicksand', sans-serif;
            background: transparent;
            overflow: hidden;
            display: flex;
            align-items: center;
            justify-content: center;
            min-height: 440px;
            padding: 16px;
        }}
        .hero-card {{
            position: relative;
            width: 100%;
            max-width: 760px;
            min-height: 400px;
            border-radius: 30px;
            padding: clamp(28px, 6vw, 56px) clamp(20px, 5vw, 44px);
            background: linear-gradient(145deg, rgba(255,255,255,0.92), rgba(255,228,238,0.88), rgba(245,232,255,0.88));
            border: 2px solid rgba(255, 166, 193, 0.55);
            box-shadow: 0 24px 60px rgba(214, 51, 108, 0.16), 0 0 50px rgba(255, 182, 206, 0.45);
            text-align: center;
            display: flex;
            flex-direction: column;
            align-items: center;
            justify-content: center;
            overflow: hidden;
            animation: cardGlow 4s ease-in-out infinite alternate;
        }}
        @keyframes cardGlow {{
            from {{ box-shadow: 0 20px 50px rgba(214, 51, 108, 0.14), 0 0 30px rgba(255, 182, 206, 0.35); }}
            to {{ box-shadow: 0 26px 65px rgba(214, 51, 108, 0.24), 0 0 55px rgba(255, 158, 187, 0.6); }}
        }}
        .badge {{
            display: inline-block;
            background: rgba(255, 117, 151, 0.14);
            color: #c92a63;
            font-weight: 700;
            font-size: 0.82rem;
            letter-spacing: 0.14em;
            text-transform: uppercase;
            padding: 7px 18px;
            border-radius: 999px;
            border: 1px solid rgba(255, 117, 151, 0.35);
            margin-bottom: 18px;
            z-index: 2;
        }}
        h1 {{
            font-family: 'Dancing Script', cursive;
            font-size: clamp(2.6rem, 8vw, 4.4rem);
            color: #c92a63;
            text-shadow: 0 4px 18px rgba(255, 117, 151, 0.28);
            margin-bottom: 14px;
            z-index: 2;
            animation: fadeUp 1s ease both;
        }}
        .subtitle {{
            font-family: 'Cormorant Garamond', serif;
            font-style: italic;
            font-size: clamp(1.3rem, 3.8vw, 1.9rem);
            color: #5c2b3e;
            margin-bottom: 28px;
            z-index: 2;
            animation: fadeUp 1.3s ease both;
        }}
        .music-pill {{
            z-index: 2;
            display: inline-flex;
            align-items: center;
            gap: 8px;
            background: rgba(255, 255, 255, 0.9);
            border: 1.5px solid #ff9ebb;
            color: #b8285b;
            padding: 10px 22px;
            border-radius: 999px;
            font-weight: 700;
            font-size: 0.95rem;
            cursor: pointer;
            box-shadow: 0 8px 20px rgba(214, 51, 108, 0.12);
            transition: all 0.25s ease;
            animation: fadeUp 1.6s ease both;
        }}
        .music-pill:hover {{
            transform: scale(1.05);
            background: #fff0f5;
        }}
        .particle {{
            position: absolute;
            pointer-events: none;
            user-select: none;
            z-index: 1;
            opacity: 0;
        }}
        @keyframes floatUp {{
            0% {{ transform: translateY(40px) scale(0.7) rotate(0deg); opacity: 0; }}
            15% {{ opacity: 0.85; }}
            85% {{ opacity: 0.75; }}
            100% {{ transform: translateY(-420px) scale(1.15) rotate(25deg); opacity: 0; }}
        }}
        @keyframes sparkleTwinkle {{
            0%, 100% {{ opacity: 0; transform: scale(0.4); }}
            50% {{ opacity: 0.95; transform: scale(1.15); }}
        }}
        @keyframes fadeUp {{
            from {{ opacity: 0; transform: translateY(16px); }}
            to {{ opacity: 1; transform: translateY(0); }}
        }}
    </style>
    </head>
    <body>
        <div class="hero-card" id="hero">
            <div class="badge">✨ Five Years of Us ✨</div>
            <h1>Hey Mukku! ❤️</h1>
            <p class="subtitle">I have made a little something for us...</p>
            <button class="music-pill" id="welcomeMusicBtn">
                <span id="wMusicIcon">🎵</span>
                <span id="wMusicText">Turn on Romantic Music</span>
            </button>
        </div>

        <script>
        const hero = document.getElementById('hero');
        const hearts = ['❤️', '💖', '🌸', '💕', '🌷', '💗'];

        function spawnHeart() {{
            const el = document.createElement('span');
            el.className = 'particle';
            el.textContent = hearts[Math.floor(Math.random() * hearts.length)];
            el.style.left = (5 + Math.random() * 90) + '%';
            el.style.bottom = '-20px';
            el.style.fontSize = (14 + Math.random() * 18) + 'px';
            const dur = 4.5 + Math.random() * 3.5;
            el.style.animation = `floatUp ${{dur}}s linear forwards`;
            hero.appendChild(el);
            setTimeout(() => el.remove(), dur * 1000);
        }}

        function spawnSparkle() {{
            const el = document.createElement('span');
            el.className = 'particle';
            el.textContent = '✨';
            el.style.left = (6 + Math.random() * 88) + '%';
            el.style.top = (8 + Math.random() * 84) + '%';
            el.style.fontSize = (10 + Math.random() * 14) + 'px';
            const dur = 2.2 + Math.random() * 2;
            el.style.animation = `sparkleTwinkle ${{dur}}s ease-in-out forwards`;
            hero.appendChild(el);
            setTimeout(() => el.remove(), dur * 1000);
        }}

        for (let i = 0; i < 8; i++) setTimeout(spawnHeart, i * 350);
        for (let i = 0; i < 10; i++) setTimeout(spawnSparkle, i * 280);
        setInterval(spawnHeart, 650);
        setInterval(spawnSparkle, 500);

        const btn = document.getElementById('welcomeMusicBtn');
        const wIcon = document.getElementById('wMusicIcon');
        const wText = document.getElementById('wMusicText');
        const hasMusic = {has_music};
        const fallbackAudioSrc = {audio_src_js};
        let localAudio = null;

        function getParentCtrl() {{
            try {{
                if (window.parent && window.parent.__mukkuAudioCtrl) {{
                    return window.parent.__mukkuAudioCtrl;
                }}
            }} catch (e) {{}}
            return null;
        }}

        function updateWelcomeMusicUI() {{
            if (!hasMusic) {{
                wIcon.textContent = '🎵';
                wText.textContent = 'Add assets/romantic_music.mp3 for music';
                return;
            }}
            const ctrl = getParentCtrl();
            const playing = ctrl ? ctrl.isPlaying : (localAudio && !localAudio.paused);
            if (playing) {{
                wIcon.textContent = '🎶';
                wText.textContent = 'Romantic Music Playing (Tap to Pause)';
            }} else {{
                wIcon.textContent = '🎵';
                wText.textContent = 'Turn on Romantic Music';
            }}
        }}

        btn.addEventListener('click', () => {{
            if (!hasMusic) return;
            const ctrl = getParentCtrl();
            if (ctrl) {{
                ctrl.toggle();
                setTimeout(updateWelcomeMusicUI, 150);
                return;
            }}
            if (!localAudio) {{
                localAudio = new Audio(fallbackAudioSrc);
                localAudio.loop = true;
                localAudio.volume = 0.65;
            }}
            if (localAudio.paused) {{
                localAudio.play().then(updateWelcomeMusicUI).catch(() => {{}});
            }} else {{
                localAudio.pause();
                updateWelcomeMusicUI();
            }}
        }});
        updateWelcomeMusicUI();
        </script>
    </body>
    </html>
    """
    components.html(welcome_html, height=455)

    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        if st.button("Ready for a little surprise? 💖", key="btn_start_surprise"):
            go_to_scene(2)
            st.rerun()


# ==============================================================================
# SCENE 2 — OUR FAVOURITE GOSSIP GAME
# ==============================================================================


def render_confetti_burst() -> None:
    """Client-side hearts & confetti burst for correct answers."""
    burst_html = """
    <div id="burst" style="height:0;overflow:visible;"></div>
    <script>
    (function() {
        let doc = document;
        try { if (window.parent && window.parent.document) doc = window.parent.document; } catch(e) {}
        const colors = ['#ff7597', '#ff9ebb', '#ffd166', '#cdb4db', '#ff4d6d', '#a2d2ff'];
        const emojis = ['❤️', '💖', '😂', '✨', '💕'];
        for (let i = 0; i < 38; i++) {
            const p = doc.createElement('div');
            const isEmoji = i % 3 === 0;
            p.textContent = isEmoji ? emojis[i % emojis.length] : '';
            p.style.position = 'fixed';
            p.style.left = (20 + Math.random() * 60) + 'vw';
            p.style.top = '45vh';
            p.style.zIndex = '999998';
            p.style.pointerEvents = 'none';
            if (!isEmoji) {
                p.style.width = '10px';
                p.style.height = '10px';
                p.style.borderRadius = i % 2 === 0 ? '50%' : '2px';
                p.style.background = colors[i % colors.length];
            } else {
                p.style.fontSize = (18 + Math.random() * 14) + 'px';
            }
            const angle = Math.random() * Math.PI * 2;
            const dist = 90 + Math.random() * 220;
            const dx = Math.cos(angle) * dist;
            const dy = Math.sin(angle) * dist - 80;
            p.animate([
                { transform: 'translate(0, 0) scale(1) rotate(0deg)', opacity: 1 },
                { transform: `translate(${dx}px, ${dy}px) scale(0.8) rotate(${Math.random()*360}deg)`, opacity: 0 }
            ], { duration: 1100 + Math.random() * 500, easing: 'cubic-bezier(0.22, 1, 0.36, 1)' });
            doc.body.appendChild(p);
            setTimeout(() => p.remove(), 1700);
        }
    })();
    </script>
    """
    components.html(burst_html, height=0)


def render_scene_2() -> None:
    st.markdown(
        """
        <div class="scrapbook-card" style="margin-bottom: 1rem;">
            <div style="font-size: 0.85rem; font-weight: 700; letter-spacing: 0.12em; color: #d6336c; text-transform: uppercase;">
                Mini-Game ✨
            </div>
            <h2 class="font-script" style="font-size: clamp(2.1rem, 6vw, 3.1rem); color: #c92a63; margin: 0.3rem 0;">
                How Well Do You Know Us, Mukku?
            </h2>
            <p style="color: #7a4c5e; font-size: 0.98rem; margin: 0;">
                Answer carefully... your gossip partner is judging! 😜
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    if st.session_state.quiz_completed:
        render_confetti_burst()
        st.markdown(
            """
            <div class="scrapbook-card">
                <div style="font-size: 3rem; margin-bottom: 0.5rem;">🎉💖🥂</div>
                <h3 class="font-script" style="font-size: clamp(1.9rem, 5vw, 2.7rem); color: #c92a63; margin-bottom: 0.8rem;">
                    3 / 3 — Certified Soulmate!
                </h3>
                <p class="font-serif" style="font-size: clamp(1.25rem, 3.5vw, 1.65rem); color: #4a2535; line-height: 1.55; max-width: 620px; margin: 0 auto 1.4rem auto;">
                    "Congratulations Mukku! You know us pretty well. But you still have to spend forever with me to unlock all the secrets. ❤️"
                </p>
            </div>
            """,
            unsafe_allow_html=True,
        )
        st.write("")
        c1, c2, c3 = st.columns([1, 2, 1])
        with c2:
            if FIRST_PHOTO_PATH.is_file():
                if st.button("Continue to Our First Picture 📸", key="btn_quiz_continue"):
                    go_to_scene(3)
                    st.rerun()
            else:
                if st.button("Continue to Our Ten Memories 📸", key="btn_quiz_continue"):
                    go_to_scene(4)
                    st.rerun()
        return

    q_idx = st.session_state.quiz_index
    total_q = len(QUIZ_QUESTIONS)
    q_data = QUIZ_QUESTIONS[q_idx]
    progress_pct = int(((q_idx + (1 if st.session_state.quiz_answered_correctly else 0)) / total_q) * 100)

    st.markdown(
        f"""
        <div class="scrapbook-card">
            <div class="quiz-progress-text">Question {q_idx + 1} of {total_q}</div>
            <div style="width: 100%; max-width: 340px; height: 8px; background: #ffe0ea; border-radius: 999px; margin: 10px auto 14px auto; overflow: hidden;">
                <div style="width: {max(progress_pct, 12)}%; height: 100%; background: linear-gradient(90deg, #ff7597, #d6336c); border-radius: 999px; transition: width 0.4s ease;"></div>
            </div>
            <div class="quiz-question-title">{html.escape(q_data['question'])}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.write("")
    letters = ["A", "B", "C", "D"]
    cols = st.columns(len(q_data["options"]))
    for i, opt in enumerate(q_data["options"]):
        with cols[i]:
            label = f"{letters[i]}. {opt}"
            if st.button(label, key=f"quiz_{q_idx}_{i}", disabled=st.session_state.quiz_answered_correctly):
                if opt == q_data["correct"]:
                    st.session_state.quiz_answered_correctly = True
                    st.session_state.quiz_feedback = q_data["correct_response"]
                    st.session_state.quiz_feedback_is_correct = True
                else:
                    st.session_state.quiz_feedback = q_data["wrong_responses"].get(
                        opt, "Haha nice try! Think again, Mukku! 😂❤️"
                    )
                    st.session_state.quiz_feedback_is_correct = False
                st.rerun()

    if st.session_state.quiz_feedback:
        fb_class = "feedback-correct" if st.session_state.quiz_feedback_is_correct else "feedback-wrong"
        st.markdown(
            f'<div class="feedback-box {fb_class}">{html.escape(st.session_state.quiz_feedback)}</div>',
            unsafe_allow_html=True,
        )
        if st.session_state.quiz_feedback_is_correct:
            render_confetti_burst()
            st.write("")
            c1, c2, c3 = st.columns([1, 2, 1])
            with c2:
                next_label = "Next Question ➡️" if q_idx + 1 < total_q else "See Your Result 🎁"
                if st.button(next_label, key=f"quiz_next_{q_idx}"):
                    if q_idx + 1 < total_q:
                        st.session_state.quiz_index += 1
                        st.session_state.quiz_answered_correctly = False
                        st.session_state.quiz_feedback = ""
                        st.session_state.quiz_feedback_is_correct = False
                    else:
                        st.session_state.quiz_completed = True
                    st.rerun()


# ==============================================================================
# SCENE 3 — OUR FIRST PICTURE
# ==============================================================================


def render_scene_3() -> None:
    first_uri = get_image_data_uri(FIRST_PHOTO_PATH)
    if first_uri:
        img_block = f'<img src="{first_uri}" alt="Our First Photograph" class="polaroid-img" />'
    else:
        img_block = """
        <div class="polaroid-placeholder">
            <div style="font-size:3rem;margin-bottom:8px;">📷❤️</div>
            <div style="font-weight:700;color:#b8285b;">Our First Photograph</div>
            <div style="font-size:0.85rem;color:#7a4c5e;margin-top:4px;">Add <code>assets/first_photo.jpg</code> to display it here</div>
        </div>
        """

    scene3_html = f"""
    <!DOCTYPE html>
    <html>
    <head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,600;1,500&family=Dancing+Script:wght@700&family=Quicksand:wght@500;600;700&display=swap" rel="stylesheet">
    <style>
        * {{ box-sizing: border-box; margin: 0; padding: 0; }}
        body {{
            font-family: 'Quicksand', sans-serif;
            background: transparent;
            display: flex;
            flex-direction: column;
            align-items: center;
            justify-content: center;
            padding: 10px;
            overflow-x: hidden;
        }}
        .stage {{
            position: relative;
            width: 100%;
            max-width: 680px;
            min-height: 540px;
            display: flex;
            align-items: center;
            justify-content: center;
            perspective: 1400px;
        }}
        /* Closed Scrapbook Cover */
        .scrapbook-cover {{
            position: absolute;
            width: min(92vw, 370px);
            height: 450px;
            background: linear-gradient(145deg, #ff9ebb, #ff7597);
            border-radius: 12px 24px 24px 12px;
            border-left: 14px solid #d6336c;
            box-shadow: 0 22px 48px rgba(173, 52, 95, 0.28);
            display: flex;
            flex-direction: column;
            align-items: center;
            justify-content: center;
            color: white;
            cursor: pointer;
            z-index: 5;
            transform-origin: left center;
            transition: transform 1.15s cubic-bezier(0.25, 1, 0.35, 1), opacity 0.8s ease;
            padding: 24px;
            text-align: center;
        }}
        .scrapbook-cover.open {{
            transform: rotateY(-115deg) scale(0.95);
            opacity: 0;
            pointer-events: none;
        }}
        .cover-ribbon {{
            border: 2px dashed rgba(255,255,255,0.75);
            border-radius: 16px;
            padding: 32px 20px;
            width: 100%;
            height: 100%;
            display: flex;
            flex-direction: column;
            align-items: center;
            justify-content: center;
        }}
        .tap-hint {{
            margin-top: 22px;
            background: rgba(255,255,255,0.92);
            color: #d6336c;
            padding: 9px 20px;
            border-radius: 999px;
            font-weight: 700;
            font-size: 0.92rem;
            box-shadow: 0 6px 16px rgba(0,0,0,0.12);
            animation: bounce 1.8s infinite;
        }}
        @keyframes bounce {{
            0%, 100% {{ transform: translateY(0); }}
            50% {{ transform: translateY(-5px); }}
        }}

        /* Polaroid Reveal */
        .polaroid-wrap {{
            opacity: 0;
            transform: scale(0.88) translateY(20px);
            transition: all 1s cubic-bezier(0.22, 1, 0.36, 1) 0.35s;
            width: min(94vw, 440px);
            position: relative;
        }}
        .polaroid-wrap.revealed {{
            opacity: 1;
            transform: scale(1) translateY(0);
        }}
        .polaroid {{
            background: #ffffff;
            padding: 16px 16px 24px 16px;
            border-radius: 8px;
            box-shadow: 0 20px 50px rgba(143, 45, 86, 0.2);
            border: 1px solid #f7dce5;
            position: relative;
        }}
        .tape {{
            position: absolute;
            top: -12px;
            left: 50%;
            transform: translateX(-50%) rotate(-2deg);
            width: 110px;
            height: 26px;
            background: rgba(255, 194, 212, 0.72);
            border-radius: 4px;
            box-shadow: 0 2px 6px rgba(0,0,0,0.08);
        }}
        .photo-frame {{
            width: 100%;
            height: 320px;
            background: #fff5f8;
            border-radius: 4px;
            overflow: hidden;
            display: flex;
            align-items: center;
            justify-content: center;
        }}
        .polaroid-img {{
            width: 100%;
            height: 100%;
            object-fit: contain;
            transition: transform 9s ease-out;
        }}
        .polaroid-wrap.revealed .polaroid-img {{
            transform: scale(1.07);
        }}
        .polaroid-placeholder {{
            text-align: center;
            padding: 20px;
        }}
        .caption-main {{
            font-family: 'Dancing Script', cursive;
            font-size: clamp(1.5rem, 4.5vw, 1.95rem);
            color: #c92a63;
            margin-top: 16px;
            text-align: center;
        }}
        .caption-sub {{
            font-family: 'Cormorant Garamond', serif;
            font-style: italic;
            font-size: clamp(1.05rem, 3vw, 1.25rem);
            color: #6b3d50;
            margin-top: 6px;
            text-align: center;
        }}
        .mini-heart {{
            position: absolute;
            pointer-events: none;
            animation: floatHeart 3.8s ease-out forwards;
        }}
        @keyframes floatHeart {{
            0% {{ transform: translateY(0) scale(0.7); opacity: 0; }}
            20% {{ opacity: 0.9; }}
            100% {{ transform: translateY(-220px) scale(1.2); opacity: 0; }}
        }}
    </style>
    </head>
    <body>
        <div class="stage" id="stage">
            <div class="scrapbook-cover" id="cover">
                <div class="cover-ribbon">
                    <div style="font-size: 2.6rem; margin-bottom: 12px;">📖💖</div>
                    <div style="font-family: 'Dancing Script', cursive; font-size: 2.2rem;">Our Scrapbook</div>
                    <div style="font-size: 0.95rem; opacity: 0.92; margin-top: 6px;">Chapter 1: Where It All Began</div>
                    <div class="tap-hint">Tap to Open ✨</div>
                </div>
            </div>

            <div class="polaroid-wrap" id="polaroid">
                <div class="polaroid">
                    <div class="tape"></div>
                    <div class="photo-frame">
                        {img_block}
                    </div>
                    <div class="caption-main">And this is where our beautiful story began...</div>
                    <div class="caption-sub">One picture, countless memories waiting to happen.</div>
                </div>
            </div>
        </div>

        <script>
        const cover = document.getElementById('cover');
        const polaroid = document.getElementById('polaroid');
        const stage = document.getElementById('stage');
        let opened = false;

        function spawnTinyHeart() {{
            const h = document.createElement('span');
            h.className = 'mini-heart';
            h.textContent = ['❤️', '💗', '🌸', '💕'][Math.floor(Math.random() * 4)];
            h.style.left = (10 + Math.random() * 80) + '%';
            h.style.bottom = '40px';
            h.style.fontSize = (13 + Math.random() * 12) + 'px';
            stage.appendChild(h);
            setTimeout(() => h.remove(), 3800);
        }}

        function openBook() {{
            if (opened) return;
            opened = true;
            cover.classList.add('open');
            polaroid.classList.add('revealed');
            setInterval(spawnTinyHeart, 550);
        }}

        cover.addEventListener('click', openBook);
        // Also auto-open smoothly after a brief pause so Mukku sees the closed -> open animation
        setTimeout(openBook, 1200);
        </script>
    </body>
    </html>
    """
    components.html(scene3_html, height=575)

    c1, c2, c3 = st.columns([1, 2, 1])
    with c2:
        if st.button("Turn the Page: Our Ten Memories ✨", key="btn_to_scene4"):
            go_to_scene(4)
            st.rerun()


# ==============================================================================
# SCENE 4 — OUR TEN MEMORIES (0.5s JS SLIDESHOW + SCRAPBOOK GALLERY)
# ==============================================================================


def render_scene_4() -> None:
    slides = []
    missing_files = []
    for idx, filename in enumerate(TEN_MEMORY_FILENAMES, start=1):
        img_path = ASSETS_DIR / filename
        uri = get_image_data_uri(img_path)
        if not uri:
            missing_files.append(f"assets/{filename}")
        slides.append(
            {
                "index": idx,
                "filename": filename,
                "counter": f"{idx:02d}/10",
                "caption": TEN_MEMORIES_CAPTIONS.get(idx, f"Memory {idx}"),
                "uri": uri or "",
            }
        )

    if missing_files:
        st.warning(
            "Missing or unreadable memory image(s): "
            + ", ".join(f"`{m}`" for m in missing_files)
        )

    slides_json = json.dumps(slides)

    scene4_html = f"""
    <!DOCTYPE html>
    <html>
    <head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,600;1,500&family=Dancing+Script:wght@700&family=Quicksand:wght@500;600;700&display=swap" rel="stylesheet">
    <style>
        * {{ box-sizing: border-box; margin: 0; padding: 0; }}
        body {{
            font-family: 'Quicksand', sans-serif;
            background: transparent;
            color: #4a2535;
            padding: 8px;
        }}
        .header-box {{
            text-align: center;
            margin-bottom: 14px;
        }}
        .header-box h2 {{
            font-family: 'Dancing Script', cursive;
            font-size: clamp(2rem, 6vw, 3rem);
            color: #c92a63;
        }}
        .header-box p {{
            color: #7a4c5e;
            font-size: 0.95rem;
        }}

        /* Cinematic Filmstrip / Scrapbook Slideshow */
        .slideshow-container {{
            position: relative;
            width: 100%;
            max-width: 720px;
            margin: 0 auto;
            background: #fffdf9;
            border-radius: 24px;
            padding: 16px;
            border: 2px solid rgba(255, 166, 193, 0.5);
            box-shadow: 0 20px 50px rgba(173, 72, 108, 0.16);
        }}
        .filmstrip-top {{
            display: flex;
            justify-content: space-between;
            align-items: center;
            margin-bottom: 10px;
            padding: 0 6px;
        }}
        .counter-badge {{
            background: linear-gradient(135deg, #ff7597, #d6336c);
            color: white;
            font-weight: 700;
            font-size: 0.85rem;
            padding: 4px 12px;
            border-radius: 999px;
            letter-spacing: 0.08em;
        }}
        .progress-track {{
            flex: 1;
            height: 7px;
            background: #ffe0ea;
            border-radius: 999px;
            margin-left: 12px;
            overflow: hidden;
        }}
        .progress-fill {{
            height: 100%;
            width: 10%;
            background: linear-gradient(90deg, #ff7597, #d6336c);
            transition: width 0.25s ease;
        }}
        .slide-stage {{
            position: relative;
            width: 100%;
            height: clamp(300px, 52vh, 440px);
            background: linear-gradient(135deg, #fff5f8, #f9efff);
            border-radius: 16px;
            overflow: hidden;
            display: flex;
            align-items: center;
            justify-content: center;
        }}
        .slide-img {{
            position: absolute;
            inset: 0;
            width: 100%;
            height: 100%;
            object-fit: contain;
            opacity: 0;
            transform: scale(1);
            transition: opacity 0.22s ease-in-out, transform 0.65s ease-out;
        }}
        .slide-img.active {{
            opacity: 1;
            transform: scale(1.03);
            z-index: 2;
        }}
        .slide-caption {{
            text-align: center;
            font-family: 'Cormorant Garamond', serif;
            font-style: italic;
            font-size: 1.25rem;
            color: #5c2b3e;
            margin-top: 12px;
            min-height: 30px;
        }}

        /* Scrapbook Gallery (shown after 5s sequence) */
        .gallery-wrap {{
            display: none;
            animation: fadeIn 0.8s ease both;
        }}
        .gallery-wrap.visible {{
            display: block;
        }}
        @keyframes fadeIn {{
            from {{ opacity: 0; transform: translateY(14px); }}
            to {{ opacity: 1; transform: translateY(0); }}
        }}
        .gallery-toolbar {{
            display: flex;
            justify-content: center;
            margin: 10px 0 18px 0;
        }}
        .replay-btn {{
            background: #fff0f5;
            border: 1.5px solid #ff8fab;
            color: #c92a63;
            font-family: 'Quicksand', sans-serif;
            font-weight: 700;
            padding: 8px 18px;
            border-radius: 999px;
            cursor: pointer;
            transition: all 0.2s ease;
        }}
        .replay-btn:hover {{
            background: #ff7597;
            color: white;
        }}
        .gallery-grid {{
            display: grid;
            grid-template-columns: repeat(auto-fill, minmax(220px, 1fr));
            gap: 20px;
            max-width: 920px;
            margin: 0 auto;
        }}
        .polaroid-card {{
            background: #ffffff;
            padding: 12px 12px 18px 12px;
            border-radius: 8px;
            box-shadow: 0 12px 28px rgba(173, 72, 108, 0.14);
            border: 1px solid #f7dce5;
            transition: transform 0.28s ease, box-shadow 0.28s ease;
            position: relative;
        }}
        .polaroid-card:nth-child(odd) {{ transform: rotate(-1.2deg); }}
        .polaroid-card:nth-child(even) {{ transform: rotate(1.2deg); }}
        .polaroid-card:hover {{
            transform: rotate(0deg) translateY(-5px) scale(1.02);
            box-shadow: 0 18px 36px rgba(173, 72, 108, 0.22);
            z-index: 3;
        }}
        .card-img-box {{
            width: 100%;
            height: 220px;
            background: #fff5f8;
            border-radius: 4px;
            overflow: hidden;
            display: flex;
            align-items: center;
            justify-content: center;
        }}
        .card-img-box img {{
            width: 100%;
            height: 100%;
            object-fit: contain;
        }}
        .card-num {{
            position: absolute;
            top: 18px;
            right: 18px;
            background: rgba(255,255,255,0.88);
            color: #c92a63;
            font-size: 0.72rem;
            font-weight: 700;
            padding: 2px 8px;
            border-radius: 999px;
        }}
        .card-cap {{
            font-family: 'Dancing Script', cursive;
            font-size: 1.28rem;
            color: #6b2d46;
            text-align: center;
            margin-top: 10px;
            line-height: 1.25;
        }}
    </style>
    </head>
    <body>
        <div class="header-box">
            <h2>Our Ten Memories 📸</h2>
            <p id="subtitleText">Hold on... reliving 10 moments in 5 seconds ✨</p>
        </div>

        <div class="slideshow-container" id="slideshowBox">
            <div class="filmstrip-top">
                <span class="counter-badge" id="slideCounter">01/10</span>
                <div class="progress-track">
                    <div class="progress-fill" id="progressFill"></div>
                </div>
            </div>
            <div class="slide-stage" id="slideStage"></div>
            <div class="slide-caption" id="slideCaption"></div>
        </div>

        <div class="gallery-wrap" id="galleryWrap">
            <div class="gallery-toolbar">
                <button class="replay-btn" id="replayBtn">🎞️ Replay 5-Second Slideshow</button>
            </div>
            <div class="gallery-grid" id="galleryGrid"></div>
        </div>

        <script>
        const slides = {slides_json};
        const stage = document.getElementById('slideStage');
        const counterEl = document.getElementById('slideCounter');
        const fillEl = document.getElementById('progressFill');
        const captionEl = document.getElementById('slideCaption');
        const slideshowBox = document.getElementById('slideshowBox');
        const galleryWrap = document.getElementById('galleryWrap');
        const galleryGrid = document.getElementById('galleryGrid');
        const subtitleText = document.getElementById('subtitleText');

        // Build slide elements
        slides.forEach((s, idx) => {{
            let slideEl;
            if (s.uri) {{
                slideEl = document.createElement('img');
                slideEl.src = s.uri;
                slideEl.alt = 'Memory ' + s.counter;
            }} else {{
                slideEl = document.createElement('div');
                slideEl.style.display = 'flex';
                slideEl.style.alignItems = 'center';
                slideEl.style.justifyContent = 'center';
                slideEl.style.color = '#b8285b';
                slideEl.style.fontWeight = '700';
                slideEl.textContent = 'Missing image: assets/' + s.filename;
            }}
            slideEl.className = 'slide-img' + (idx === 0 ? ' active' : '');
            stage.appendChild(slideEl);

            // Build gallery card
            const card = document.createElement('div');
            card.className = 'polaroid-card';
            card.innerHTML = `
                <span class="card-num">${{s.counter}}</span>
                <div class="card-img-box">
                    ${{s.uri ? `<img src="${{s.uri}}" alt="Memory ${{s.counter}}">` : `<span style="color:#b8285b;font-size:0.85rem;padding:12px;text-align:center;">Missing: assets/${{s.filename}}</span>`}}
                </div>
                <div class="card-cap">${{s.caption}}</div>
            `;
            galleryGrid.appendChild(card);
        }});

        const slideImgs = document.querySelectorAll('.slide-img');
        let timer = null;

        function runSlideshow() {{
            slideshowBox.style.display = 'block';
            galleryWrap.classList.remove('visible');
            subtitleText.textContent = 'Hold on... reliving 10 moments in 5 seconds ✨';

            let current = 0;
            function showSlide(i) {{
                slideImgs.forEach((el, idx) => el.classList.toggle('active', idx === i));
                counterEl.textContent = slides[i].counter;
                fillEl.style.width = ((i + 1) * 10) + '%';
                captionEl.textContent = slides[i].caption;
            }}

            showSlide(0);
            if (timer) clearInterval(timer);

            // Exact 500ms per photograph (0.5 seconds * 10 = 5.0 seconds)
            timer = setInterval(() => {{
                current++;
                if (current < slides.length) {{
                    showSlide(current);
                }} else {{
                    clearInterval(timer);
                    timer = null;
                    slideshowBox.style.display = 'none';
                    galleryWrap.classList.add('visible');
                    subtitleText.textContent = 'Every single page of our story ❤️';
                }}
            }}, 500);
        }}

        document.getElementById('replayBtn').addEventListener('click', runSlideshow);
        runSlideshow();
        </script>
    </body>
    </html>
    """
    components.html(scene4_html, height=960, scrolling=True)

    c1, c2, c3 = st.columns([1, 2, 1])
    with c2:
        if st.button("Continue to 10 Little Things 💕", key="btn_to_scene5"):
            go_to_scene(5)
            st.rerun()


# ==============================================================================
# SCENE 5 — 10 LITTLE THINGS I LOVE ABOUT YOU
# ==============================================================================


def render_scene_5() -> None:
    items_json = json.dumps(TEN_THINGS_I_LOVE)
    scene5_html = f"""
    <!DOCTYPE html>
    <html>
    <head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <link href="https://fonts.googleapis.com/css2?family=Dancing+Script:wght@700&family=Quicksand:wght@500;600;700&display=swap" rel="stylesheet">
    <style>
        * {{ box-sizing: border-box; margin: 0; padding: 0; }}
        body {{
            font-family: 'Quicksand', sans-serif;
            background: transparent;
            color: #4a2535;
            padding: 8px;
        }}
        .title-wrap {{
            text-align: center;
            margin-bottom: 18px;
        }}
        .title-wrap h2 {{
            font-family: 'Dancing Script', cursive;
            font-size: clamp(2rem, 6vw, 3.1rem);
            color: #c92a63;
        }}
        .title-wrap p {{
            color: #7a4c5e;
            font-size: 0.95rem;
            margin-top: 4px;
        }}
        .opened-counter {{
            display: inline-block;
            margin-top: 8px;
            background: rgba(255,255,255,0.85);
            border: 1px solid #ff9ebb;
            color: #c92a63;
            font-weight: 700;
            font-size: 0.85rem;
            padding: 5px 14px;
            border-radius: 999px;
        }}
        .cards-grid {{
            display: grid;
            grid-template-columns: repeat(auto-fill, minmax(175px, 1fr));
            gap: 16px;
            max-width: 920px;
            margin: 0 auto;
        }}
        .flip-card {{
            height: 175px;
            perspective: 1000px;
            cursor: pointer;
            position: relative;
        }}
        .flip-inner {{
            position: relative;
            width: 100%;
            height: 100%;
            transition: transform 0.65s cubic-bezier(0.34, 1.56, 0.64, 1);
            transform-style: preserve-3d;
        }}
        .flip-card.flipped .flip-inner {{
            transform: rotateY(180deg);
        }}
        .face {{
            position: absolute;
            inset: 0;
            backface-visibility: hidden;
            -webkit-backface-visibility: hidden;
            border-radius: 20px;
            display: flex;
            flex-direction: column;
            align-items: center;
            justify-content: center;
            padding: 16px;
            text-align: center;
            box-shadow: 0 10px 24px rgba(173, 72, 108, 0.13);
        }}
        .front {{
            background: linear-gradient(145deg, #ff9ebb, #ff7597);
            color: white;
            border: 2px solid rgba(255,255,255,0.65);
        }}
        .front .num {{
            font-family: 'Dancing Script', cursive;
            font-size: 2.3rem;
            line-height: 1;
        }}
        .front .hint {{
            font-size: 0.8rem;
            opacity: 0.92;
            margin-top: 8px;
            font-weight: 600;
        }}
        .back {{
            background: #fffdf9;
            color: #5c2b3e;
            border: 2px solid #ffadc6;
            transform: rotateY(180deg);
            font-weight: 600;
            font-size: 0.96rem;
            line-height: 1.4;
        }}
        .heart-pop {{
            position: absolute;
            pointer-events: none;
            font-size: 18px;
            z-index: 20;
            animation: popUp 0.9s ease-out forwards;
        }}
        @keyframes popUp {{
            0% {{ transform: translate(0, 0) scale(0.6); opacity: 1; }}
            100% {{ transform: translate(var(--dx), var(--dy)) scale(1.2); opacity: 0; }}
        }}
    </style>
    </head>
    <body>
        <div class="title-wrap">
            <h2>10 Little Things I Love About You</h2>
            <p>Tap each card to flip it open ❤️</p>
            <span class="opened-counter" id="openedCount">0 / 10 opened</span>
        </div>
        <div class="cards-grid" id="cardsGrid"></div>

        <script>
        const items = {items_json};
        const grid = document.getElementById('cardsGrid');
        const countEl = document.getElementById('openedCount');
        const openedSet = new Set();

        function burstHearts(card) {{
            const icons = ['❤️', '💖', '💕', '🌸'];
            for (let i = 0; i < 6; i++) {{
                const h = document.createElement('span');
                h.className = 'heart-pop';
                h.textContent = icons[i % icons.length];
                h.style.left = '50%';
                h.style.top = '45%';
                h.style.setProperty('--dx', ((Math.random() - 0.5) * 90) + 'px');
                h.style.setProperty('--dy', (-35 - Math.random() * 60) + 'px');
                card.appendChild(h);
                setTimeout(() => h.remove(), 900);
            }}
        }}

        items.forEach((msg, idx) => {{
            const card = document.createElement('div');
            card.className = 'flip-card';
            card.innerHTML = `
                <div class="flip-inner">
                    <div class="face front">
                        <div class="num">#${{idx + 1}}</div>
                        <div style="font-size:1.3rem;margin-top:4px;">💗</div>
                        <div class="hint">Tap to reveal</div>
                    </div>
                    <div class="face back">
                        <div style="font-size:1.1rem;margin-bottom:6px;">💖</div>
                        <div>${{msg}}</div>
                    </div>
                </div>
            `;
            card.addEventListener('click', () => {{
                card.classList.toggle('flipped');
                if (card.classList.contains('flipped')) {{
                    openedSet.add(idx);
                    burstHearts(card);
                }}
                countEl.textContent = `${{openedSet.size}} / ${{items.length}} opened`;
            }});
            grid.appendChild(card);
        }});
        </script>
    </body>
    </html>
    """
    components.html(scene5_html, height=620, scrolling=True)

    c1, c2, c3 = st.columns([1, 2, 1])
    with c2:
        if st.button("Open Secret Love Letters 💌", key="btn_to_scene6"):
            go_to_scene(6)
            st.rerun()


# ==============================================================================
# SCENE 6 — SECRET LOVE LETTERS
# ==============================================================================


def render_scene_6() -> None:
    letters_json = json.dumps(LOVE_LETTERS)
    scene6_html = f"""
    <!DOCTYPE html>
    <html>
    <head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,600;1,500&family=Dancing+Script:wght@700&family=Quicksand:wght@500;600;700&display=swap" rel="stylesheet">
    <style>
        * {{ box-sizing: border-box; margin: 0; padding: 0; }}
        body {{
            font-family: 'Quicksand', sans-serif;
            background: transparent;
            color: #4a2535;
            padding: 8px;
        }}
        .heading {{
            text-align: center;
            margin-bottom: 22px;
        }}
        .heading h2 {{
            font-family: 'Dancing Script', cursive;
            font-size: clamp(2rem, 6vw, 3rem);
            color: #c92a63;
        }}
        .heading p {{
            color: #7a4c5e;
            font-size: 0.95rem;
            margin-top: 4px;
        }}
        .envelopes-grid {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(260px, 1fr));
            gap: 22px;
            max-width: 920px;
            margin: 0 auto;
        }}
        .env-card {{
            background: linear-gradient(145deg, #fffdf9, #fff0f5);
            border: 1.5px solid #ffb3c6;
            border-radius: 22px;
            padding: 24px 20px;
            text-align: center;
            cursor: pointer;
            box-shadow: 0 14px 32px rgba(173, 72, 108, 0.13);
            transition: transform 0.3s ease, box-shadow 0.3s ease;
            position: relative;
            overflow: hidden;
            min-height: 235px;
            display: flex;
            flex-direction: column;
            align-items: center;
            justify-content: center;
        }}
        .env-card:hover {{
            transform: translateY(-4px);
            box-shadow: 0 18px 40px rgba(173, 72, 108, 0.2);
        }}
        .wax-seal {{
            width: 58px;
            height: 58px;
            border-radius: 50%;
            background: radial-gradient(circle at 35% 35%, #ff7597, #c92a63);
            color: white;
            display: flex;
            align-items: center;
            justify-content: center;
            font-size: 1.5rem;
            margin: 0 auto 12px auto;
            box-shadow: 0 6px 16px rgba(201, 42, 99, 0.35);
            transition: transform 0.45s ease;
        }}
        .env-card.opened .wax-seal {{
            transform: scale(0.75) rotate(15deg);
        }}
        .env-label {{
            font-family: 'Dancing Script', cursive;
            font-size: 1.65rem;
            color: #c92a63;
        }}
        .env-sub {{
            font-size: 0.85rem;
            color: #7a4c5e;
            margin-top: 4px;
        }}
        .tap-open {{
            margin-top: 14px;
            display: inline-block;
            background: #ffe3ec;
            color: #b8285b;
            font-size: 0.8rem;
            font-weight: 700;
            padding: 5px 14px;
            border-radius: 999px;
        }}
        .letter-paper {{
            display: none;
            background: #ffffff;
            border: 1px dashed #ff9ebb;
            border-radius: 14px;
            padding: 18px 16px;
            margin-top: 10px;
            animation: slideLetter 0.55s cubic-bezier(0.22, 1, 0.36, 1) both;
        }}
        .env-card.opened .letter-paper {{
            display: block;
        }}
        .env-card.opened .tap-open {{
            display: none;
        }}
        .letter-text {{
            font-family: 'Cormorant Garamond', serif;
            font-style: italic;
            font-size: 1.25rem;
            color: #4a2535;
            line-height: 1.5;
        }}
        @keyframes slideLetter {{
            from {{ opacity: 0; transform: translateY(18px) scale(0.95); }}
            to {{ opacity: 1; transform: translateY(0) scale(1); }}
        }}
    </style>
    </head>
    <body>
        <div class="heading">
            <h2>I have a few things I want to tell you...</h2>
            <p>Tap each sealed envelope to break the wax seal 💌</p>
        </div>
        <div class="envelopes-grid" id="envGrid"></div>

        <script>
        const letters = {letters_json};
        const grid = document.getElementById('envGrid');

        letters.forEach((item) => {{
            const card = document.createElement('div');
            card.className = 'env-card';
            card.innerHTML = `
                <div class="wax-seal">❤️</div>
                <div class="env-label">${{item.label}}</div>
                <div class="env-sub">${{item.subtitle}}</div>
                <span class="tap-open">Tap to Open ✉️</span>
                <div class="letter-paper">
                    <div class="letter-text">"${{item.message}}"</div>
                </div>
            `;
            card.addEventListener('click', () => {{
                card.classList.toggle('opened');
            }});
            grid.appendChild(card);
        }});
        </script>
    </body>
    </html>
    """
    components.html(scene6_html, height=450, scrolling=True)

    c1, c2, c3 = st.columns([1, 2, 1])
    with c2:
        if st.button("One Last Thing... 💖", key="btn_to_scene7"):
            go_to_scene(7)
            st.rerun()


# ==============================================================================
# SCENE 7 — THE FINAL KISSING PICTURE REVEAL
# ==============================================================================


def render_scene_7() -> None:
    # Security/Surprise requirement: final_kiss.jpg is ONLY loaded and embedded here in Scene 7!
    final_uri = get_image_data_uri(FINAL_KISS_PATH)
    if final_uri:
        hero_img = f'<img src="{final_uri}" alt="Our Final Anniversary Surprise" class="final-img" />'
    else:
        hero_img = """
        <div style="padding: 40px; text-align:center; color:#c92a63;">
            <div style="font-size:3rem;">💋❤️</div>
            <div style="font-weight:700;">Add <code>assets/final_kiss.jpg</code> to reveal our final photo</div>
        </div>
        """

    scene7_html = f"""
    <!DOCTYPE html>
    <html>
    <head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,600;1,500&family=Dancing+Script:wght@700&family=Quicksand:wght@500;600;700&display=swap" rel="stylesheet">
    <style>
        * {{ box-sizing: border-box; margin: 0; padding: 0; }}
        body {{
            font-family: 'Quicksand', sans-serif;
            background: transparent;
            color: #4a2535;
            padding: 8px;
            overflow-x: hidden;
        }}
        .final-stage {{
            position: relative;
            width: 100%;
            max-width: 820px;
            min-height: 620px;
            margin: 0 auto;
            border-radius: 30px;
            background: linear-gradient(155deg, #ffe3ec 0%, #ffd6e5 45%, #f5e6ff 100%);
            border: 2px solid rgba(255, 143, 171, 0.55);
            box-shadow: 0 24px 65px rgba(201, 42, 99, 0.22);
            overflow: hidden;
            display: flex;
            align-items: center;
            justify-content: center;
            padding: clamp(20px, 4vw, 40px);
        }}

        /* Pre-reveal screen */
        .prelude {{
            text-align: center;
            z-index: 5;
            transition: opacity 0.7s ease, transform 0.7s ease;
        }}
        .prelude.hidden {{
            opacity: 0;
            transform: scale(1.08);
            pointer-events: none;
            position: absolute;
        }}
        .beating-heart {{
            font-size: 4.5rem;
            display: inline-block;
            animation: heartbeat 1.25s infinite;
            filter: drop-shadow(0 8px 20px rgba(214, 51, 108, 0.35));
        }}
        @keyframes heartbeat {{
            0%, 100% {{ transform: scale(1); }}
            18% {{ transform: scale(1.22); }}
            35% {{ transform: scale(0.98); }}
            52% {{ transform: scale(1.16); }}
        }}
        .prelude h2 {{
            font-family: 'Dancing Script', cursive;
            font-size: clamp(2.1rem, 6vw, 3.2rem);
            color: #b8285b;
            margin: 16px 0 28px 0;
        }}
        .open-final-btn {{
            background: linear-gradient(135deg, #ff4d79, #c92a63);
            color: white;
            border: none;
            border-radius: 999px;
            padding: 15px 34px;
            font-family: 'Quicksand', sans-serif;
            font-weight: 700;
            font-size: 1.08rem;
            cursor: pointer;
            box-shadow: 0 12px 30px rgba(201, 42, 99, 0.35), 0 0 0 4px rgba(255,255,255,0.65);
            transition: transform 0.25s ease;
        }}
        .open-final-btn:hover {{
            transform: scale(1.06);
        }}

        /* Heart Curtain Reveal */
        .curtain-overlay {{
            position: absolute;
            inset: 0;
            background: radial-gradient(circle, #ff7597, #c92a63);
            z-index: 8;
            clip-path: circle(0% at 50% 50%);
            pointer-events: none;
        }}
        .curtain-overlay.animate {{
            animation: heartReveal 1.35s cubic-bezier(0.7, 0, 0.3, 1) forwards;
        }}
        @keyframes heartReveal {{
            0% {{ clip-path: circle(0% at 50% 50%); opacity: 1; }}
            45% {{ clip-path: circle(85% at 50% 50%); opacity: 1; }}
            100% {{ clip-path: circle(130% at 50% 50%); opacity: 0; }}
        }}

        /* Hero Final Reveal */
        .final-reveal {{
            display: none;
            flex-direction: column;
            align-items: center;
            text-align: center;
            z-index: 4;
            width: 100%;
            animation: revealIn 1.1s ease 0.35s both;
        }}
        .final-reveal.visible {{
            display: flex;
        }}
        @keyframes revealIn {{
            from {{ opacity: 0; transform: scale(0.92); }}
            to {{ opacity: 1; transform: scale(1); }}
        }}
        .hero-frame {{
            width: min(92%, 440px);
            height: clamp(270px, 46vh, 380px);
            background: #ffffff;
            padding: 12px;
            border-radius: 18px;
            box-shadow: 0 20px 50px rgba(143, 45, 86, 0.25), 0 0 35px rgba(255, 143, 171, 0.55);
            overflow: hidden;
            display: flex;
            align-items: center;
            justify-content: center;
            margin-bottom: 22px;
        }}
        .final-img {{
            width: 100%;
            height: 100%;
            object-fit: contain;
            border-radius: 10px;
            transition: transform 11s ease-out;
        }}
        .final-reveal.visible .final-img {{
            transform: scale(1.06);
        }}
        .final-title {{
            font-family: 'Dancing Script', cursive;
            font-size: clamp(1.9rem, 5.5vw, 2.85rem);
            color: #b8285b;
            text-shadow: 0 2px 12px rgba(255, 255, 255, 0.85);
            margin-bottom: 10px;
        }}
        .final-sub {{
            font-family: 'Cormorant Garamond', serif;
            font-size: clamp(1.15rem, 3.2vw, 1.45rem);
            font-weight: 600;
            color: #5c2b3e;
            line-height: 1.55;
            max-width: 600px;
        }}
        .final-sub p {{
            margin-top: 6px;
        }}
        canvas#fxCanvas {{
            position: absolute;
            inset: 0;
            width: 100%;
            height: 100%;
            pointer-events: none;
            z-index: 3;
        }}
    </style>
    </head>
    <body>
        <div class="final-stage" id="finalStage">
            <canvas id="fxCanvas"></canvas>
            <div class="curtain-overlay" id="curtain"></div>

            <div class="prelude" id="prelude">
                <div class="beating-heart">❤️</div>
                <h2>One last thing, Mukku...</h2>
                <button class="open-final-btn" id="openFinalBtn">Open your final surprise ✨</button>
            </div>

            <div class="final-reveal" id="finalReveal">
                <div class="hero-frame">
                    {hero_img}
                </div>
                <div class="final-title">HAPPY 5TH ANNIVERSARY TO US, MUKKU! ❤️</div>
                <div class="final-sub">
                    <p>Five years down, forever to go.</p>
                    <p>Thank you for being my favourite person, my gossip partner and my happiest place.</p>
                    <p style="font-style: italic; color: #b8285b; margin-top: 10px;">I would choose you, again and again.</p>
                </div>
            </div>
        </div>

        <script>
        const btn = document.getElementById('openFinalBtn');
        const prelude = document.getElementById('prelude');
        const curtain = document.getElementById('curtain');
        const reveal = document.getElementById('finalReveal');
        const canvas = document.getElementById('fxCanvas');
        const ctx = canvas.getContext('2d');

        function resizeCanvas() {{
            canvas.width = canvas.offsetWidth;
            canvas.height = canvas.offsetHeight;
        }}
        resizeCanvas();
        window.addEventListener('resize', resizeCanvas);

        const particles = [];
        const colors = ['#ff4d79', '#ff9ebb', '#ffd166', '#cdb4db', '#ffffff', '#ff7597'];

        function launchFirework() {{
            const cx = canvas.width * (0.15 + Math.random() * 0.7);
            const cy = canvas.height * (0.15 + Math.random() * 0.45);
            for (let i = 0; i < 28; i++) {{
                const angle = (Math.PI * 2 * i) / 28;
                const speed = 1.2 + Math.random() * 2.8;
                particles.push({{
                    x: cx, y: cy,
                    vx: Math.cos(angle) * speed,
                    vy: Math.sin(angle) * speed,
                    alpha: 1,
                    size: 2.2 + Math.random() * 2.5,
                    color: colors[Math.floor(Math.random() * colors.length)],
                    isHeart: false
                }});
            }}
        }}

        function spawnFloatingHeart() {{
            particles.push({{
                x: Math.random() * canvas.width,
                y: canvas.height + 10,
                vx: (Math.random() - 0.5) * 0.8,
                vy: -(0.8 + Math.random() * 1.4),
                alpha: 0.85,
                size: 14 + Math.random() * 12,
                color: '#ff4d79',
                isHeart: true
            }});
        }}

        function animateFX() {{
            ctx.clearRect(0, 0, canvas.width, canvas.height);
            for (let i = particles.length - 1; i >= 0; i--) {{
                const p = particles[i];
                p.x += p.vx;
                p.y += p.vy;
                if (!p.isHeart) {{
                    p.vy += 0.03;
                    p.alpha -= 0.015;
                }} else {{
                    p.alpha -= 0.004;
                }}
                if (p.alpha <= 0) {{
                    particles.splice(i, 1);
                    continue;
                }}
                ctx.save();
                ctx.globalAlpha = p.alpha;
                if (p.isHeart) {{
                    ctx.font = p.size + 'px serif';
                    ctx.fillText('❤️', p.x, p.y);
                }} else {{
                    ctx.fillStyle = p.color;
                    ctx.beginPath();
                    ctx.arc(p.x, p.y, p.size, 0, Math.PI * 2);
                    ctx.fill();
                }}
                ctx.restore();
            }}
            requestAnimationFrame(animateFX);
        }}

        btn.addEventListener('click', () => {{
            prelude.classList.add('hidden');
            curtain.classList.add('animate');
            setTimeout(() => {{
                reveal.classList.add('visible');
                animateFX();
                launchFirework();
                setTimeout(launchFirework, 600);
                setInterval(launchFirework, 2200);
                setInterval(spawnFloatingHeart, 420);
            }}, 450);
        }});
        </script>
    </body>
    </html>
    """
    components.html(scene7_html, height=700, scrolling=True)

    c1, c2, c3 = st.columns([1, 2, 1])
    with c2:
        if st.button("Replay Our Story from the Beginning 🔄❤️", key="btn_replay_all"):
            st.session_state.scene = 1
            st.session_state.quiz_index = 0
            st.session_state.quiz_answered_correctly = False
            st.session_state.quiz_feedback = ""
            st.session_state.quiz_feedback_is_correct = False
            st.session_state.quiz_completed = False
            st.rerun()


# ==============================================================================
# MAIN ROUTER
# ==============================================================================

mount_persistent_music_player()
render_scene_header()

current_scene = st.session_state.scene
if current_scene == 1:
    render_scene_1()
elif current_scene == 2:
    render_scene_2()
elif current_scene == 3:
    if FIRST_PHOTO_PATH.is_file():
        render_scene_3()
    else:
        render_scene_4()
elif current_scene == 4:
    render_scene_4()
elif current_scene == 5:
    render_scene_5()
elif current_scene == 6:
    render_scene_6()
elif current_scene == 7:
    render_scene_7()
