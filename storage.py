import json
import os

class Storage:
	def __init__ (self, name = "current_id.json"):
		self.name = name
		self.items = self.read ()
		
		
	#read info from file
	def read (self):
		try:
			with open (self.name, "r") as f:
				return json.load(f)
		except FileNotFoundError as e:
			return []
				
	
	
	#full overwrite file
	def overwrite (self, data):
		with open (self.name, "w") as f:
			json.dump (data, f)
			
		
		
		
	#add unique object (only one for one iteration!)
	def add (self, addition):
		overwrite = self.items
		overwrite.append (addition)
		try:
			with open (self.name) as f:
				json.dump (overwrite)
		except:
			print("something wrong")
			
			
		
		
			
