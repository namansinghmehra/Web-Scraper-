import requests
from bs4 import BeautifulSoup

def scrape_headlines():
    url = 'https://news.google.com/home?hl=en-US&gl=US&ceid=US:en'
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/58.0.3029.110 Safari/537.3'
    }
    try:
        response = requests.get(url, headers=headers)
        response.raise_for_status()
        soup = BeautifulSoup(response.text, 'html.parser')
        headline_tags = soup.find_all('h3')
        headline_list = []
        for tag in headline_tags:
            title = tag.get_text().strip()
            if title:
                headline_list.append(title)
        with open('headlines.txt', 'w', encoding='utf-8') as f:
            for title in headline_list:
                f.write(title + '\n')
    except requests.exceptions.RequestException as e:
        print(f"Error fetching URL: {e}")
    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    scrape_headlines()
