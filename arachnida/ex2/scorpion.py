import argparse
from PIL import Image
from PIL.ExifTags import TAGS
from urllib.parse import urljoin, urlparse

def parse():

    parser = argparse.ArgumentParser(prog='scorpion')

    parser.add_argument('file', nargs='+')
    parser.add_argument('-d', action)

    args = parser.parse_args()

    return args

def metadata(file):

    image = Image.open(file)

    exifdata = image.getexif()
    for tagid in exifdata:
        tagname = TAGS.get(tagid, tagid)
        value = exifdata.get(tagid)
        print(f"{tagname:25}: {value}")

def valid_extension(url):

    res = urlparse(url)
    lower = res.path.lower()
    is_valid = lower.endswith((".jpg", ".jpeg", ".png", ".gif", ".bmp"))

    return is_valid

def main():

    args = parse()



if __name__ == "__main__":
    main()