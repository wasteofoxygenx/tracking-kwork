import requests
from bs4 import BeautifulSoup
import re
import json
from storage import Storage
from itertools import zip_longest
class ParseHTML:
	
	def __init__ (self):
		self.proxy = {'http': 'socks5h://info0e94Z:uSWfTT6Ybx@176.106.61.221:50101', 'https': 'socks5h://info0e94Z:uSWfTT6Ybx@176.106.61.221:50101'}
		self.db = Storage ()
		
	def script_tag (self):
		headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36',
    
    'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,*/*;q=0.8',
    
    'Accept-Encoding': 'gzip, deflate, br',
    
    'Accept-Language': 'en-US,en;q=0.9',
    
    'Connection': 'keep-alive',
    
    'Upgrade-Insecure-Requests': '1',

    'Sec-Ch-Ua': '"Chromium";v="124", "Google Chrome";v="124", "Not-A.Brand";v="99"',
    'Sec-Ch-Ua-Mobile': '?0',
    'Sec-Ch-Ua-Platform': '"Windows"',
}
		url = 'https://kwork.ru/projects?c=all'
		response = requests.get (url, headers = headers, proxies = self.proxy)
		soup = BeautifulSoup (response.text, 'html.parser')
		script_tag = soup.find ('script', string = re.compile ('window.stateData'))
		json_line = re.search (r"window.stateData\s*=\s*(.*?);window", script_tag.text)
		json_tree = json.loads(json_line.group(1))
		return json_tree
		
	def parse_html (self, json_wants = None):
		json_wants = self.script_tag ()['wants']
		list_id = []
		for i in range (len(json_wants)):
			list_id.append (json_wants [i] ['id'])
		return list_id

	def initialize (self):
		self.db.overwrite (self.parse_html())
		
	def search_parent (self, post_id, json_wants):
		source = None
		for x in json_wants:
			if x ['id'] == post_id:
				source = x
		return source
		
	def category (self):
		json_categ = self.script_tag () ['categories'] 
		catalog = {}
		for k in json_categ:
			catalog [json_categ [k] ['name']] = {'title': json_categ [k] ['name'], 'id': json_categ [k] ['CATID'], 'subcategories': {}}
			for x in json_categ [k] ['cats']:
				catalog [json_categ [k] ['name']] ['subcategories'].update ({x ['name']:{'name': x ['name'], 'id': x ['id']}})
		
		return catalog
		
	def new_post (self):
		old_id = self.db.items
		json_wants = self.script_tag()['wants']
		new_id = self.parse_html(json_wants = json_wants)
		unique_id = list (set(new_id) - set (old_id))
		category = self.category ()
		new_post = []
		for x in range (len (unique_id)):
			source = self.search_parent (unique_id [x], json_wants)
			desc = source ['description']
			name = source ['name']
			priceLimit = source ['priceLimit']
			possiblePriceLimit = source ['possiblePriceLimit']
			new_post.append (f'New post in "None" category.\n Name: {name}.\n Wish price: {priceLimit} rub, possible price limit: {possiblePriceLimit} rub.\n Description: {desc}')

			
		return new_post
		
		
		
#lol = ParseHTML()
#print (need['categoriesWithFavoritesList'] ['15'] ['cats'])







