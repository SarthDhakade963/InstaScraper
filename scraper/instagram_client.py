import instaloader


def create_loader(login_user: str):
    L = instaloader.Instaloader(
        download_pictures=False,
        download_videos=False,
        download_video_thumbnails=False,
        save_metadata=False,
        compress_json=False,
        max_connection_attempts=1,
        request_timeout=60,
    )

    # Human-like pacing
    L.context.sleep = True
    L.context.request_interval = 2
    L.context.request_interval_min = 1

    L.load_session_from_file(login_user)
    return L
