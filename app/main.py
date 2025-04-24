import csv
import io
import sys
from typing import List
from dataclasses import dataclass, fields, astuple
import requests
from bs4 import BeautifulSoup, Tag
import logging


BASE_URL = r"https://quotes.toscrape.com/"

HEADERS = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)',
    'Accept-Language': 'uk-UA,uk;q=0.9',
    'Accept': 'text/html,application/xhtml+xml,application/xml;' +
    'q=0.9,image/webp,*/*;q=0.8',
    'Connection': 'keep-alive'}


@dataclass
class Quotes:
    text: str
    author: str
    tags: list[str]
    href: str


@dataclass
class Authors:
    name: str
    data_born: str
    born_location: str
    description: str


QUOTES_FIELDS = [field.name for field in fields(Quotes)]
AUTHOR_FIELDS = [field.name for field in fields(Authors)]

logging.basicConfig(
    level=logging.INFO,
    format="[%(levelname)8s]: %(message)s",
    encoding='utf-8',
    handlers=[
        logging.StreamHandler(
            io.TextIOWrapper(
                sys.stdout.buffer,
                encoding='utf-8')),
        logging.FileHandler("parser.log")])


def get_soup(url: str) -> BeautifulSoup:
    try:
        response = requests.get(url, headers=HEADERS)
        response.raise_for_status()
        return BeautifulSoup(response.text, "html.parser")
    except requests.RequestException as e:
        print(f"Помилка для {url}: {e}")
        return BeautifulSoup("", "html.parser")


def get_quote(quote: Tag) -> Quotes:
    return Quotes(
        text=quote.select_one(".text").text,
        author=quote.select_one(".author").text,
        tags=[tag.text for tag in quote.find_all("a", class_="tag")],
        href=quote.select_one('a[href*="/author/"]').get("href") + "/"
    )


def parsing_quotes(url: str) -> List[Quotes]:
    is_next, page, quotes = True, 1, []
    while is_next:
        logging.info(f"Parsing quotes page #{page}")
        url_page = url + 'page/' + str(page) + '/'
        soup = get_soup(url_page)
        quotes_tag = soup.select(".quote")
        quotes.extend([get_quote(quote) for quote in quotes_tag])
        is_next = soup.find("li", class_="next")
        page += 1
    return quotes


def parsing_biography(quotes: List[Quotes]) -> List[Authors]:
    unique_author, authors_info = [], []
    for quote in quotes:
        if quote.author not in unique_author:
            unique_author.append(quote.author)
            url = BASE_URL + quote.href
            soup = get_soup(url)
            author = Authors(
                name=quote.author,
                data_born=soup.select_one(".author-born-date").text,
                born_location=soup.select_one(".author-born-location").
                text.replace('in ', ''),
                description=soup.select_one(".author-description").
                get_text(strip=True)
            )
            logging.info(f"Parsing page about: {quote.author}")
            authors_info.append(author)
    return authors_info


def write_to_csv(items: list, file_name: str, title_row: list) -> None:
    with open(f"{file_name}.csv", "w", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(title_row)
        writer.writerows([astuple(item) for item in items])


def main() -> None:
    quotes = parsing_quotes(BASE_URL)
    authors = parsing_biography(quotes)
    write_to_csv(quotes, "quotes", QUOTES_FIELDS)
    write_to_csv(authors, "authors", AUTHOR_FIELDS)


if __name__ == "__main__":
    main()
