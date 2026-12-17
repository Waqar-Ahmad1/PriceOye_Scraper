# PriceOye Pakistan – Mobile Phones Scraper

A Python-based web scraping project built with Scrapy to extract mobile phone product information from PriceOye Pakistan.

## Features

- Extracts mobile phone names and brands.
- Collects product prices.
- Scrapes available color variants.
- Extracts storage and RAM configurations.
- Collects retail and expected prices.
- Extracts customer ratings and total reviews.
- Collects product stock status and quantity.
- Extracts individual product URLs.

## Technologies Used

- Python
- Scrapy
- CSS Selectors

## Dataset Information

- **Total Records:** 529
- **Total Attributes:** 12
- **Source:** PriceOye Pakistan
- **Data Format:** CSV / Structured Data

## Extracted Fields

| Field | Description |
|---|---|
| `product_name` | Mobile phone name |
| `brand` | Product brand |
| `price` | Current product price (PKR) |
| `colors` | Available color variants |
| `storage` | Storage and RAM configurations |
| `retail_price` | Retail price |
| `expected_price` | Expected price |
| `rating` | Average customer rating |
| `total_reviews` | Total customer reviews |
| `stock_status` | Product availability status |
| `stock_qty` | Available stock quantity |
| `url` | Product detail page URL |

## Installation

Clone the repository:

```bash
git clone https://github.com/your-username/PriceOye-Scraper.git
```

Navigate to the project directory:

```bash
cd PriceOye-Scraper
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Run the Scraper

Execute the `run.py` file:

```bash
python run.py
```

## Data Source

[PriceOye Pakistan](https://priceoye.pk/mobiles)

## Disclaimer

This project is developed for educational and research purposes. Please respect the source website's terms of service and scraping policies. Product prices, ratings, and stock information may change over time.
