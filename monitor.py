import requests

def check(url):
    try:
        r = requests.get(url, timeout=10)
    except requests.RequestException as e:
        return False, f"нет ответа: {type(e).__name__}"
    return r.status_code < 400, f"код {r.status_code}"