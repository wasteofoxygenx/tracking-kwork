import telebot
from telebot import apihelper
from telebot import types
from parse import ParseHTML
import time
apihelper.TIMEOUT = 60
API = "your api"
apihelper.proxy = {'your proxy, if you need this'}
bot = telebot.TeleBot(API)
parse = ParseHTML ()
flag_start = False
flag_stop = True

#make a buttons "Start track", "Stop Track"
@bot.message_handler(commands = ['start'])
def create_buttons (m):
	chat_id = m.chat.id
	markup = types.ReplyKeyboardMarkup()
	button_start = "Start track"
	button_stop = "Stop track"
	button_setting = "Setting"
	markup.add (button_start, button_stop, button_setting)
	bot.send_message (m.chat.id, "Welcome to the worst tracker websites in the world! This bot can track Kwork and Shop-SuperShop (Telegram channel). I hope you have a good experience with this bot.", reply_markup = markup)

#make a buttons "Kwork", "Telegram channel" for setting
@bot.message_handler (regexp = "Setting")
def menu (m):
	try:
		bot.delete_message (m.chat.id, m.message_id)
	except:
		pass
	button_kwork_s = types.InlineKeyboardButton ("Kwork", callback_data = "kwork_s")
	button_tgchannel_s = types.InlineKeyboardButton ("Telegram channel", callback_data = "tgchannel_s")
	markup = types.InlineKeyboardMarkup ()
	markup.add (button_kwork_s)
	markup.add (button_tgchannel_s)
	bot.send_message (m.chat.id, "Select a platform to configure:", reply_markup = markup)
	
#make a buttons "Add key words", "Set a category" 
@bot.callback_query_handler (func=lambda call: call.data == "kwork_s")
def kwork_filters (call):
	try:
		bot.delete_message (call.message.chat.id, call.message.message_id)
	except:
		pass
	button_keywords = types.InlineKeyboardButton ("Add key words", callback_data = "keywords")
	button_catalog = types.InlineKeyboardButton ("Set a category", callback_data = "category")
	markup = types.InlineKeyboardMarkup ()
	markup.add (button_keywords, button_catalog)
	bot.send_message (call.message.chat.id, "Select a what do you need to configure:", reply_markup = markup)
		
#buttons "Kwork" or "Telegram channel" to track
@bot.message_handler (regexp = "Start track")
def start_track (m):
	global flag_start
	flag_start =  True
	bot.delete_message (m.chat.id, m.message_id)
	button_kwork = types.InlineKeyboardButton ("Kwork", callback_data = "kwork")
	button_tgchannel = types.InlineKeyboardButton ("Telegram channel", callback_data = "tgchannel")
	markup = types.InlineKeyboardMarkup ()
	markup.add (button_kwork)
	markup.add (button_tgchannel)
	bot.send_message (m.chat.id, "Select a platform to start track:", reply_markup = markup)
	
#make a buttons "filters", "continue"
@bot.callback_query_handler (func=lambda call: call.data == "kwork")
def kwork_start (call):
	print (call.data)
	try:
		bot.delete_message (call.message.chat.id, call.message.message_id)
	except:
		pass
	button_filt = types.InlineKeyboardButton ("filters", callback_data = "filters")
	button_cont = types.InlineKeyboardButton ("continue", callback_data = "continue")
	markup = types.InlineKeyboardMarkup ()
	markup.add (button_filt)
	markup.add (button_cont)
	bot.send_message (call.message.chat.id, "You can set keyword filters for tracking. If you already have them or don't need this, just tap 'Continue'", reply_markup = markup)

@bot.callback_query_handler (func=lambda call: call.data == "filters")
def kwork_filters_copy (call):
	kwork_filters(call)
	
@bot.message_handler (regexp = "Stop track")
def flag_set (m):
	global flag_stop
	global flag_start
	flag_stop = True
	flag_start = False
	bot.send_message (m.chat.id, "Tracking stopped!")
@bot.callback_query_handler (func=lambda call: call.data == "continue")
def start_kwork (call):
	global flag_start
	flag_start = True
	parse.initialize()
	bot.send_message (call.message.chat.id, "track going!")
	while flag_start:
		new_post = parse.new_post ()
		if new_post:
			bot.send_message (call.message.chat.id, new_post)
		if flag_stop:
			break
		time.sleep (60)
		
#function in developming:

def sorry (call):
	bot.send_message (call.message.chat.id, "sorry but this topic in developming :-(")
	
@bot.callback_query_handler  (func=lambda call: call.data == "filters")
def filters (call):
	sorry(call)
	
@bot.callback_query_handler  (func=lambda call: call.data == "tgchannel")
def filters (call):
	sorry(call)
	
@bot.callback_query_handler  (func=lambda call: call.data == "keywords")
def filters (call):
	sorry(call)
	
@bot.callback_query_handler  (func=lambda call: call.data == "category")
def filters (call):
	sorry(call)
	
@bot.callback_query_handler  (func=lambda call: call.data == "tgchannel_s")
def filters (call):
	sorry(call)
	
bot.polling(timeout=60, long_polling_timeout=60)
