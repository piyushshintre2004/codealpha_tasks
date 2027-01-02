# CodeAlpha Task 1 – Web Scraping

## Project Title
Books Web Scraping using Python

## Project Description
This project extracts book information from the Books to Scrape website using Python web scraping techniques.

The project scrapes data from all 50 pages and collects information about 1,000 books.

## Website Used
https://books.toscrape.com/

## Technologies Used
- Python
- Requests
- BeautifulSoup
- Pandas

## Data Collected
- Book Name
- Price
- Availability
- Rating

## Methodology
1. Connected to the website using the Requests library.
2. Parsed HTML content using BeautifulSoup.
3. Extracted book information from HTML elements.
4. Implemented pagination to scrape all 50 pages.
5. Stored the collected information in a Pandas DataFrame.
6. Exported the dataset into a CSV file.

## Dataset Results
- Total Pages Scraped: 50
- Total Books Scraped: 1,000
- Missing Values: 0

## Project Files
- `web_scraping.py` – Python source code.
- `books_data.csv` – Scraped dataset.
- `README.md` – Project documentation.

## How to Run

Install the required libraries:

```bash
pip install requests beautifulsoup4 pandas
```

Run the Python script:

```bash
python web_scraping.py
```

## Conclusion
Successfully scraped information about 1,000 books from 50 website pages and created a structured CSV dataset using Python.

## Internship
CodeAlpha Data Analytics Internship – Task 1

## Author
Piyush Shintre