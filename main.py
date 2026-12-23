from monitor import check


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