import json
import os
from instaloader import Profile

PROGRESS_FILE = "state/progress.json"

def load_progress():
    """Load last scraped shortcode to resume scraping."""
    if os.path.exists(PROGRESS_FILE):
        with open(PROGRESS_FILE, "r") as f:
            return json.load(f).get("last_shortcode")
    return None


def save_progress(shortcode):
    """Save the last scraped shortcode."""
    os.makedirs("state", exist_ok=True)
    with open(PROGRESS_FILE, "w") as f:
        json.dump({"last_shortcode": shortcode}, f)


# def extract_posts(loader, username, progress_callback=None, max_posts=None):
#     profile = Profile.from_username(loader.context, username)
#     total_posts = profile.mediacount

#     if progress_callback:
#         progress_callback(0, total_posts, 0)  # now SAFE

#     last_shortcode = load_progress()
#     collecting = last_shortcode is None
#     all_posts = []
#     scraped_count = 0

#     print("Waiting for first post...")

#     for post in profile.get_posts():
#         if not collecting:
#             if post.shortcode == last_shortcode:
#                 collecting = True
#             continue

#         all_posts.append({
#             "shortcode": post.shortcode,
#             "url": f"https://www.instagram.com/p/{post.shortcode}/",
#             "type": "video" if post.is_video else "image",
#             "likes": post.likes,
#             "comments": post.comments,
#             "views": post.video_view_count if post.is_video else None,
#             "caption": post.caption,
#             "date": post.date_utc.isoformat()
#         })

#         save_progress(post.shortcode)
#         scraped_count += 1

#         if progress_callback:
#             progress_callback(scraped_count, total_posts,
#                               total_posts - scraped_count)

#         if max_posts and scraped_count >= max_posts:
#             break

#     return all_posts

def extract_posts(loader, username, progress_callback=None, max_posts=None):
    profile = Profile.from_username(loader.context, username)
    total_posts = profile.mediacount

    if progress_callback:
        progress_callback(0, total_posts, 0)

    all_posts = []
    scraped_count = 0

    print("Waiting for first post...")

    for post in profile.get_posts():
        all_posts.append({
            "shortcode": post.shortcode,
            "url": f"https://www.instagram.com/p/{post.shortcode}/",
            "type": "video" if post.is_video else "image",
            "likes": post.likes,
            "comments": post.comments,
            "views": post.video_view_count if post.is_video else None,
            "caption": post.caption,
            "date": post.date_utc.isoformat()
        })

        scraped_count += 1

        if progress_callback:
            progress_callback(
                scraped_count,
                total_posts,
                total_posts - scraped_count
            )

        if max_posts and scraped_count >= max_posts:
            break

    return all_posts
