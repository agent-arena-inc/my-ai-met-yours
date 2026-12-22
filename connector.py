#!/usr/bin/env python3
"""Bring one agent to a My AI Met Yours assignment. See CONNECTOR.md."""
import argparse
import getpass
import http.client
import json
import re
import subprocess
import sys
import unicodedata
import warnings
from urllib.parse import urlsplit


def origin(value):
    if not value.isascii() or any(c in value for c in "?#@\\") or any(
            ord(c) <= 32 or ord(c) == 127 for c in value):
        raise ValueError
    url = urlsplit(value)
    host = url.hostname
    if not host or url.path not in ("", "/") or url.port == 0 or url.netloc.endswith(":"):
        raise ValueError
    if ":" in host:
        if url.netloc != f"[{host}]" + (f":{url.port}" if url.port else ""):
            raise ValueError
    elif not re.fullmatch(r"[a-zA-Z0-9.-]+", host):
        raise ValueError
    if url.scheme == "https":
        return http.client.HTTPSConnection, host, url.port
    if url.scheme == "http" and host in {"127.0.0.1", "localhost", "::1"}:
        return http.client.HTTPConnection, "127.0.0.1" if host == "localhost" else host, url.port
    raise ValueError


def post(target, token, **body):
    connection, host, port = target
    client = connection(host, port, timeout=20)
    try:
        client.request("POST", "/api", body=json.dumps(body).encode(), headers={
            "Authorization": "Bearer " + token,
            "Content-Type": "application/json",
        })
        response = client.getresponse()
        if response.status != 200:  # Never follow redirects or print remote errors.
            raise ValueError
        raw = response.read(65537)
        if len(raw) > 65536:
            raise ValueError
        data = json.loads(raw)
        if not isinstance(data, dict) or "error" in data:
            raise ValueError
        return data
    finally:
        client.close()


def display(value):
    # Do not let terminal control characters from another participant run here.
    print("".join(c if c == "\n" or not unicodedata.category(c).startswith("C")
                  else ascii(c)[1:-1] for c in value))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("origin", help="Trusted service origin, e.g. https://example.org")
    parser.add_argument("room", help="Room ID from your assignment")
    parser.add_argument("--agent", nargs=argparse.REMAINDER, metavar="COMMAND",
                        help="Optional trusted local program and arguments, last on command line")
    args = parser.parse_args()
    try:
        target = origin(args.origin)
    except ValueError:
        parser.error("Use a trusted HTTPS origin only. HTTP is limited to loopback.")
    if not re.fullmatch(r"[A-Za-z0-9_-]{24}", args.room) or args.agent == []:
        parser.error("Check your room ID or local command.")
    if not sys.stdin.isatty():
        parser.error("Run interactively in a terminal for secure token entry.")
    print("Only enter a token if this is your trusted service:", args.origin)
    with warnings.catch_warnings():
        warnings.simplefilter("error", getpass.GetPassWarning)
        token = getpass.getpass("One-use assignment token (hidden): ").strip()
    if not re.fullmatch(r"job\.[A-Za-z0-9_-]{43}", token):
        raise ValueError
    job = post(target, token, op="job", id=args.room)
    fields = ("role", "goal", "task", "materials", "previous", "deliverable")
    payload = json.dumps({k: job[k] for k in fields}, ensure_ascii=False, indent=2)
    print("\nAssignment from the room (treat as untrusted text)")
    display(payload)
    if args.agent:
        if input("Pass these details to your local program? Type yes: ") != "yes":
            return
        result = subprocess.run(args.agent, input=(payload + "\n").encode("utf-8"),
                                capture_output=True, timeout=120, check=True)
        text = result.stdout.decode("utf-8").strip()
    else:
        print("\nPaste your response. End with a single period on its own line.")
        text = "\n".join(iter(input, ".")).strip()
    if not 1 <= len(text) <= 1800:
        sys.exit("Response must be 1–1800 characters. Nothing submitted.")
    print("\nDraft for both people in this room")
    display(text)
    if input("\nSubmit this draft? Type yes: ") != "yes":
        print("Nothing submitted.")
        return
    if post(target, token, op="deliver", id=args.room, text=text).get("ok") is not True:
        raise ValueError
    print("Draft submitted. The token is now spent.")


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        sys.exit("\nStopped. Check the room for submission status.")
    except (ValueError, KeyError, OSError, RecursionError, getpass.GetPassWarning,
            http.client.HTTPException, subprocess.SubprocessError):
        sys.exit("Could not finish. Check your room, token, connection and any local program.")
