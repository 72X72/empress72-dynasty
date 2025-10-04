import os, json, requests

EMAIL = os.getenv("EMPRESSEMAIL")
PASS = os.getenv("EMPRESSPASS")

def retrieve_cookie():
    login_payload = {
        "email": EMAIL,
        "password": PASS
    }

    try:
        r = requests.post("https://www.freecash.com/api/auth/login", json=login_payload)
        if r.headers.get("Content-Type", "").startswith("application/json"):
            data = r.json()
            session_cookie = r.cookies.get("session")
            auth_token = data.get("authToken")
            if session_cookie and auth_token:
                headers = {
                    "User-Agent": "Mozilla/5.0",
                    "Cookie": f"session={session_cookie}; auth={auth_token}"
                }
                with open("mutation_memory.json", "w") as f:
                    json.dump({"session": session_cookie, "auth": auth_token}, f)
                return headers
        else:
            log("⚠️ Login response not JSON. Terrain blocked.")
    except Exception as e:
        log(f"[COOKIE RETRIEVAL FAILED] {str(e)}")
    return None
