import json
from pathlib import Path
from TibiaFandomScrapper import TibiaFandomScrapper

inputFilePath = 'in.txt'
if not Path(inputFilePath).is_file():
    print(f'Unable to find file with URLs to scrap. Create `{inputFilePath}`')
    quit()

urls = []
with open(inputFilePath) as f:
    lines = f.readlines()
    for line in lines:
        urls.append(line.replace('\n', ''))

creatures = []
for url in urls:
    tibiaFandomScrapper = TibiaFandomScrapper()
    creature = tibiaFandomScrapper.scrap(url)
    creatures.append(creature)

json_string = json.dumps(
    [ob.__dict__ for ob in creatures], 
    sort_keys=True, 
    indent=4
)
with open("out.json", "w") as file:
    file.write(json_string)
