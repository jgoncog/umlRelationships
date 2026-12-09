class Warrior:

    def __init__(self, name):
        self._name = name

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value):
        self._name = value

    def special_move(self):
        return print(f"{self._name} swings a might sword!")

class Mage:

    def __init__(self, name):
        self._name = name

    @property
    def name(self):
        return self._name
    @name.setter
    def name(self, value):
        self._name = value

    def special_move(self):
        return print(f"{self._name} casts a powerful spell!")

class Archer:

    def __init__(self, name):
        self._name = name


    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value):
        self._name = value

    def special_move(self):
        return print(f"{self._name} shoots a precise of arrow!")

Warrior1 = Warrior("Warrior")
Mage1 = Mage("Mage")
Archer1 = Archer("Archer")

Warrior1.special_move()
Mage1.special_move()
Archer1.special_move()