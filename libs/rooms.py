import requests
from urllib.parse import quote
from pprint import pprint

from libs.classes import Client
import libs.links as links

# Rooms dict
def get_room_info(client: Client) -> dict | None:
	room_list = {}

	#next_batch = client.next_batch or ""
	# Sync with the server
	data = {}
	try:
		sync_url = links.sync_url.format(url=client.homeserver) 
		headers = { "Authorization": f"Bearer {client.access_token}" }
		params = { "timeout": 0 }
		#if client.next_batch:
		#	params["since"] = client.next_batch
		resp = requests.get(sync_url, headers=headers, params=params, timeout=15)
		if resp.status_code != 200:
			print(f"Failed to sync with the server. Error: {resp.status_code}. Please try again.")
			return None
		data = resp.json()
	except (requests.exceptions.RequestException, ValueError) as e:
		print(f"Failed to sync with the server. Error: {e}. Please try again.")
		return None

	# Extract from JSON
	# DM
	dm_room_to_user: dict[str, str] = {}
	for event in data.get("account_data", {}).get("events", []):
		if event.get("type") == "m.direct" and isinstance(event.get("content"), dict):
			for user_id, room_ids in event["content"].items():
				if isinstance(room_ids, list):
					for rid in room_ids:
						if isinstance(rid, str) and rid not in dm_room_to_user:
							dm_room_to_user[rid] = user_id

	# Rooms
	for room_id, room_data in data.get("rooms", {}).get("join", {}).items():
		is_dm = room_id in dm_room_to_user
		dm_user = dm_room_to_user.get(room_id, None)

		name = "Unknown"
		topic = "No topic"
		is_space = False
		childs = []
		dm_display_name = None

		state_events = room_data.get("state", {}).get("events", [])
		for event in state_events:
			event_type = event.get("type")
			state_key = event.get("state_key", "")
			content = event.get("content", {}) if isinstance(event.get("content"), dict) else {}

			if event_type == "m.room.name" and state_key == "":
				name = content.get("name", "Unknown")
			elif event_type == "m.room.topic" and state_key == "":
				if content.get("topic"):
					topic = content.get("topic", "No topic")
			elif event_type == "m.room.create" and state_key == "":
				is_space = content.get("type") == "m.space"
			elif event_type == "m.space.child" and bool(content) and state_key:
				childs.append(state_key)

		if not name:
			if is_dm:
				name = dm_display_name or dm_user or "Direct Message"
			else:
				name = "Unknown"

		room_list[room_id] = {
			"name": name,
			"topic": topic,
			"is_dm": room_id in dm_room_to_user,
			"is_space": is_space,
			"childs": childs,
		}
	
	return room_list