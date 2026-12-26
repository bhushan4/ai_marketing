#!/usr/bin/env python3
"""Small Monid client. Reads MONID_API_KEY and MONID_MAX_COST_PER_RUN from .env.

.env is looked for in the current folder, then its parents. Real environment
variables win over the file. Only `run` costs money.
"""
import argparse
import json
import math
import os
import ssl
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

API = "https://api.monid.ai"
KEYS = ("MONID_API_KEY", "MONID_MAX_COST_PER_RUN")
BUSY = ("READY", "RUNNING", "STOPPING")


def settings(start=None):
    start = Path(start or Path.cwd()).resolve()
    values, source = {}, None
    for folder in (start, *start.parents):
        if (folder / ".env").is_file():
            source = folder / ".env"
            for line in source.read_text(encoding="utf-8-sig").splitlines():
                name, sep, value = line.strip().removeprefix("export ").partition("=")
                if sep and name.strip() in KEYS:
                    value = value.strip()
                    if value[:1] in ("'", '"') and value[-1:] == value[:1] and len(value) > 1:
                        value = value[1:-1]
                    else:
                        value = value.split(" #")[0].strip()
                    values[name.strip()] = value
            break
    values.update({k: os.environ[k] for k in KEYS if os.environ.get(k)})
    return values, source


def limit(values, asked=None):
    """The lower of the .env limit and the one asked for."""
    try:
        cap = float(values.get("MONID_MAX_COST_PER_RUN") or 0.05)
    except ValueError:
        cap = -1
    for n in (cap, asked if asked is not None else 0):
        if not (math.isfinite(n) and n >= 0):
            sys.exit("error: the cost limit must be a number of dollars, 0 or more")
    return round(cap if asked is None else min(cap, asked), 6)


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args):  # never forward the key to another address
        return None


def certificates():
    """Verified TLS. python.org builds on macOS start with no certificates, so use the system file."""
    context = ssl.create_default_context()
    if not context.cert_store_stats()["x509_ca"] and Path("/etc/ssl/cert.pem").is_file():
        context.load_verify_locations("/etc/ssl/cert.pem")
    return context


def call(key, method, path, body=None):
    req = urllib.request.Request(API + path, method=method, data=None if body is None else json.dumps(body).encode(),
                                 headers={"Authorization": f"Bearer {key}", "Content-Type": "application/json",
                                          "User-Agent": "market-data-skill"})
    try:
        with urllib.request.build_opener(NoRedirect, urllib.request.HTTPSHandler(context=certificates())).open(req, timeout=180) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        try:
            data = json.loads(e.read())
        except ValueError:
            data = {}
        if isinstance(data, dict) and data.get("runId"):
            return data  # a run whose provider failed
        hint = {401: "check MONID_API_KEY in .env", 402: "balance too low; top up at https://app.monid.ai"}.get(e.code, "")
        message = data.get("message") if isinstance(data, dict) else None
        sys.exit("error: " + "; ".join(str(x) for x in (f"Monid answered {e.code}", message, hint) if x))
    except (OSError, ValueError) as e:
        extra = " The run may still have started: check https://app.monid.ai before repeating it." if path == "/v1/run" else ""
        sys.exit(f"error: no usable answer from Monid ({e}).{extra}")


def finish(key, run, out, wait):
    end = time.monotonic() + wait
    while run["status"] in BUSY and time.monotonic() < end:
        time.sleep(3)
        run = call(key, "GET", "/v1/runs/" + urllib.parse.quote(run["runId"], safe=""))
    cost = (run.get("cost") or {}).get("value")
    print(f"run {run['runId']}: {run['status']}, cost {'not reported' if cost is None else f'${cost}'}", file=sys.stderr)
    if run["status"] in BUSY:
        sys.exit(f"error: still running. Fetch it later, at no extra charge: monid.py get {run['runId']} --out FILE")
    if run.get("outcome") != "SUCCEEDED":
        sys.exit(f"error: the run failed: {run.get('reason') or json.dumps(run.get('providerResponse'))}")
    text = json.dumps(run.get("output"), ensure_ascii=False, indent=2)
    if out:
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(text + "\n", encoding="utf-8")
        print(f"saved {out}", file=sys.stderr)
    else:
        print(text)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    sub = p.add_subparsers(dest="cmd", required=True)
    sub.add_parser("check", help="test the key and show the balance")
    f = sub.add_parser("find", help="search for endpoints (free)")
    f.add_argument("query")
    i = sub.add_parser("inspect", help="show inputs and price (free)")
    r = sub.add_parser("run", help="run an endpoint (costs money)")
    for s in (i, r):
        s.add_argument("provider")
        s.add_argument("endpoint")
    for name, target in (("body", "body"), ("query", "queryParams"), ("path", "pathParams")):
        r.add_argument(f"--{name}", dest=target, type=json.loads, help=f"JSON for input.{target}")
    r.add_argument("--max-cost", type=float, help="lower this run's limit; cannot raise the one in .env")
    g = sub.add_parser("get", help="fetch an earlier run")
    g.add_argument("run_id")
    for s in (r, g):
        s.add_argument("--out", type=Path)
        s.add_argument("--wait", type=int, default=300, help="seconds to wait (default 300)")
    args = p.parse_args()

    values, source = settings()
    key = values.get("MONID_API_KEY")
    if not key:
        sys.exit(f"error: MONID_API_KEY is empty in {source}" if source else
                 "error: no .env found. Copy .env.example to .env and add MONID_API_KEY")
    if args.cmd == "check":
        cap = limit(values)
        b = call(key, "GET", "/v1/wallet/balance")
        print(f"key works; balance ${b['balance']['value']}; limit per run ${cap}; settings from {source or 'environment'}")
    elif args.cmd == "find":
        print(json.dumps(call(key, "POST", "/v1/discover/endpoints", {"query": args.query}), indent=2))
    elif args.cmd == "inspect":
        print(json.dumps(call(key, "POST", "/v1/inspect", {"provider": args.provider, "endpoint": args.endpoint}), indent=2))
    elif args.cmd == "run":
        given = {k: getattr(args, k) for k in ("body", "queryParams", "pathParams") if getattr(args, k) is not None}
        run = call(key, "POST", "/v1/run", {"provider": args.provider, "endpoint": args.endpoint, "input": given,
                                           "maxCost": limit(values, args.max_cost)})
        finish(key, run, args.out, args.wait)
    else:
        run = call(key, "GET", "/v1/runs/" + urllib.parse.quote(args.run_id, safe=""))
        finish(key, run, args.out, args.wait)


if __name__ == "__main__":
    main()
