import requests
from bs4 import BeautifulSoup
import pandas as pd

def scrape_books():
    all_books = []
    for page in range(1, 4):  # first 3 pages
        url = f"https://books.toscrape.com/catalogue/page-{page}.html"
        response = requests.get(url)
        soup = BeautifulSoup(response.text, 'html.parser')
        books = soup.find_all('article', class_='product_pod')
        for book in books:
            title = book.h3.a['title']
            price = book.find('p', class_='price_color').text
            rating = book.p['class'][1] if len(book.p['class']) > 1 else "No rating"
            all_books.append({'Title': title, 'Price': price, 'Rating': rating})
    pd.DataFrame(all_books).to_csv('books_data.csv', index=False)

if __name__ == "__main__":
    scrape_books()
