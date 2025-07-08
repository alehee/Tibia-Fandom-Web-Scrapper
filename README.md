# Tibia Fandom Web Scrapper

## Description
Simple web scrapper fetching data about creatures from **Tibia** -> the MMO game from [Tibia Wiki](https://tibia.fandom.com).

Reading basic bestiary information about inputed creatures by it's URL.

## Used technology
* Python3

## Dependencies
* [beautifulsoup4](https://pypi.org/project/beautifulsoup4/)

## Example

Input URLs of creatures to scrap, e.g:
```
https://tibia.fandom.com/wiki/Acid_Blob
https://tibia.fandom.com/wiki/Badger
https://tibia.fandom.com/wiki/Chicken
```

App will scrap data about these monsters and save output to json file:
```

```

## How To Use

1. Clone `main` branch of the project on your device
2. Install required dependencies (check [dependencies](#dependencies))
3. Create `in.txt` file in project directory
4. Place creatures URLs to scrap in the `in.txt` file (check [example](#example))
5. Run `py Main.py`
6. Check your output in `out.json` file

## Changelog

* **1.0**
  * scrapping data about Creatures:
    * name
    * experience
    * health
    * class
    * classification
    * charm points
    * resistances
    * version
