import threading
import time

from instaloader import Profile
from run_scrapper import run_scraper
from instaloader.exceptions import ConnectionException

from scraper.instagram_client import create_loader


def start_scraper_worker(
    state,
    login_user,
    target_user,
    batch_size=10,
    initial_backoff=300,  # 5 minutes
    max_backoff=1800      # 30 minutes
):
    """
    Background scraper worker with auto-resume and adaptive backoff.
    Updates the shared `state` object for Streamlit UI.
    """

    def progress_callback(scraped, total, eta):
        """
        Update ScrapeState for UI.
        `eta=-1` signals rate-limit pause.
        """
        state.scraped = scraped
        state.total = total
        state.eta_seconds = eta
        if eta == -1:
            state.status = "PAUSED"
        else:
            state.status = "RUNNING"

    def worker():
        backoff = initial_backoff
        loader = create_loader(login_user)

    # ----------------------------
    # CREATE PROFILE ONCE
    # ----------------------------
        while True:
            try:
                print("🔍 Fetching profile metadata...")
                profile = Profile.from_username(loader.context, target_user)
    
                state.total = profile.mediacount
                state.scraped = 0
                state.status = "RUNNING"
                state.eta_seconds = 0
    
                print(f"✅ Profile loaded. Total posts: {state.total}")
                break

            except ConnectionException as e:
                if "Please wait a few minutes" in str(e):
                    state.status = "PAUSED"
                    state.eta_seconds = -1
                    print(
                        f"⚠️ Rate-limited while fetching profile. "
                        f"Sleeping {backoff//60} minutes..."
                    )
                    time.sleep(backoff)
                    backoff = min(backoff * 2, max_backoff)
                else:
                    raise

        # ----------------------------
        # SCRAPE USING SAME PROFILE
        # ----------------------------
        while True:
            print(f"🚀 Starting scraping for {target_user}...")
            state.status = "RUNNING"

            try:
                status, scraped_total = run_scraper(
                    profile=profile,              # ✅ SAME PROFILE
                    batch_size=batch_size,
                    progress_callback=progress_callback
                )

                state.scraped = scraped_total
                state.status = status
                state.eta_seconds = 0

                if status == "DONE":
                    print("✅ Scraping completed")
                    break

            except ConnectionException as e:
                if "Please wait a few minutes" in str(e):
                    state.status = "PAUSED"
                    state.eta_seconds = -1
                    print(
                        f"⚠️ Rate-limited during scraping. "
                        f"Sleeping {backoff//60} minutes..."
                    )
                    time.sleep(backoff)
                    backoff = min(backoff * 2, max_backoff)
                else:
                    raise

            except Exception as e:
                state.status = "PAUSED"
                print(f"❌ Unexpected error: {e}")
                time.sleep(backoff)


    # Start background thread
    thread = threading.Thread(target=worker, daemon=True)
    thread.start()
    return thread
