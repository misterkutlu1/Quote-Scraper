import requests
from bs4 import BeautifulSoup
import csv

def scrape_quotes(url):
    """
    Scrapes quotes, authors, and tags from quotes.toscrape.com.
    
    :param url: The URL of the page to scrape.
    :return: A list of dictionaries, where each dictionary represents a quote.
    """
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()  # Raise an exception for bad status codes (4xx or 5xx)
    except requests.exceptions.RequestException as e:
        print(f"Error fetching the URL: {e}")
        return []

    soup = BeautifulSoup(response.content, 'html.parser')
    
    quotes_data = []
    quote_elements = soup.find_all('div', class_='quote')
    
    if not quote_elements:
        print("No quotes found on the page. The website structure might have changed.")
        return []

    for quote_element in quote_elements:
        text = quote_element.find('span', class_='text').get_text(strip=True)
        author = quote_element.find('small', class_='author').get_text(strip=True)
        tags = [tag.get_text(strip=True) for tag in quote_element.find_all('a', class_='tag')]
        
        quotes_data.append({
            'text': text,
            'author': author,
            'tags': ', '.join(tags) # Join tags into a single string
        })
        
    return quotes_data

def save_to_csv(quotes, filename="quotes.csv"):
    """
    Saves a list of quote dictionaries to a CSV file.

    :param quotes: A list of quote dictionaries.
    :param filename: The name of the output CSV file.
    """
    if not quotes:
        print("No quotes to save.")
        return

    # Define the headers for the CSV file
    headers = ['text', 'author', 'tags']
    
    try:
        with open(filename, 'w', newline='', encoding='utf-8') as csvfile:
            writer = csv.DictWriter(csvfile, fieldnames=headers)
            writer.writeheader()
            writer.writerows(quotes)
        print(f"✅ Successfully saved {len(quotes)} quotes to {filename}")
    except IOError as e:
        print(f"Error writing to file {filename}: {e}")

if __name__ == "__main__":
    target_url = "http://quotes.toscrape.com"
    print(f"Scraping quotes from {target_url}...")
    
    all_quotes = scrape_quotes(target_url)
    
    save_to_csv(all_quotes)
