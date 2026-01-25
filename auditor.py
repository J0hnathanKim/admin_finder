import time
import socket
from urllib.parse import urlparse, urljoin

import requests


ALLOWED_HOSTS = {"127.0.0.1", "localhost"}  # 실습 대상만 허용
PATH_WORDLIST = [
    "/admin",
    "/admin/",
    "/admin.php",
    "/login",
    "/wp-admin/",
    "/secret",
    "/nope",
]

HEADERS = {"User-Agent": "EndpointAuditor/1.0 (+local-lab)"}


def host_allowed(base_url: str) -> bool:
    host = urlparse(base_url).hostname
    return host in ALLOWED_HOSTS


def domain_resolves(host: str) -> bool:
    try:
        socket.getaddrinfo(host, None)
        return True
    except socket.gaierror:
        return False


def fetch(url: str, timeout=6.0):
    # HEAD 먼저, 안 되면 GET
    try:
        r = requests.head(url, headers=HEADERS, timeout=timeout, allow_redirects=True)
        return r.status_code, r.url
    except requests.RequestException:
        pass

    try:
        r = requests.get(url, headers=HEADERS, timeout=timeout, allow_redirects=True, stream=True)
        status, final_url = r.status_code, r.url
        r.close()
        return status, final_url
    except requests.RequestException:
        return None, None


def classify(status: int | None) -> str:
    if status is None:
        return "no_response"
    if status == 200:
        return "ok"
    if status in (301, 302, 307, 308):
        return "redirect"
    if status == 401:
        return "auth_required"
    if status == 403:
        return "forbidden"
    if status == 404:
        return "not_found"
    if 400 <= status < 500:
        return "client_error"
    if 500 <= status < 600:
        return "server_error"
    return "other"


def audit_endpoints(base_url: str, paths: list[str], rps: float = 2.0):
    parsed = urlparse(base_url)
    host = parsed.hostname
    if not host:
        raise ValueError("Invalid base_url")

    if not host_allowed(base_url):
        raise PermissionError(f"Host not allowed: {host} (local lab only).")

    if not domain_resolves(host):
        raise RuntimeError(f"DNS resolve failed for host: {host}")

    delay = 1.0 / max(rps, 0.1)
    results = []

    for p in paths:
        target = urljoin(base_url.rstrip("/") + "/", p.lstrip("/"))
        status, final_url = fetch(target)
        results.append((status, classify(status), target, final_url))
        time.sleep(delay)

    return results


if __name__ == "__main__":
    base = "http://127.0.0.1:8000"
    results = audit_endpoints(base, PATH_WORDLIST, rps=3.0)

    print("status\tcategory\turl\t\t\t\tfinal_url")
    for status, cat, url, final_url in results:
        print(f"{status}\t{cat}\t{url}\t{final_url}")
