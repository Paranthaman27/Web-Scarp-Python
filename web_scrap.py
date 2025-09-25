import requests
from bs4 import BeautifulSoup

# 1. Target news site (you can replace with any)
url = "https://www.bbc.com/news"

# 2. Fetch page
response = requests.get(url)
if response.status_code != 200:
    print("Failed to retrieve webpage")
    exit()

# 3. Parse HTML
soup = BeautifulSoup(response.text, "html.parser")

# 4. Extract headlines (BBC uses <h2> for headlines)
headlines = []
for h in soup.find_all("h2"):
    text = h.get_text().strip()
    if text:
        headlines.append(text)

# 5. Save to file
with open("headlines.txt", "w", encoding="utf-8") as f:
    for i, line in enumerate(headlines, start=1):
        f.write(f"{i}. {line}\n")

print(f"✅ Scraped {len(headlines)} headlines. Saved to headlines.txt")
