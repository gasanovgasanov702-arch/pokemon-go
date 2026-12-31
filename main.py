import telebot
from random import randint
from config import token
from logic import Pokemon, Wizard, Fighter

bot = telebot.TeleBot(token)


@bot.message_handler(commands=['go'])
def go(message):
    username = message.from_user.username
    if username is None:
        bot.reply_to(message, "Сначала задай имя пользователя в Telegram")
        return

    if username not in Pokemon.pokemons:
        chance = randint(1, 10)
        if chance <= 6:
            pokemon = Pokemon(username)
        elif chance <= 8:
            pokemon = Wizard(username)
        else:
            pokemon = Fighter(username)

        bot.send_message(message.chat.id, pokemon.info())
        bot.send_photo(message.chat.id, pokemon.show_img())
        bot.send_message(message.chat.id, f"Рост: {pokemon.height}, Вес: {pokemon.weight}")
    else:
        bot.reply_to(message, "Ты уже создал себе покемона")


@bot.message_handler(commands=['attack'])
def attack_pok(message):
    if not message.reply_to_message:
        bot.send_message(message.chat.id, "Чтобы атаковать, нужно ответить на сообщение команды /attack игрока")
        return

    attacker_name = message.from_user.username
    enemy_name = message.reply_to_message.from_user.username

    if attacker_name in Pokemon.pokemons and enemy_name in Pokemon.pokemons:
        if attacker_name == enemy_name:
            bot.send_message(message.chat.id, "Нельзя атаковать себя")
            return

        pok = Pokemon.pokemons[attacker_name]
        enemy = Pokemon.pokemons[enemy_name]
        res = pok.attack(enemy)
        bot.send_message(message.chat.id, res)
    else:
        bot.send_message(message.chat.id, "Сражаться можно только с покемонами")


@bot.message_handler(commands=['heal'])
def heal_pok(message):
    username = message.from_user.username
    if username not in Pokemon.pokemons:
        bot.send_message(message.chat.id, "Сначала создай покемона командой /go")
        return

    bot.send_message(message.chat.id, Pokemon.pokemons[username].heal())

@bot.message_handler(commands=['info'])
def info_pokemon(message):
    first = message.from_user.username
    if first in Pokemon.pokemons.keys():
        pok = Pokemon.pokemons[first]
        bot.send_message(message.chat.id, pok.info())
    else:
        bot.send_message(message.chat.id, "Сначала создай покемона командой /go")


bot.infinity_polling(none_stop=True)
