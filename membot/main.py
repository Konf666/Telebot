import telebot
from telebot import types
import random, os
import requests
import ai

bot = telebot.TeleBot("")

def get_duck_image_url():    
    url = 'https://random-d.uk/api/random'
    res = requests.get(url)
    data = res.json()
    return data['url']


@bot.message_handler(commands=['duck'])
def duck(message):
    '''По команде duck вызывает функцию get_duck_image_url и отправляет URL изображения утки'''
    image_url = get_duck_image_url()
    bot.reply_to(message, image_url)

@bot.message_handler(commands=['mem'])
def send_mem(message):
    images = os.listdir('images')
    image = random.choice(images)
    with open(f'images/{image}', 'rb') as f:  
        bot.send_photo(message.chat.id, f)

@bot.message_handler(content_types=['text'])
def send_ai(message):
    bot.send_message(message.chat.id, ai.gpt(message.text))

bot.infinity_polling(skip_pending=True) 