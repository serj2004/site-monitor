from monitor import check

def test_working_site():
    ok, info = check("https://www.saucedemo.com")
    assert ok is True
    assert "200" in info

def test_unreachable_site():
    ok, info = check("https://www.noexistingsite.com")
    assert ok is False
    assert "нет ответа" in info

def test_server_error_site():
    ok, info = check("https://httpbin.org/status/500")
    assert ok is False
    assert "500" in info