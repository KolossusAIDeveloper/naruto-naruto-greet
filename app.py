import streamlit as st
import streamlit.components.v1 as components

APP_SLUG = "greet"
THEME_KEY = f"{APP_SLUG}-theme"

st.set_page_config(page_title="Greet", page_icon="👋", layout="centered")

# The theme cookie is set by client-side JS (see sync script below) and is
# available on the *next* request via st.context.cookies. This lets the
# server render the correct theme on load without flashing the wrong one,
# while the actual source of truth for persistence is localStorage.
cookie_theme = st.context.cookies.get(THEME_KEY) if hasattr(st, "context") else None

if "theme" not in st.session_state:
    st.session_state.theme = cookie_theme if cookie_theme in ("light", "dark") else "dark"


def apply_theme(theme, sync_storage=False):
    """Push the given theme into localStorage/cookie via injected JS."""
    js = f'window.localStorage.setItem("{THEME_KEY}", "{theme}");'
    js += f' document.cookie = "{THEME_KEY}=" + "{theme}" + "; path=/; max-age=31536000; SameSite=Lax";'
    if sync_storage:
        components.html(f"<script>{js}</script>", height=0)


# On first-ever visit (no cookie yet), detect localStorage / OS preference
# client-side, persist it, and reload once so the server renders correctly.
if cookie_theme not in ("light", "dark"):
    components.html(
        f"""
        <script>
        (function() {{
            const key = "{THEME_KEY}";
            let theme = window.localStorage.getItem(key);
            if (theme !== "light" && theme !== "dark") {{
                theme = (window.matchMedia && window.matchMedia("(prefers-color-scheme: light)").matches)
                    ? "light" : "dark";
            }}
            window.localStorage.setItem(key, theme);
            document.cookie = key + "=" + theme + "; path=/; max-age=31536000; SameSite=Lax";
            if (theme !== "{st.session_state.theme}") {{
                window.location.reload();
            }}
        }})();
        </script>
        """,
        height=0,
    )

THEMES = {
    "dark": {
        "bg": "#0e1117",
        "card_bg": "#161b22",
        "text": "#f0f2f6",
        "subtext": "#a6accd",
        "border": "#30363d",
        "accent": "#6ea8fe",
        "accent_text": "#0e1117",
        "input_bg": "#0e1117",
    },
    "light": {
        "bg": "#ffffff",
        "card_bg": "#f6f8fa",
        "text": "#1a1a1a",
        "subtext": "#4b5563",
        "border": "#d0d7de",
        "accent": "#2563eb",
        "accent_text": "#ffffff",
        "input_bg": "#ffffff",
    },
}

t = THEMES[st.session_state.theme]

st.markdown(
    f"""
    <style>
    .stApp {{
        background-color: {t['bg']};
        color: {t['text']};
    }}
    #MainMenu, footer, header {{ visibility: hidden; }}
    .greet-navbar-title {{
        font-size: 1.25rem;
        font-weight: 700;
        color: {t['text']};
        padding: 0.5rem 0;
    }}
    .greet-card {{
        background-color: {t['card_bg']};
        border: 1px solid {t['border']};
        border-radius: 12px;
        padding: 2rem;
        text-align: center;
        margin-top: 1rem;
    }}
    .greet-subtext {{
        color: {t['subtext']};
        font-size: 0.95rem;
        margin-bottom: 1.5rem;
    }}
    .greet-message {{
        font-size: 1.75rem;
        font-weight: 700;
        color: {t['accent']};
        margin-top: 1rem;
    }}
    div[data-testid="stTextInput"] input {{
        background-color: {t['input_bg']};
        color: {t['text']};
        border: 1px solid {t['border']};
    }}
    div[data-testid="stTextInput"] label {{
        color: {t['text']};
    }}
    .stButton > button {{
        background-color: {t['accent']};
        color: {t['accent_text']};
        border: none;
        border-radius: 8px;
        font-weight: 600;
        padding: 0.5rem 1.5rem;
    }}
    .stButton > button:hover {{
        opacity: 0.85;
        color: {t['accent_text']};
    }}
    .stButton > button p {{
        color: {t['accent_text']};
    }}
    </style>
    """,
    unsafe_allow_html=True,
)

nav_col1, nav_col2 = st.columns([5, 1])
with nav_col1:
    st.markdown('<div class="greet-navbar-title">👋 Greet</div>', unsafe_allow_html=True)
with nav_col2:
    toggle_label = "🌙 Dark" if st.session_state.theme == "light" else "☀️ Light"
    if st.button(toggle_label, key="theme_toggle"):
        st.session_state.theme = "light" if st.session_state.theme == "dark" else "dark"
        apply_theme(st.session_state.theme, sync_storage=True)
        st.rerun()

st.markdown('<div class="greet-card">', unsafe_allow_html=True)
st.markdown('<div class="greet-subtext">Tell us your name and get a friendly greeting.</div>', unsafe_allow_html=True)

name = st.text_input("Your name", placeholder="e.g. Naruto", label_visibility="collapsed")

if st.button("Greet me", key="greet_button"):
    display_name = name.strip() if name and name.strip() else "friend"
    st.markdown(f'<div class="greet-message">Hello, {display_name}! 👋</div>', unsafe_allow_html=True)
else:
    st.markdown('<div class="greet-message">Hello, friend! 👋</div>', unsafe_allow_html=True)

st.markdown("</div>", unsafe_allow_html=True)
