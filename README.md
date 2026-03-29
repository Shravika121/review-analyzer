# 🛍️ Product Review Analyzer using LLM

## 📌 Overview

This project is a Python-based application that scrapes product-related textual data from a given URL, preprocesses it, and uses a Large Language Model (LLM) to generate sentiment analysis and summaries.

The system demonstrates integration of:

* Web Scraping
* Data Preprocessing
* LLM API (OpenAI)
* Structured Data Storage

---

## 🚀 Features

* Scrapes product page content from a given URL
* Cleans and preprocesses extracted text
* Handles long text using chunking
* Uses LLM to generate:

  * Sentiment (Positive/Negative)
  * Summary
* Stores results in CSV format
* Includes error handling for API and network issues

---

## 🛠️ Technologies Used

* Python
* BeautifulSoup (Web Scraping)
* Requests
* Pandas
* OpenAI API
* dotenv

---

## 📥 Installation

1. Clone the repository:

```bash
git clone https://github.com/your-username/review-analyzer.git
cd review-analyzer
```

2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Create a `.env` file:

```env
OPENAI_API_KEY=your_api_key_here
```

---

## ▶️ How to Run

```bash
python main.py
```

Enter a product URL when prompted.

---

## 🌐 Example Test URL

```
https://webscraper.io/test-sites/e-commerce/static/product/571
```

---

## 📊 Output

The processed data is stored in:

```
output/reviews.csv
```

It contains:

* Original Text
* Rating (if available)
* LLM-generated Summary & Sentiment

---

## ⚠️ Challenges Faced

* Many e-commerce websites use dynamic content loading and anti-scraping techniques.
* To ensure robustness, a fallback mechanism was implemented to extract general textual content when structured reviews are unavailable.

---

## 🔮 Future Improvements

* Support for dynamic websites using Selenium
* Advanced sentiment classification using ML models
* Web interface using Flask/Streamlit
* Pagination support for multiple review pages

---


## 👩‍💻 Author

Sharvika Rajyahan
