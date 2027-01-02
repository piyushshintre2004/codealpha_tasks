
import requests
from bs4 import BeautifulSoup
import pandas as pd
all_books = []
# Scrape all 50 pages
for page in range(1, 51):
    url = f"https://books.toscrape.com/catalogue/page-{page}.html"
    response = requests.get(url, timeout=20)
    response.encoding = "utf-8"
    response.raise_for_status()
    soup = BeautifulSoup(response.text, "html.parser")
    books = soup.find_all("article", class_="product_pod")
    for book in books:
        title = book.h3.a["title"]
        price = book.find(
            "p", class_="price_color"
        ).get_text(strip=True)
        availability = book.find(
            "p", class_="instock availability"
        ).get_text(strip=True)
        rating = book.p["class"][1]
        all_books.append({
            "Book Name": title,
            "Price": price,
            "Availability": availability,
            "Rating": rating
        })
    print(f"Page {page} completed")
# Create DataFrame
df = pd.DataFrame(all_books)
# Save CSV
df.to_csv("books_data.csv", index=False, encoding="utf-8-sig")
# Dataset validation
print("\nScraping Completed!")
print("Total Books:", len(df))
print("\nFirst 5 Books:")
print(df.head())
print("\nMissing Values:")
print(df.isnull().sum())
print("\nDataset saved successfully!")
