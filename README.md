# 📰 Web Scraper for News Headlines

## 📌 Project Overview

 where the objective is to build a **web scraper** that extracts top news headlines from a public news website using Python.

The script uses:

* `requests` → to send HTTP requests and fetch webpage HTML
* `BeautifulSoup` → to parse HTML and extract `<h2>` headline tags

The final output is saved into a file named **`headlines.txt`**.

---

## 🚀 Features

* Scrapes latest headlines from a news website (default: BBC News)
* Extracts all `<h2>` headline tags
* Saves cleaned text headlines into a `.txt` file
* Uses a User-Agent header to avoid blocking

---

## 📂 Project Structure

```
📁 Web-Scraper-Task
│── scraper.py
│── headlines.txt
│── README.md
```

---

## 🛠 Technologies Used

* Python 3
* requests
* BeautifulSoup (bs4)

Install dependencies:

```
pip install requests beautifulsoup4
```

---

##  How the Script Works

1. Send a GET request to the news website
2. Parse the page HTML using BeautifulSoup
3. Search for all `<h2>` elements
4. Extract text and clean it
5. Save the results to `headlines.txt`

---

## 🖥 Running the Script

Run the script using:

```
python scraper.py
```

A new file **headlines.txt** will be created containing all extracted headlines.

---

## 📄 Output Example (`headlines.txt`)

```
Breaking News: Market rises
New technology trends emerge
Weather updates across the country
...
```

