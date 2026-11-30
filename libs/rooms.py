import requests

from libs.classes import Client
import libs.links as links

def get_room_list(client: Client) -> list[str] | None:
	url = links.rooms_url.format(url=client.homeserver)
	headers = { "Authorization": f"Bearer {client.access_token}" }
	data = None
	try:
		resp = requests.get(url, headers=headers, timeout=10)
		if resp.status_code == 200:
			data = resp.json().get("joined_rooms", [])
		else:
			print(f"Failed to fetch room list. Status code: {resp.status_code}")
			return None

	except (requests.exceptions.RequestException) as e:
		print(f"Failed to fetch room list. Error: {e}")
		return None

	filtered_data = []
	for room in data:
		if not room.startswith("!"):
			print(f"Skipping invalid room ID: {room}")
			continue
		else:
			filtered_data.append(room)

	return filtered_data

