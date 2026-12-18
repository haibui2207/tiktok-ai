#!/usr/bin/env python3
"""
Upload a local MP4 video to TikTok Inbox/Draft via TikTok Content Posting API v2.
Uses only Python 3 standard library (no pip install required).

Reads credentials from /Users/haibui/Desktop/tiktok/.env (never prints secrets).
Saves OAuth tokens to /Users/haibui/Desktop/tiktok/tiktok_tokens.json (gitignored, chmod 600).

Usage:
  1) First-time OAuth login:
       python3 tiktok_upload_draft.py --auth
     (Add --pkce if your TikTok app platform is set to Desktop instead of Web.)

  2) Upload a video to TikTok Inbox/Draft:
       python3 tiktok_upload_draft.py "Affiliate_Brain/Affiliate_Videos/#003_AFF_TaiNghe_A12ProMax/AFF_TaiNghe_A12ProMax_FINAL_1080x1920.mp4"

  3) Check publish/upload status:
       python3 tiktok_upload_draft.py --status "<publish_id>"
"""

import argparse
import base64
import hashlib
import http.server
import json
import os
import secrets
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
import webbrowser
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
ENV_PATH = BASE_DIR / ".env"
TOKEN_PATH = BASE_DIR / "tiktok_tokens.json"

AUTH_URL = "https://www.tiktok.com/v2/auth/authorize/"
TOKEN_URL = "https://open.tiktokapis.com/v2/oauth/token/"
INBOX_INIT_URL = "https://open.tiktokapis.com/v2/post/publish/inbox/video/init/"
STATUS_URL = "https://open.tiktokapis.com/v2/post/publish/status/fetch/"


def load_env(path: Path) -> dict:
    env = {}
    if not path.exists():
        sys.exit(f"Missing {path}. Create .env first.")
    for raw in path.read_text(encoding="utf-8").splitlines():
        line = raw.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        k, v = line.split("=", 1)
        env[k.strip()] = v.strip().strip('"').strip("'")
    return env


def save_tokens(data: dict) -> None:
    data["saved_at"] = int(time.time())
    TOKEN_PATH.write_text(json.dumps(data, indent=2), encoding="utf-8")
    os.chmod(TOKEN_PATH, 0o600)


def load_tokens() -> dict:
    if not TOKEN_PATH.exists():
        sys.exit("No tiktok_tokens.json found. Run: python3 tiktok_upload_draft.py --auth")
    return json.loads(TOKEN_PATH.read_text(encoding="utf-8"))


