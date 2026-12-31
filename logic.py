from random import randint
import requests


class Pokemon:
    pokemons = {}

    # Инициализация объекта (конструктор)
    def __init__(self, pokemon_trainer):

        self.pokemon_trainer = pokemon_trainer

        self.pokemon_number = randint(1, 1000)
        self.height, self.weight = self.get_height_weight()
        self.img = self.get_img()
        self.name = self.get_name()
        self.hp = 100
        self.damage = 10

        Pokemon.pokemons[pokemon_trainer] = self


    def get_height_weight(self):
        url = f'https://pokeapi.co/api/v2/pokemon/{self.pokemon_number}'
        response = requests.get(url)

        if response.status_code == 200:
            data = response.json()
            return data['height'], data['weight']
        response.raise_for_status()
        raise requests.HTTPError(f"Unexpected response status: {response.status_code}")


    # Метод для получения картинки покемона через API
    def get_img(self):
        url = f'https://pokeapi.co/api/v2/pokemon/{self.pokemon_number}'
        response = requests.get(url)

        if response.status_code == 200:
            data = response.json()
            return (data['sprites']['other']['official-artwork']['front_default'])

        else:
            return "pikachu_default.png"

    # Метод для получения имени покемона через API
    def get_name(self):
        url = f'https://pokeapi.co/api/v2/pokemon/{self.pokemon_number}'
        response = requests.get(url)
        if response.status_code == 200:
            data = response.json()
            return (data['forms'][0]['name'])
        else:
            return "Pikachu"


    # Метод класса для получения информации
    def info(self):
        return f"Имя твоего покемона: {self.name}, здоровье: {self.hp}"

    # Метод класса для получения картинки покемона
    def show_img(self):
        return self.img

    # Восстановление силы покемона
    def heal(self):
        self.hp = 100
        return f"{self.name} восстановил силы! Здоровье: {self.hp}"

    # Атака на другого покемона
    def attack(self, enemy):
        if enemy.hp <= 0:
            return f"{enemy.pokemon_trainer} уже проиграл. Вызови другого соперника."

        enemy.hp -= self.damage
        if enemy.hp < 0:
            enemy.hp = 0

        res = f"{self.pokemon_trainer} атакует {enemy.pokemon_trainer} и наносит {self.damage} урона.\n"
        res += f"Здоровье {enemy.pokemon_trainer}: {enemy.hp}"

        if enemy.hp == 0:
            res += f"\n{self.pokemon_trainer} побеждает! {enemy.pokemon_trainer} проиграл."

        return res


class Wizard(Pokemon):
    def __init__(self, pokemon_trainer):
        super().__init__(pokemon_trainer)
        self.damage = 15

    def info(self):
        return "Волшебник. " + super().info()

    def attack(self, enemy):
        res = super().attack(enemy)
        if enemy.hp <= 0:
            return res
        return res + "\nВолшебник применяет магию!"


class Fighter(Pokemon):
    def __init__(self, pokemon_trainer):
        super().__init__(pokemon_trainer)
        self.damage = 25

    def info(self):
        return "Истребитель. " + super().info()

    def attack(self, enemy):
        res = super().attack(enemy)
        if enemy.hp <= 0:
            return res
        return res + "\nИстребитель бьёт изо всех сил!"
