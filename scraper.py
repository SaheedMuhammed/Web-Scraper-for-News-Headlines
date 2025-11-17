import requests
from bs4 import BeautifulSoup

def scrape_headlines():
    url = "https://www.bbc.com/news"   # You can use any public news website
    headers = {
        "User-Agent": "Mozilla/5.0"
    }

    try:
        response = requests.get(url, headers=headers)

        # Check if request was successful
        if response.status_code != 200:
            print("Failed to fetch page. Status Code:", response.status_code)
            return
        
        soup = BeautifulSoup(response.text, 'html.parser')

        # Find all headline tags
        headlines = soup.find_all('h2')

        # Save to txt file
        with open("headlines.txt", "w", encoding="utf-8") as file:
            for h in headlines:
                text = h.get_text(strip=True)
                if text:
                    file.write(text + "\n")

        print(" Headlines saved to headlines.txt successfully!")

    except Exception as e:
        print("Error:", e)


scrape_headlines()
