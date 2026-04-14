import requests
from bs4 import BeautifulSoup

def scrape_headlines_demo(url):
    import csv

    response = requests.get(url)
    soup = BeautifulSoup(response.text, 'html.parser')

    headlines = soup.find_all('h2')

    headlines_list = []

    for idx, headline in enumerate(headlines, 1):
        text = headline.text.strip()
        headlines_list.append(text)
        print(f"{idx}. {text}")

    # ✅ Save to CSV inside function
    with open('headlines.csv', 'w', newline='', encoding='utf-8') as file:
        writer = csv.writer(file)
        writer.writerow(['Headline'])

        for h in headlines_list:
            writer.writerow([h])


scrape_headlines_demo('https://www.bbc.com/news')