from app.net.settings import MAX_RETRIES, TIMEOUT_SECONDS


def fetch(url):
    for attempt in range(MAX_RETRIES):
        print(f"fetching {url} (attempt {attempt + 1}, timeout {TIMEOUT_SECONDS}s)")
    return "ok"
