import streamlit as st
import os
import time

from state import ScrapeState
from worker import start_scraper_worker

LOGIN_USER = "fake_sarthak_acc"
OUTPUT_DIR = "output"

# --------------------------------------------------
# SESSION STATE INITIALIZATION (CRITICAL)
# --------------------------------------------------

if "scrape_state" not in st.session_state:
    st.session_state.scrape_state = ScrapeState()

if "worker_thread" not in st.session_state:
    st.session_state.worker_thread = None

if "started_for" not in st.session_state:
    st.session_state.started_for = None

state = st.session_state.scrape_state

# --------------------------------------------------
# UI SETUP
# --------------------------------------------------

st.set_page_config(page_title="Instagram Scraper", layout="centered")
st.title("📸 Instagram Metadata Scraper")

username = st.text_input(
    "Public Instagram username",
    placeholder="e.g. zo.community"
)

progress_bar = st.progress(0.0)
status_text = st.empty()
eta_text = st.empty()

# --------------------------------------------------
# START SCRAPER (ONCE PER USERNAME)
# --------------------------------------------------

if username.strip():
    if st.session_state.started_for != username:
        # Reset everything for a NEW username
        st.session_state.started_for = username
        st.session_state.worker_thread = None
        st.session_state.scrape_state = ScrapeState()
        state = st.session_state.scrape_state

        os.makedirs(OUTPUT_DIR, exist_ok=True)

        st.session_state.worker_thread = start_scraper_worker(
            state=state,
            login_user=LOGIN_USER,
            target_user=username.strip(),
            batch_size=80
        )

# --------------------------------------------------
# UI STATES
# --------------------------------------------------

# 🟡 CONNECTING / WARMUP
if state.status == "RUNNING" and state.total == 0:
    status_text.info(
        "🔌 Connecting to Instagram…\n\n"
        "Instagram may take a few minutes to respond. "
        "The scraper is running safely in the background."
    )
    st.spinner("Waiting for Instagram response…")

# 🟢 RUNNING WITH DATA
elif state.status == "RUNNING" and state.total > 0:
    progress_bar.progress(min(state.scraped / state.total, 1.0))
    status_text.markdown(
        f"📦 **{state.scraped} / {state.total} posts scraped**"
    )

    if state.eta_seconds > 0:
        mins = state.eta_seconds // 60
        secs = state.eta_seconds % 60
        eta_text.markdown(f"⏳ **ETA:** `{mins}m {secs}s`")
    else:
        eta_text.info("⏳ Calculating ETA…")

# ⏸️ PAUSED (RATE LIMIT)
elif state.status == "PAUSED":
    status_text.warning(
        "⏸️ **Instagram rate limit hit**\n\n"
        "The scraper is paused safely and will **auto-resume** after cooldown.\n"
        "You can leave this page open."
    )

# ✅ DONE
elif state.status == "DONE":
    progress_bar.progress(1.0)
    status_text.success(
        f"✅ Scraping completed — **{state.scraped} posts collected**"
    )

    st.divider()

    json_path = os.path.join(OUTPUT_DIR, "posts.json")
    csv_path = os.path.join(OUTPUT_DIR, "posts.csv")

    if os.path.exists(json_path):
        with open(json_path, "rb") as f:
            st.download_button(
                "⬇️ Download JSON",
                f,
                file_name=f"{username}_posts.json",
                mime="application/json",
                use_container_width=True
            )

    if os.path.exists(csv_path):
        with open(csv_path, "rb") as f:
            st.download_button(
                "⬇️ Download CSV",
                f,
                file_name=f"{username}_posts.csv",
                mime="text/csv",
                use_container_width=True
            )

# --------------------------------------------------
# AUTO-REFRESH WHILE ACTIVE
# --------------------------------------------------

if state.status in {"RUNNING", "PAUSED"}:
    time.sleep(1)
    st.rerun()
