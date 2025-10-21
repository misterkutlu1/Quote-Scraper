# 💬 Quote Scraper

A Python script that scrapes famous quotes, their authors, and associated tags from the website [quotes.toscrape.com](http://quotes.toscrape.com). The scraped data is then saved into a clean, structured `quotes.csv` file.

This project demonstrates web scraping skills using the `requests` and `BeautifulSoup4` libraries.

## ✨ Features

-   **Scrapes Data**: Extracts quote text, author, and tags.
-   **Error Handling**: Includes basic error handling for network issues.
-   **Structured Output**: Saves the data to a well-formatted CSV file for easy use in other applications (like spreadsheets or data analysis).
-   **Clean Code**: The script is modular and easy to read.

## 📦 Installation & Setup

1.  **Clone the repository:**
    ```bash
    git clone https://github.com/YourUsername/quote-scraper.git
    cd quote-scraper
    ```

2.  **Create a virtual environment (recommended):**
    ```bash
    python -m venv venv
    source venv/bin/activate  # On Windows, use `venv\Scripts\activate`
    ```

3.  **Install the required libraries:**
    ```bash
    pip install -r requirements.txt
    ```

## 🚀 How to Run

Simply execute the Python script from your terminal:

```bash
python quote_scraper.py
```

The script will print a confirmation message and generate a `quotes.csv` file in the same directory.

### Example Output (`quotes.csv`)

| text                                                                    | author        | tags                                    |
| ----------------------------------------------------------------------- | ------------- | --------------------------------------- |
| “The world as we have created it is a process of our thinking...”         | Albert Einstein | change, deep-thoughts, thinking, world  |
| “It is our choices, Harry, that show what we truly are, far more...”      | J.K. Rowling  | abilities, choices                      |
| “There are only two ways to live your life. One is as though nothing...” | Albert Einstein | inspirational, life, live, miracle, miracles |
| ...                                                                     | ...           | ...                                     |

## ⚖️ Disclaimer

This script is for educational purposes only. Always be respectful of website's `robots.txt` and terms of service when scraping. `quotes.toscrape.com` is a website specifically designed for scraping practice.
