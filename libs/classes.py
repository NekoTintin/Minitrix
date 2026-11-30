class Client:
	def __init__(self, homeserver: str, access_token: str, user_id: str, device_id: str):
		self.homeserver = homeserver
		self.access_token = access_token
		self.user_id = user_id
		self.device_id = device_id
		self.space_list = {}
		self.next_batch = ""

class Room:
	def __init__(self, room_id: str, name: str, topic: str):
		self.room_id = room_id
		self.name = name
		self.topic = topic
		self.is_dm = False

class Space:
	def __init__(self, space_id: str, name: str, topic: str):
		self.space_id = space_id
		self.name = name
		self.topic = topic
		self.rooms = []