import os
import json
from instaloader import Profile
import pandas as pd
import time
from instaloader.exceptions import ConnectionException

from scraper.instagram_client import create_loader
from scraper.post_extractor import extract_posts


def run_scraper(profile, batch_size=50, progress_callback=None):
    os.makedirs("output", exist_ok=True)

    all_posts = []
    scraped = 0
    total = profile.mediacount
    start_time = time.time()

    posts_iter = profile.get_posts()   # 🔑 SINGLE ITERATOR

    while True:
        batch = []

        try:
            for _ in range(batch_size):
                post = next(posts_iter)
                batch.append({
                    "shortcode": post.shortcode,
                    "url": f"https://www.instagram.com/p/{post.shortcode}/",
                    "type": "video" if post.is_video else "image",
                    "likes": post.likes,
                    "comments": post.comments,
                    "views": post.video_view_count if post.is_video else None,
                    "caption": post.caption,
                    "date": post.date_utc.isoformat()
                })
        except StopIteration:
            pass
        except ConnectionException:
            if progress_callback:
                progress_callback(scraped, total, -1)
            return "PAUSED", scraped

        if not batch:
            break

        all_posts.extend(batch)
        scraped += len(batch)

        save_output(all_posts)

        if progress_callback:
            elapsed = time.time() - start_time
            speed = scraped / elapsed if elapsed > 0 else 0
            eta = int((total - scraped) / speed) if speed > 0 else 0
            progress_callback(scraped, total, eta)

        if len(batch) < batch_size:
            break

    return "DONE", scraped




def update_progress(scraped, total, start_time, progress_callback):
    """Calculate ETA and call the progress callback."""
    if progress_callback:
        elapsed = time.time() - start_time
        speed = scraped / elapsed if elapsed > 0 else 0
        remaining = total - scraped if total else 0
        eta = int(remaining / speed) if speed > 0 else 0
        progress_callback(scraped, total, eta)


def save_output(all_posts):
    """Save JSON and CSV after every batch."""
    json_path = "output/posts.json"
    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(all_posts, f, indent=2, ensure_ascii=False)

    df = pd.DataFrame(all_posts)
    csv_path = "output/posts.csv"
    df.to_csv(csv_path, index=False)
