import requests
from dotenv import load_dotenv
import os 
import logging 



load_dotenv()
BASE_URL = os.getenv("URL")
if not BASE_URL:
    raise ValueError("URL is not set in .env")


logger = logging.getLogger(__name__)

# Note: If we fetch many books, the API may block too many requests.
# Then we can fetch in small pages and add a short delay (time.sleep)
# between requests, or retry when the API returns status 429.

def fetch_books(query, limit, timeout = 10):
    params = {
        "q" : query,
        "limit" : limit,
        "fields" : "title,author_name,first_publish_year",

    }
    try : 
        response = requests.get(BASE_URL, params=params, timeout=timeout)

        response.raise_for_status()

        data = response.json()
        logger.info("Books fetched successfully")
        
    except requests.exceptions.Timeout:
        logger.warning("API request timed out after %s seconds", timeout)
        return []
    except requests.exceptions.HTTPError:
        logger.exception("An HTTP error occurred while fetching books")
        return[]
    except requests.exceptions.RequestException:
        logger.exception("Request failed while fetching books")
        return[]

    books = []
    for book in data.get("docs", []):

        title = book.get("title", "Unknown")
        authors = ", ".join(book.get("author_name", ["Unknown"]))
        publication_year = book.get("first_publish_year")
        books.append((title,authors,publication_year))

    logger.info("Retrieved %d books", len(books))
    
    return books

    
