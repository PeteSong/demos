from urllib.error import HTTPError, URLError
from urllib.request import urlopen

from bs4 import BeautifulSoup


def demo01():
    try:
        html = urlopen("http://www.pythonscraping.com/pages/page1.html")
    except HTTPError as e:
        print(e)
    except URLError:
        print("The server could not be found!")
    else:
        print("It Worked!")
        print(html.read())
        print()


def demo02():
    try:
        html = urlopen("http://www.pythonscraping.com/pages/page1.html")
    except HTTPError as e:
        print(e)
    except URLError:
        print("The server could not be found!")
    else:
        print("It Worked!")
        bs = BeautifulSoup(html, "html.parser")
        print(bs.h1)
        print()


def main():
    demo01()

    demo02()


if __name__ == "__main__":
    main()
