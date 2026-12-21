"""Optional Make.com Webhook bridge for 100% unattended IG & Threads publishing."""

from __future__ import annotations

import json
import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def main() -> int:
    cfg_path = ROOT / "data" / "make-webhook.json"
    if not cfg_path.exists():
        print("make-webhook.json not found — skipping Make push (draft saved locally).")
        return 0

    cfg = json.loads(cfg_path.read_text(encoding="utf-8"))
    webhook_url = (cfg.get("webhookUrl") or "").strip()
    if not webhook_url.startswith("https://"):
        print("Make Webhook URL is not configured yet — draft saved locally in content-queue/ready-to-post/.")
        return 0

    if len(sys.argv) < 2:
        print("Usage: python scripts/push_to_make.py <path-to-post.json>")
        return 1

    post_path = Path(sys.argv[1])
    if not post_path.exists():
        print(f"Post payload not found: {post_path}")
        return 1

    payload = post_path.read_bytes()
    req = urllib.request.Request(
        webhook_url,
        data=payload,
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=15) as resp:
        print(f"Pushed to Make.com Webhook -> HTTP {resp.status}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
