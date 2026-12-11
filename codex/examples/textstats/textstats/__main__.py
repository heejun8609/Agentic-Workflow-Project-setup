import sys
from . import count_words, count_lines, top_words

def main(argv):
    text = open(argv[1], encoding="utf-8").read()
    print(count_words(text), count_lines(text), top_words(text))

if __name__ == "__main__":
    main(sys.argv)
