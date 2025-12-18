from bs4 import BeautifulSoup
from urllib.request import urlopen
import re
from Models.ListEntry import ListEntry

class ListScrapper:
    def __init__(self, url, skipQuestionMarked):
        self.url = url
        self.skipQuestionMarked = skipQuestionMarked
        self.listEntries = []

    def scrap(self):
        page = urlopen(self.url)
        html = page.read().decode("utf-8")
        soup = BeautifulSoup(html, "html.parser")
        
        tbody = soup.findAll('table')[0].findAll('tr')
        
        for row in tbody:
            entry = self.scrapRow(row)

            if entry is not None:
                self.listEntries.append(entry)

        return self.listEntries
    
    def scrapRow(self, row):
        cols = row.findAll('td')
        print(cols)
        # TODO
        return None