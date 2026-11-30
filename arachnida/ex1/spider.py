import requests
import argparse
from bs4 import BeautifulSoup

parser = argparse.ArgumentParser(prog='spider')
parser.add_argument('url')
parser.add_argument('-r', action='store_false')
parser.add_argument('-l', type=int, default=5)
parser.add_argument('-p', default='./data')
parser.print_help()


# url = "https://www.python.org"

# response = requests.get(url)
# soup = BeautifulSoup(response.text, "html.parser")
# for img in soup.find_all("img"):
#     print(img.get("src"))