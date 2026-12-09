class HealthPotion:

    def __init__(self, health_points):
        self._health_points = health_points

    @property
    def health_points(self):
        return self._health_points

    @health_points.setter
    def health_points(self, value):
        if value < 0:
            raise ValueError("Health points cannot be negative.")
        self._health_points = value

    def use(self):
        return print(f'You regained {self._health_points} health points!')

    def apply_item(self):
        return self.use()

class ManaPotion:

    def __init__(self, mana_points):
        self._mana_points = mana_points

    @property
    def mana_points(self):
        return self._mana_points

    @mana_points.setter
    def mana_points(self, value):
        if value < 0:
            raise ValueError("Mana points cannot be negative.")
        self._mana_points = value

    def use(self):
        return print(f'You regained {self._mana_points} mana points!')

    def apply_item(self):
        return self.use()

class SpeedBoost:

    def __init__(self, speed_increase):
        self._speed_increase = speed_increase

    @property
    def speed_increase(self):
        return self._speed_increase

    @speed_increase.setter
    def speed_increase(self, value):
        if value < 0:
            raise ValueError("Speed increase cannot be negative.")
        self._speed_increase = value

    def use(self):
        return print(f'Your speed increased by {self._speed_increase} for 10 seconds!')

    def apply_item(self):
        return self.use()

HealthPotion1 = HealthPotion(50)
manaPotion1 = ManaPotion(30)
speedBoost1 = SpeedBoost(20)

HealthPotion1.apply_item()
manaPotion1.apply_item()   
speedBoost1.apply_item()