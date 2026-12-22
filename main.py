import requests

def check(url):
    try:
        r = requests.get(url, timeout=10)
    except requests.RequestException as e:
        return False, f"нет ответа: {type(e).__name__}"
    return r.status_code < 400, f"код {r.status_code}"


urls = ["https://www.saucedemo.com",
    "https://www.automationexercise.com",
    "https://www.noexistingsite.com"]
count = 0
for url in urls:
    ok, info = check(url)
    print("Работает" if ok else "Сбой", "-", url, "-", info)
    if not ok:
        count += 1
print(f"Упало: {count} из {len(urls)}")