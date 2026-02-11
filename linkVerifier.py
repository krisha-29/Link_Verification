import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin

# -------- INPUT URL --------
url = "https://example.com"

# -------- DOWNLOAD MAIN PAGE --------
res = requests.get(url)
res.raise_for_status()

soup = BeautifulSoup(res.text, "html.parser")

# -------- FIND ALL LINKS --------
links = soup.find_all("a")

broken_links = []

for link in links:
    href = link.get("href")

    if href is None:
        continue

    # Convert relative URLs to absolute
    full_url = urljoin(url, href)

    # Ignore non-http links
    if not full_url.startswith("http"):
        continue

    try:
        response = requests.get(full_url, timeout=10)

        if response.status_code == 404:
            broken_links.append(full_url)
            print("Broken link:", full_url)

    except requests.exceptions.RequestException:
        print("Failed to reach:", full_url)

# -------- SUMMARY --------
print("\nTotal broken links found:", len(broken_links))
