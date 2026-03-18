from bs4 import BeautifulSoup
import requests
from google_play_scraper import search

class scrapper():        
    def fetch_website(self, name):
        try:
            headers = {"User-Agent": "Mozilla/5.0"}
            search_url = f"https://www.google.com/search?q={name}"
            response = requests.get(search_url, headers=headers)
            soup = BeautifulSoup(response.text, "html.parser")

            results = []

            for item in soup.find_all("div", class_="tF2Cxc")[:5]:
                title = item.find("h3")
                link = item.find("a")
                if title and link:
                    results.append({
                        "title": title.get_text(),
                        "link": link.get("href")
                    })

            return results if results else [{"title": "No results found", "link": ""}]

        except Exception as e:
            return [{"title": f"Error: {str(e)}", "link": ""}]

    def fetch_app(self, name):
        try:
            results = []

            android_results = search(name, n_hits=5, lang="en", country="us")

            for app in android_results:
                results.append({
                    "title": app["title"],
                    "link": f"https://play.google.com/store/apps/details?id={app['appId']}",
                    "platform": "Android",
                    "rating": round(app["score"], 1) if app["score"] else "N/A",
                    "description": app["summary"][:150] + "..." if app["summary"] else ""
                })

            return results if results else [{"title": "No results found", "link": "", "platform": "", "rating": "", "description": ""}]

        except Exception as e:
            return [{"title": f"Error: {str(e)}", "link": "", "platform": "", "rating": "", "description": ""}]

    def fetch(self, option, name):
        if option == "website":
            return self.fetch_website(name)
        elif option == "app":
            return self.fetch_app(name)                             