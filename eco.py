import telebot
import os
import random
bot = telebot.TeleBot('TOKEN')
@bot.message_handler(commands=['start'])
def start_bot(message : telebot.types.Message ):
    text = " хай, Я помогу тебе экономить на заботе ob окружающей среде,напиши:/help для списка команд"
    bot.send_message(message.chat.id , text)

@bot.message_handler(commands=['help'])
def start_bot(message : telebot.types.Message ):
    text_help = " Напиши :  \n /curs для  получения информации \n /mes для получения адресов приемников "
    bot.send_message(message.chat.id , text_help)



@bot.message_handler(commands=['curs'])
def start_bot(message : telebot.types.Message ):
    text_curs = " в Казани картон (макулатура mc-5Б) сдаётся по цене от 5 до 7 рублей за 1 кг \n ПЭТ (полиэтилентерефталат) — прозрачные бутылки: 5 ₽/кг при объёме 20 - 100 кг, 8 ₽/кг — 100 - 500 кг, 10 ₽/кг — от 500 кг. \n ПНД (полиэтилен низкого давления) — канистры, флаконы: 10 ₽/кг при объёме 20 - 100 кг, 15 ₽/кг — 100 - 500 кг, 18 ₽/кг — от 500 кг. \n Чёрный металл: лом 3a — 13 000 rub ./т, лом 5 a — 13 000 rub./т, лом 12a — 13 000 rub./т, лом 16a — 5 000 rub./т, лом 20a — 13 000 rub./т."
    bot.send_message(message.chat.id , text_curs)

@bot.message_handler(commands=['mess'])
def start_bot(message : telebot.types.Message ):
     text_mes = " Пункт приёма макулатуры, картона и пластиковых труб — улица Литвинова, 70. \n Пункт приёма бумаги и картона — улица Гудованцева, 15a/1. \n «Быстроф». Адрес: Алебастровая ул., 1Б. \n «Экотек». Адреса: ул. Декабристов, 106Б; ул. Короленко, 63; ул. Липатова, 4, корп. 1. \n «Тимер Тау». Пункт приёма лома, принимает чёрный и цветной лом, есть демонтаж и самовывоз. Адрес: улица Михаила Миля, 61, ст. 1"
     bot.send_message(message.chat.id , text_mes)

@bot.message_handler(commands=['mes'])
def start_bot(message : telebot.types.Message ):
    text_mes = " Пункт приёма макулатуры, картона и пластиковых труб — улица Литвинова, 70. \n Пункт приёма бумаги и картона — улица Гудованцева, 15a/1. \n «Быстроф». Адрес: Алебастровая ул., 1Б. \n «Экотек». Адреса: ул. Декабристов, 106Б; ул. Короленко, 63; ул. Липатова, 4, корп. 1. \n «Тимер Тау». Пункт приёма лома, принимает чёрный и цветной лом, есть демонтаж и самовывоз. Адрес: улица Михаила Миля, 61, ст. 1"
    bot.send_message(message.chat.id , text_mes)
    
bot.polling()
