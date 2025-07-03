import json

class Creature:
    def __init__(
        self,
        name=None,
        experience=None, 
        health=None,
        creatureClass=None,
        creatureClassification=None,
        charmPoints=None,
        resistances=None,
        color=None,
        version=None,
        image=None
    ):
        self.name = name
        self.experience = experience
        self.health = health
        self.creatureClass = creatureClass
        self.creatureClassification = creatureClassification
        self.charmPoints = charmPoints
        self.resistances = resistances
        self.color = color
        self.version = version
        self.image = image
    
    def __str__(self):
        return f'Name: {self.name}, Experience: {self.experience}, Health: {self.health}, Class: {self.creatureClass}, Classification: {self.creatureClassification}, Charm Points: {self.charmPoints}, Resistances: {self.resistances}, Color: {self.color}, Version: {self.version}, Image: {self.image}'
    
    def toJSON(self):
        return json.dumps(
            self,
            default=lambda o: o.__dict__, 
            sort_keys=True,
            indent=4
        )
    
    def toSheetString(self):
        return f'{self.name};{self.experience};{self.health};{self.creatureClass};{self.creatureClassification};{self.charmPoints};{self.resistances};{self.color};{self.version};{self.image}'
    
    def addName(self, name):
        self.name = name

    def addExperience(self, experience):
        self.experience = experience
    
    def addHealth(self, health):
        self.health = health

    def addCreatureClass(self, creatureClass):
        self.creatureClass = creatureClass

    def addCreatureClassification(self, creatureClassification):
        self.creatureClassification = creatureClassification

    def addCharmPoints(self, charmPoints):
        self.charmPoints = charmPoints

    def addResistances(self, resistances):
        self.resistances = resistances

    def addColor(self, color):
        self.color = color

    def addVersion(self, version):
        self.version = version

    def addImage(self, image):
        self.image = image