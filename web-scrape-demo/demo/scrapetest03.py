import httpx
from bs4 import BeautifulSoup


def emo01():
    url = "http://www.pythonscraping.com/pages/warandpeace.html"
    # https://www.python-httpx.org/quickstart/
    html = httpx.get(url)

    bs = BeautifulSoup(html.text, "html.parser")
    print(bs.h1)
    print()

    name_list = bs.find_all("span", {"class": "green"})
    for name in name_list:
        print(name.get_text())

    print()


def main():
    emo01()


if __name__ == "__main__":
    main()
