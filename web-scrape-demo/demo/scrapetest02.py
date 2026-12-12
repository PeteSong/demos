import csv
import re
from pathlib import Path
from urllib.parse import urlparse

import requests
from bs4 import BeautifulSoup


def demo01():
    url = "http://www.pythonscraping.com/pages/warandpeace.html"
    html = requests.get(url)

    bs = BeautifulSoup(html.text, "html.parser")
    print(bs.h1)
    print()

    name_list = bs.find_all("span", {"class": "green"})
    for name in name_list:
        print(name.get_text())
    print()

    princes = bs.find_all(string="the prince")
    print(princes)
    print()


def demo02():
    url = "http://www.pythonscraping.com/pages/page3.html"
    html = requests.get(url)
    bs = BeautifulSoup(html.text, "html.parser")

    print("children ...")
    for child in bs.find("table", {"id": "giftList"}).children:
        print(child)
    print()

    print("siblings ...")
    for sibling in bs.find("table", {"id": "giftList"}).tr.next_siblings:
        print(sibling)
    print()

    print("images ...")
    for image in bs.find_all("img", {"src": re.compile(r"../img/gifts/img.*.jpg")}):
        print(image.attrs["src"])
    print()


def demo03():
    source_url = "https://en.wikipedia.org/wiki/Eric_Idle"
    target_url = "https://en.wikipedia.org/wiki/Kevin_Bacon"

    html = requests.get(source_url)
    bs = BeautifulSoup(html.text, "html.parser")
    print("links ...")
    links = bs.find_all("a")
    print(f"{len(links)=}")
    for link in links:
        print(link.attrs.get("href", ""))
    print()
    print("." * 10)

    # r"^/wiki/.*:.*$"
    #   以 `/wiki/` 开头， 包含 `:` 的字符串
    # r"^/wiki/(?!.*:).*$"
    #   以 `/wiki/` 开头， 不包含 `:` 的字符串
    wiki_link_pattern = re.compile(r"^/wiki/(?!.*:).*$")
    links = bs.find("div", {"id": "bodyContent"}).find_all("a", href=wiki_link_pattern)
    print(f"{len(links)=}")
    for link in links:
        print(link.attrs.get("href", ""))
    print()


def get_beautiful_soup(url):
    html = requests.get(url)
    return BeautifulSoup(html.text, "html.parser")


def get_wiki_internal_links(internal_wiki_url):
    url = f"https://en.wikipedia.org{internal_wiki_url}"
    bs = get_beautiful_soup(url)
    internal_wiki_url_pattern = re.compile(r"^/wiki/(?!.*:).*$")
    links = bs.find("div", {"id": "bodyContent"}).find_all("a", href=internal_wiki_url_pattern)
    return links


def get_links(bs, url):
    parsed_url = urlparse(url)
    base_url = f"{parsed_url.scheme}://{parsed_url.netloc}"
    internal_links = set()
    external_links = set()

    for link in bs.find_all("a"):
        if (href := link.attrs.get("href")) is None:
            continue
        t = urlparse(href)
        if t.netloc == "":
            internal_links.add(f"{base_url}/{href.strip('/')}")
        elif t.netloc == parsed_url.netloc:
            internal_links.add(href)
        else:
            external_links.add(href)

    return internal_links, external_links


def download_files(bs, url):
    parsed_url = urlparse(url)
    base_url = f"{parsed_url.scheme}://{parsed_url.netloc}"
    src_links = set()

    for download_file in bs.find_all(src=True):
        if (src_link := download_file.attrs.get("src")) is None:
            continue
        t = urlparse(src_link)
        if t.netloc == "":
            src_links.add(f"{base_url}/{src_link.strip('/')}")
        else:
            src_links.add(src_link)

    for src_link in src_links:
        r = requests.get(src_link)
        download_loc = Path("/tmp")
        destination_dir = download_loc / parsed_url.netloc
        destination_dir.mkdir(parents=True, exist_ok=True)
        destination_file = destination_dir / Path(urlparse(src_link).path).name
        with open(destination_file, "wb") as f:
            f.write(r.content)
            print(f"{src_link} --> {destination_file}")


def save_wiki_table_to_csv(bs, url):
    parsed_url = urlparse(url)
    table = bs.find("table", {"class": "wikitable"})
    rows = table.find_all("tr")
    destination_dir = Path("/tmp") / parsed_url.netloc
    destination_dir.mkdir(parents=True, exist_ok=True)
    destination_file = destination_dir / (Path(urlparse(url).path).name + ".csv")
    print(f"Fetching table from: {url}, to {destination_file} ...")
    with open(destination_file, "w") as f:
        csv_writer = csv.writer(f)
        for row in rows:
            csv_row = []
            for cell in row.find_all(["td", "th"]):
                csv_row.append(cell.get_text().strip())
            csv_writer.writerow(csv_row)


def main():
    # demo01()
    # demo02()
    # demo03()

    # url = "https://pythonscraping.com/"
    # bs = get_beautiful_soup(url)
    # download_files(bs, url)

    url = "https://en.wikipedia.org/wiki/Comparison_of_text_editors"
    bs = get_beautiful_soup(url)
    save_wiki_table_to_csv(bs, url)


if __name__ == "__main__":
    main()
