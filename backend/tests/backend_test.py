"""Backend API tests for Trident Enterprise."""
import os
import pytest
import requests

BASE_URL = os.environ.get("REACT_APP_BACKEND_URL", "https://trident-plastics.preview.emergentagent.com").rstrip("/")
ADMIN_EMAIL = "admin@tridententerprise.com"
ADMIN_PASSWORD = "Admin@123"


@pytest.fixture(scope="session")
def api():
    s = requests.Session()
    s.headers.update({"Content-Type": "application/json"})
    return s


@pytest.fixture(scope="session")
def admin_token(api):
    r = api.post(f"{BASE_URL}/api/auth/login", json={"email": ADMIN_EMAIL, "password": ADMIN_PASSWORD})
    assert r.status_code == 200, f"Login failed: {r.status_code} {r.text}"
    return r.json()["access_token"]


@pytest.fixture(scope="session")
def auth_headers(admin_token):
    return {"Authorization": f"Bearer {admin_token}", "Content-Type": "application/json"}


# ---------------------- Health ----------------------
def test_root_health(api):
    r = api.get(f"{BASE_URL}/api/")
    assert r.status_code == 200
    assert r.json().get("status") == "ok"


# ---------------------- Public content ----------------------
@pytest.mark.parametrize("name", ["content", "products", "settings", "testimonials", "faq"])
def test_get_content_public(api, name):
    r = api.get(f"{BASE_URL}/api/content/{name}")
    assert r.status_code == 200, r.text
    data = r.json()
    assert data is not None


def test_get_content_invalid(api):
    r = api.get(f"{BASE_URL}/api/content/unknown")
    assert r.status_code == 400


# ---------------------- Inquiries public ----------------------
def test_create_inquiry_valid(api):
    payload = {
        "name": "TEST_Tester",
        "email": "test_tester@example.com",
        "phone": "1234567890",
        "company": "TEST Co",
        "product": "Polyethylene (PE)",
        "message": "Interested in bulk PE granules"
    }
    r = api.post(f"{BASE_URL}/api/inquiries", json=payload)
    assert r.status_code == 200, r.text
    data = r.json()
    assert "id" in data
    assert data["email"] == payload["email"]
    assert data["name"] == payload["name"]


def test_create_inquiry_invalid_email(api):
    payload = {"name": "T", "email": "not-an-email", "message": "hi"}
    r = api.post(f"{BASE_URL}/api/inquiries", json=payload)
    assert r.status_code == 422


# ---------------------- Auth ----------------------
def test_login_success(api):
    r = api.post(f"{BASE_URL}/api/auth/login", json={"email": ADMIN_EMAIL, "password": ADMIN_PASSWORD})
    assert r.status_code == 200
    data = r.json()
    assert "access_token" in data and isinstance(data["access_token"], str)
    assert data["user"]["email"] == ADMIN_EMAIL
    # Cookie
    assert "access_token" in r.cookies or any("access_token" in c.name for c in r.cookies)


def test_login_wrong_password(api):
    r = api.post(f"{BASE_URL}/api/auth/login", json={"email": ADMIN_EMAIL, "password": "wrongpass"})
    assert r.status_code == 401


def test_me_without_token(api):
    r = requests.get(f"{BASE_URL}/api/auth/me")
    assert r.status_code == 401


def test_me_with_token(auth_headers):
    r = requests.get(f"{BASE_URL}/api/auth/me", headers=auth_headers)
    assert r.status_code == 200
    assert r.json()["email"] == ADMIN_EMAIL


# ---------------------- Admin protected ----------------------
def test_put_content_no_auth():
    r = requests.put(f"{BASE_URL}/api/content/products", json={"data": []})
    assert r.status_code == 401


def test_put_content_with_auth_persists(auth_headers):
    # Read current
    cur = requests.get(f"{BASE_URL}/api/content/products").json()
    # Write same data back (roundtrip, preserves content)
    r = requests.put(f"{BASE_URL}/api/content/products",
                     json={"data": cur}, headers=auth_headers)
    assert r.status_code == 200, r.text
    # Verify GET returns same
    r2 = requests.get(f"{BASE_URL}/api/content/products")
    assert r2.status_code == 200
    assert r2.json() == cur


def test_get_inquiries_no_auth():
    r = requests.get(f"{BASE_URL}/api/inquiries")
    assert r.status_code == 401


def test_get_inquiries_with_auth(auth_headers):
    r = requests.get(f"{BASE_URL}/api/inquiries", headers=auth_headers)
    assert r.status_code == 200
    assert isinstance(r.json(), list)


def test_delete_inquiry_flow(auth_headers):
    # Create new inquiry
    p = {"name": "TEST_ToDelete", "email": "delete_me@example.com", "message": "delete me"}
    cr = requests.post(f"{BASE_URL}/api/inquiries", json=p)
    assert cr.status_code == 200
    iid = cr.json()["id"]

    # Delete with auth
    dr = requests.delete(f"{BASE_URL}/api/inquiries/{iid}", headers=auth_headers)
    assert dr.status_code == 200

    # Delete again -> 404
    dr2 = requests.delete(f"{BASE_URL}/api/inquiries/{iid}", headers=auth_headers)
    assert dr2.status_code == 404


def test_delete_inquiry_no_auth():
    r = requests.delete(f"{BASE_URL}/api/inquiries/nonexistent-id")
    assert r.status_code == 401
