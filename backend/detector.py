
from urllib.parse import urlparse
import ipaddress

def analyze_url(url):

    result = {
        "url": url,
        "risk": "Low",
        "warnings": []
    }

    try:
        parsed = urlparse(url)

        if parsed.scheme not in ("http", "https"):
            result["warnings"].append("Invalid URL format")

        hostname = parsed.hostname or ""

        if not hostname:
            result["warnings"].append("Missing website hostname")

        try:
            ipaddress.ip_address(hostname)
            result["warnings"].append(
                "Website uses an IP address"
            )
        except ValueError:
            pass

        if "@" in url:
            result["warnings"].append(
                "URL contains an @ symbol"
            )

        if len(url) > 100:
            result["warnings"].append(
                "Unusually long URL"
            )

        if result["warnings"]:
            result["risk"] = "Medium"

        if not result["warnings"]:
            result["risk"] = "No obvious warning"

    except Exception:
        result["risk"] = "Unknown"
        result["warnings"].append("Unable to analyze URL")

    return result
