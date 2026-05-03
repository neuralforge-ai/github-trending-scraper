import requests
from bs4 import BeautifulSoup
from datetime import datetime

def scrape_github_trending():
    print("🔍 Scraping GitHub Trending...")
    print("-" * 60)
    
    url = "https://github.com/trending"
    headers = {"User-Agent": "Mozilla/5.0"}
    
    response = requests.get(url, headers=headers)
    soup = BeautifulSoup(response.text, "html.parser")
    
    repos = soup.find_all("article", class_="Box-row")
    
    if not repos:
        print("❌ Nothing found!")
        return
    
    results = []
    
    for i, repo in enumerate(repos[:10], 1):
        # Get repo name
        name = repo.find("h2")
        name = name.get_text(strip=True).replace("\n", "").replace(" ", "") if name else "Unknown"
        
        # Get description
        desc = repo.find("p")
        desc = desc.get_text(strip=True) if desc else "No description"
        
        # Get language
        lang = repo.find("span", itemprop="programmingLanguage")
        lang = lang.get_text(strip=True) if lang else "Unknown"
        
        # Get stars
        stars = repo.find_all("a", class_="Link--muted")
        stars_count = stars[0].get_text(strip=True) if stars else "0"
        
        results.append({
            "rank": i,
            "name": name,
            "description": desc,
            "language": lang,
            "stars": stars_count
        })
        
        print(f"#{i} {name}")
        print(f"   📝 {desc[:60]}...")
        print(f"   💻 Language: {lang}")
        print(f"   ⭐ Stars today: {stars_count}")
        print()
    
    # Save to file
    filename = f"trending_{datetime.now().strftime('%Y%m%d_%H%M')}.txt"
    with open(filename, "w", encoding="utf-8") as f:
        f.write(f"GitHub Trending - {datetime.now().strftime('%Y-%m-%d %H:%M')}\n")
        f.write("=" * 60 + "\n\n")
        for r in results:
            f.write(f"#{r['rank']} {r['name']}\n")
            f.write(f"Description: {r['description']}\n")
            f.write(f"Language: {r['language']}\n")
            f.write(f"Stars today: {r['stars']}\n\n")
    
    print(f"✅ Saved to {filename}")
    print("-" * 60)
    print(f"✅ Done! Found {len(results)} trending repos!")

scrape_github_trending()