import requests
from bs4 import BeautifulSoup

COMMON_REVIEW_SELECTORS = [
    '[itemprop="review"]',
    '[data-review]',
    '.review',
    '.review-text',
    '.review-body',
    '.testimonial',
    '.comment',
    '.rating',
    '.feedback'
]


def normalize_url(url):
    url = url.strip()
    if not url.lower().startswith(("http://", "https://")):
        url = "http://" + url
    return url


def fetch_url(url, headers):
    try:
        return requests.get(url, headers=headers, timeout=15)
    except Exception as e:
        print("Scraping error:", e)
        return None


def extract_reviews_from_selectors(soup):
    reviews = []
    seen = set()

    for selector in COMMON_REVIEW_SELECTORS:
        for element in soup.select(selector):
            text = element.get_text(separator=' ', strip=True)
            if len(text) < 40:
                continue
            if text in seen:
                continue
            seen.add(text)
            reviews.append({
                'review': text,
                'rating': 'N/A'
            })

    return reviews


def extract_reviews_fallback(soup):
    text = soup.get_text(separator='\n')
    lines = [line.strip() for line in text.split('\n') if len(line.strip()) > 40]
    unique_lines = []
    seen = set()

    for line in lines:
        if line in seen:
            continue
        seen.add(line)
        unique_lines.append({
            'review': line,
            'rating': 'N/A'
        })

    return unique_lines


def get_reviews(url):
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'
    }

    url = normalize_url(url)
    response = fetch_url(url, headers)

    if response is None:
        return []

    if response.status_code == 404 and not url.endswith('/'):
        url = url + '/'
        response = fetch_url(url, headers)

    print('Status Code:', response.status_code)

    if response.status_code != 200:
        print('Unable to fetch page. Please verify the product URL.')
        return []

    soup = BeautifulSoup(response.text, 'html.parser')

    reviews = extract_reviews_from_selectors(soup)

    if not reviews:
        reviews = extract_reviews_fallback(soup)

    return reviews[:10]
