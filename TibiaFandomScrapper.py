from bs4 import BeautifulSoup
from urllib.request import urlopen
import re
from Models.Creature import Creature

class TibiaFandomScrapper:
    def __init__(self):
        self.creature = Creature()

    def scrap(self, url):
        page = urlopen(url)
        html = page.read().decode("utf-8")
        soup = BeautifulSoup(html, "html.parser")
        self.scrapName(soup)
        self.scrapExperience(soup)
        self.scrapHealth(soup)
        self.scrapCreatureClass(soup)
        self.scrapCreatureClassification(soup)
        self.scrapCharmPoints(soup)
        self.scrapResistances(soup)
        self.scrapVersion(soup)
        return self.creature
    
    def scrapCreaturePropertyTable(self, soup, propertyName):
        parent = soup.find(string=propertyName).parent.parent
        value = parent.find('div').get_text().replace(',','')
        return value

    def scrapName(self, soup):
        parent = soup.find('span', 'mw-page-title-main')
        value = parent.get_text()
        print('Name: ' + value)
        self.creature.addName(value)

    def scrapExperience(self, soup):
        value = int(self.scrapCreaturePropertyTable(soup, 'Experience'))
        print('Experience: ' + str(value))
        self.creature.addExperience(value)

    def scrapHealth(self, soup):
        value = int(self.scrapCreaturePropertyTable(soup, 'Health'))
        print('Health: ' + str(value))
        self.creature.addHealth(value)

    def scrapCreatureClass(self, soup):
        value = self.scrapCreaturePropertyTable(soup, 'Class')
        print('Class: ' + value)
        self.creature.addCreatureClass(value)

    def scrapCreatureClassification(self, soup):
        value = self.scrapCreaturePropertyTable(soup, 'Classification')
        print('Classification: ' + value)
        self.creature.addCreatureClassification(value)

    def scrapCharmPoints(self, soup):
        value = int(self.scrapCreaturePropertyTable(soup, 'Charm Points'))
        print('Charm Points: ' + str(value))
        self.creature.addCharmPoints(value)

    def scrapResistances(self, soup):
        parent = soup.find('span', id='Damage_Taken_From_Elements').parent.parent
        
        resistances = {}
        rows = parent.get_text().split('\n')
        pattern = r'^(\w+)\s+(\d+)%\??$'
        for row in rows:
            match = re.match(pattern, row)
            if match:
                element, percent = match.groups()
                percent = -int(percent) + 100
                if percent != 0:
                    resistances[element] = percent
        
        if resistances == {}:
            resistances = None

        print('Resistences: ' + str(resistances))
        self.creature.addResistances(resistances)

    def scrapVersion(self, soup):
        value = self.scrapCreaturePropertyTable(soup, 'Version')

        strFlag = 0
        for i in range(0, len(value)):
            c = value[i]
            if c != '.' and not c.isdigit():
                strFlag = i
                break
        if strFlag > 0:
            value = value[0:strFlag]

        print('Version: ' + value)
        self.creature.addVersion(value)