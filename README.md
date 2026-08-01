# Space Launch Scraper

Automatically scrapes SpaceX Falcon 9 and Falcon Heavy launch data from
Wikipedia, cleans it, saves it to a CSV, and emails you the file — once
a day, fully automated.

## Features

- Scrapes date, rocket, site, and payload across multiple tables
- Cleans footnotes, spacing, and special characters from raw text
- Saves to `falcon9_launches.csv`
- Runs daily on a schedule and emails the CSV automatically

## Installation

```bash
git clone <your-repo-url>
cd space-launch-scraper
pip install -r requirements.txt
```

## Email setup (Gmail)

1. Enable 2-Step Verification on your Google account
2. Generate an App Password: https://myaccount.google.com/apppasswords
3. Create a `.env` file:

EMAIL_ADDRESS=youremail@gmail.com
EMAIL_APP_PASSWORD=your16charapppassword

## Usage

```bash
python test.py
```

Runs once immediately, then daily at the time set here:
```python
schedule.every().day.at('19:00').do(scrape_and_save)
```
Press `Ctrl+C` to stop.

## Data source

Scraped from [Wikipedia](https://en.wikipedia.org/wiki/List_of_Falcon_9_and_Falcon_Heavy_launches),
© respective contributors.

## Author 
Reda allah Hasan Zayed


## License
This project is licenced Under the MIT see [LICENSE](LICENSE).