def post_form(url: str, params: dict) -> dict:
    body = urllib.parse.urlencode(params).encode("utf-8")
    req = urllib.request.Request(
        url,
        data=body,
        headers={
            "Content-Type": "application/x-www-form-urlencoded",
            "Cache-Control": "no-cache",
        },
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        detail = e.read().decode("utf-8", errors="replace")
        sys.exit(f"HTTP {e.code} from {url}: {detail}")


def post_json(url: str, payload: dict, access_token: str) -> dict:
    body = json.dumps(payload).encode("utf-8")
    req = urllib.request.Request(
        url,
        data=body,
        headers={
            "Authorization": f"Bearer {access_token}",
            "Content-Type": "application/json; charset=UTF-8",
        },
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        detail = e.read().decode("utf-8", errors="replace")
        sys.exit(f"HTTP {e.code} from {url}: {detail}")


def do_auth(env: dict, scope: str, use_pkce: bool) -> None:
    client_key = env.get("TIKTOK_CLIENT_KEY", "")
    client_secret = env.get("TIKTOK_CLIENT_SECRET", "")
    redirect_uri = env.get("TIKTOK_REDIRECT_URI", "http://localhost:8000/callback")
    if not client_key or not client_secret:
        sys.exit("TIKTOK_CLIENT_KEY or TIKTOK_CLIENT_SECRET is empty in .env")

    parsed = urllib.parse.urlparse(redirect_uri)
    host = parsed.hostname or "localhost"
    port = parsed.port or 8000
    expected_path = parsed.path or "/callback"

    state = secrets.token_urlsafe(16)
    params = {
        "client_key": client_key,
        "scope": scope,
        "response_type": "code",
        "redirect_uri": redirect_uri,
        "state": state,
    }
    code_verifier = None
    if use_pkce:
        code_verifier = secrets.token_urlsafe(48)
        # TikTok Desktop Login Kit requires lowercase HEX SHA-256 (not base64url)
        params["code_challenge"] = hashlib.sha256(code_verifier.encode("ascii")).hexdigest()
        params["code_challenge_method"] = "S256"

    auth_link = f"{AUTH_URL}?{urllib.parse.urlencode(params)}"
    result = {"code": None, "error": None}

    if host not in ("localhost", "127.0.0.1"):
        print("Opening browser for TikTok OAuth...")
        print(f"Redirect URI: {redirect_uri}")
        print("If browser does not open, visit this URL manually:\n", auth_link, "\n")
        webbrowser.open(auth_link)
        print("After authorizing on TikTok, copy the FULL URL from your browser address bar")
        pasted = input("and paste it here: ").strip()
        qs = urllib.parse.parse_qs(urllib.parse.urlparse(pasted).query)
        if qs.get("state", [None])[0] != state:
            result["error"] = "State mismatch"
        elif "error" in qs:
            result["error"] = qs.get("error_description", qs["error"])[0]
        else:
            result["code"] = qs.get("code", [None])[0]
    else:
        class Handler(http.server.BaseHTTPRequestHandler):
            def do_GET(self):
                req_url = urllib.parse.urlparse(self.path)
                if req_url.path != expected_path:
                    self.send_response(404)
                    self.end_headers()
                    return
                qs = urllib.parse.parse_qs(req_url.query)
                if qs.get("state", [None])[0] != state:
                    result["error"] = "State mismatch"
                elif "error" in qs:
                    result["error"] = qs.get("error_description", qs["error"])[0]
                else:
                    result["code"] = qs.get("code", [None])[0]

                self.send_response(200)
                self.send_header("Content-Type", "text/html; charset=utf-8")
                self.end_headers()
                msg = "Xac thuc thanh cong! Ban co the dong tab nay." if result["code"] else f"Loi: {result['error']}"
                self.wfile.write(f"<html><body><h3>{msg}</h3></body></html>".encode("utf-8"))

            def log_message(self, format, *args):
                return

        server = http.server.HTTPServer((host, port), Handler)
        print(f"Opening browser for TikTok OAuth on {redirect_uri} ...")
        print("If browser does not open, visit this URL manually:\n", auth_link, "\n")
        webbrowser.open(auth_link)
        while result["code"] is None and result["error"] is None:
            server.handle_request()
        server.server_close()

    if result["error"] or not result["code"]:
        sys.exit(f"Authorization failed: {result['error']}")

    token_req = {
        "client_key": client_key,
        "client_secret": client_secret,
        "code": result["code"],
        "grant_type": "authorization_code",
        "redirect_uri": redirect_uri,
    }
    if use_pkce and code_verifier:
        token_req["code_verifier"] = code_verifier

    tokens = post_form(TOKEN_URL, token_req)
    if "access_token" not in tokens:
        sys.exit(f"Token exchange failed: {json.dumps(tokens)}")
    save_tokens(tokens)
    print(f"Saved OAuth tokens to {TOKEN_PATH.name} (scope: {tokens.get('scope')})")


def get_valid_access_token(env: dict) -> str:
    tokens = load_tokens()
    now = int(time.time())
    expires_at = tokens.get("saved_at", 0) + int(tokens.get("expires_in", 0)) - 120
    if now < expires_at and tokens.get("access_token"):
        return tokens["access_token"]

    refresh_token = tokens.get("refresh_token")
    if not refresh_token:
        sys.exit("Access token expired and no refresh_token found. Re-run with --auth.")

    new_tokens = post_form(
        TOKEN_URL,
        {
            "client_key": env.get("TIKTOK_CLIENT_KEY", ""),
            "client_secret": env.get("TIKTOK_CLIENT_SECRET", ""),
            "grant_type": "refresh_token",
            "refresh_token": refresh_token,
        },
    )
    if "access_token" not in new_tokens:
        sys.exit(f"Token refresh failed: {json.dumps(new_tokens)}")
    save_tokens(new_tokens)
    print("Refreshed TikTok access token.")
    return new_tokens["access_token"]


def upload_draft(video_path: Path, env: dict) -> None:
    if not video_path.exists():
        sys.exit(f"Video file not found: {video_path}")
    file_size = video_path.stat().st_size
    if file_size <= 0:
        sys.exit("Video file is empty.")

    access_token = get_valid_access_token(env)
    payload = {
        "source_info": {
            "source": "FILE_UPLOAD",
            "video_size": file_size,
            "chunk_size": file_size,
            "total_chunk_count": 1,
        }
    }
    print(f"Initializing Inbox/Draft upload for {video_path.name} ({file_size / 1024 / 1024:.2f} MB)...")
    res = post_json(INBOX_INIT_URL, payload, access_token)
    err = res.get("error", {})
    if err.get("code") != "ok":
        sys.exit(f"Init failed: {json.dumps(res, ensure_ascii=False)}")

    data = res.get("data", {})
    publish_id = data.get("publish_id")
    upload_url = data.get("upload_url")
    if not publish_id or not upload_url:
        sys.exit(f"Unexpected response: {json.dumps(res, ensure_ascii=False)}")

    video_bytes = video_path.read_bytes()
    put_req = urllib.request.Request(
        upload_url,
        data=video_bytes,
        headers={
            "Content-Type": "video/mp4",
            "Content-Length": str(file_size),
            "Content-Range": f"bytes 0-{file_size - 1}/{file_size}",
        },
        method="PUT",
    )
    try:
        with urllib.request.urlopen(put_req, timeout=180) as resp:
            print(f"Upload HTTP status: {resp.status}")
    except urllib.error.HTTPError as e:
        detail = e.read().decode("utf-8", errors="replace")
        sys.exit(f"Upload PUT failed (HTTP {e.code}): {detail}")

    print("Uploaded to TikTok Inbox/Draft!")
    print(f"publish_id: {publish_id}")
    print("Open TikTok app -> Inbox notifications -> add product link (yellow cart) & post!")
    print(f"Check status later: python3 tiktok_upload_draft.py --status \"{publish_id}\"")


def check_status(publish_id: str, env: dict) -> None:
    access_token = get_valid_access_token(env)
    res = post_json(STATUS_URL, {"publish_id": publish_id}, access_token)
    print(json.dumps(res, indent=2, ensure_ascii=False))


def main() -> None:
    parser = argparse.ArgumentParser(description="Upload MP4 to TikTok Inbox/Draft via Content Posting API v2")
    parser.add_argument("video", nargs="?", help="Path to local MP4 file")
    parser.add_argument("--auth", action="store_true", help="Run OAuth login flow and save tokens locally")
    parser.add_argument("--pkce", action="store_true", help="Enable PKCE (use if app platform is Desktop)")
    parser.add_argument("--scope", default="video.upload", help="OAuth scope (default: video.upload)")
    parser.add_argument("--status", help="Check status of an existing publish_id")
    args = parser.parse_args()

    env = load_env(ENV_PATH)
    if args.auth:
        do_auth(env, scope=args.scope, use_pkce=args.pkce)
    elif args.status:
        check_status(args.status, env)
    elif args.video:
        upload_draft(Path(args.video).expanduser().resolve(), env)
    else:
        parser.print_help()


if __name__ == "__main__":
    main()
