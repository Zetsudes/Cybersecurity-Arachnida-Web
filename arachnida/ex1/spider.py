import requests
import argparse
import os
from bs4 import BeautifulSoup
from urllib.parse import urljoin, urlparse, urldefrag

def parse():

    parser = argparse.ArgumentParser(prog='spider')

    parser.add_argument('url')
    parser.add_argument('-r', action='store_true')
    parser.add_argument('-l', type=int)
    parser.add_argument('-p', default='./data/')

    args = parser.parse_args()

    if args.r and args.l is None:
        args.l = 5
    if args.l == 0:
        parser.error('-l must be greater than 0.')
    if args.l is not None and not args.r:
        parser.error('-l cannot be used without -r.')

    return args

def valid_extension(url):

    res = urlparse(url)
    lower = res.path.lower()
    is_valid = lower.endswith((".jpg", ".jpeg", ".png", ".gif", ".bmp"))

    return is_valid

def rename_file(folder, filename):

    path = os.path.join(folder, filename)
    root, ext = os.path.splitext(filename)

    i = 1
    while os.path.exists(path):
        filename = f"{root} ({i}){ext}"
        path = os.path.join(folder, filename)
        i += 1

    return path

def download_img(url, folder):
    
    os.makedirs(folder, exist_ok=True)
    res = urlparse(url)
    filename = os.path.basename(res.path)
    
    path = rename_file(folder, filename)

    try:
        response = requests.get(url, timeout=5)
        response.raise_for_status()
    except requests.exceptions.RequestException:
        print("failed to fetch : ",url, ":(")
        return
    
    with open(path, "wb") as image:
        image.write(response.content)

def fetch(url):
    try:
        response = requests.get(url, timeout=5)
        response.raise_for_status()
    except requests.exceptions.RequestException:
        print("failed to fetch : ",url, ":(")
        return None

    soup = BeautifulSoup(response.content, "html.parser")
    return soup

def extract_imgs(url, soup):

    src_list = []
    for img in soup.find_all("img"):
        src = img.get("src")
        if src is None:
            continue
        path = urljoin(url, src)
        if valid_extension(path):
            src_list.append(path)
        else:
            continue

    return src_list

def extract_links(url, soup):

    link_list = []
    for link in soup.find_all("a"):
        href = link.get("href")
        if href is None:
            continue
        path = urljoin(url, href)
        link_list.append(path)

    return link_list

def crawl(url, depth, visited, folder, domain, downloaded):

    visited.add(url)
    soup = fetch(url)

    if soup is None:
        return

    img_list = extract_imgs(url, soup)
    for img_url in img_list:
        if img_url in downloaded:
            continue
        download_img(img_url, folder)
        downloaded.add(img_url)

    if depth == 0:
        return
    links = extract_links(url, soup)

    for link in links:
        new_link = urldefrag(link)
        if new_link.url in visited:
            continue
        parsed = urlparse(new_link.url)
        netloc = parsed.netloc
        if netloc != domain:
            continue 
        crawl(new_link.url, depth - 1 , visited, folder, domain, downloaded)


def main():

    args = parse()

    parsed = urlparse(args.url)
    domain = parsed.netloc

    if not args.r:
        args.l = 0
    crawl(args.url, args.l, set(), args.p, domain, set())


if __name__ == "__main__":
    main()