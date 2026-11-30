from prompt_toolkit import PromptSession
import os
import requests

import libs.links as url


class Client:
	def __init__(self, homeserver: str, access_token: str, user_id: str, device_id: str):
		self.homeserver = homeserver
		self.access_token = access_token
		self.user_id = user_id
		self.device_id = device_id

# Check if the .env file exists and load it
def first_auth(client: Client) -> bool:
	if os.getenv("ACCESS_TOKEN") and os.getenv("HOMESERVER") and os.getenv("USER_ID"):
		client.homeserver = os.getenv("HOMESERVER")
		client.access_token = os.getenv("ACCESS_TOKEN")
		client.user_id = os.getenv("USER_ID")
		client.device_id = os.getenv("DEVICE_ID") or "Unknown"
		return True

	session = PromptSession()

	homeserver = ""
	while not homeserver:
		try:
			homeserver = session.prompt("Please enter your Homeserver: ")
		except KeyboardInterrupt:
			print("\nExiting...")
			return False

		if not homeserver:
			print("Homeserver cannot be empty. Please try again.")
			continue

		if not homeserver.startswith("http://") and not homeserver.startswith("https://"):
			print("Homeserver must start with 'http://' or 'https://'. Please try again.")
			homeserver = ""
			continue

		if not homeserver.endswith("/"):
			homeserver = homeserver.rstrip("/")

		## Check if the homeserver is reachable and valid
		version_url = url.version_url.format(url=homeserver)
		try:
			resp = requests.get(version_url, timeout=10)
			if resp.status_code != 200:
				print(f"Failed to connect to the homeserver. Status code: {resp.status_code}. Please try again.")
				homeserver = ""
				continue
			if "versions" not in resp.json():
				print("Invalid response from the homeserver. Please try again.")
				homeserver = ""
				continue
		except (requests.exceptions.RequestException, ValueError) as e:
			print(f"Failed to connect to the homeserver. Error: {e}. Please try again.")
			homeserver = ""
			continue

		## Check of the homeserver has password login enabled
		login_methods_url = url.login_methods_url.format(url=homeserver)
		try:
			resp = requests.get(login_methods_url, timeout=10)
			if resp.status_code != 200:
				print(f"Failed to get login methods from the homeserver. Status code: {resp.status_code}. Please try again.")
				homeserver = ""
				continue
			login_methods = resp.json().get("flows", [])
			if not any(flow.get("type") == "m.login.password" for flow in login_methods):
				print("The homeserver does not support password login. Please try again.")
				homeserver = ""
				continue
		except (requests.exceptions.RequestException, ValueError) as e:
			print(f"Failed to get login methods from the homeserver. Error: {e}. Please try again.")
			homeserver = ""
			continue

	login = ""
	while not login:
		try:
			login = session.prompt("Please enter your Login: ")
		except KeyboardInterrupt:
			print("\nExiting...")
			return False

		if not login:
			print("Login cannot be empty. Please try again.")
			continue

	password = ""
	while not password:
		try:
			password = session.prompt("Please enter your Password: ", is_password=True)
		except KeyboardInterrupt:
			print("\nExiting...")
			return False

		if not password:
			print("Password cannot be empty. Please try again.")
			continue

	# Get Token from the server
	access_token = ""
	login_url = url.login_methods_url.format(url=homeserver)
	payload = {
		"type": "m.login.password",
		"identifier": {
			"type": "m.id.user",
			"user": login
		},
		"password": password,
		"initial_device_display_name": "Minitrix" }

	## Get access token
	try:
		resp = requests.post(login_url, json=payload, timeout=10)
		data = resp.json()
		if resp.status_code != 200:
			err = data.get("errcode", "Unknown error")
			print(f"Failed to get access token from the homeserver. Error: {err}. Please try again.")
			print(f"Response: {resp.text}")
			return False

		access_token = data.get("access_token", "")
		if not access_token:
			print("Failed to get access token from the homeserver. Please try again.")
			return False

		client.access_token = access_token
		client.homeserver = homeserver
		client.user_id = data.get("user_id", "")
		client.device_id = data.get("device_id", "")

	except (requests.exceptions.RequestException, ValueError) as e:
		print(f"Failed to login to the homeserver. Error: {e}. Please try again.")
		return False

	# Save the credentials to the .env file
	with open(".env", "w") as f:
		f.write(f"HOMESERVER={homeserver}\n")
		f.write(f"ACCESS_TOKEN={access_token}\n")
		f.write(f"USER_ID={client.user_id}\n")
		f.write(f"DEVICE_ID={client.device_id}\n")
	os.chmod(".env", 0o600)

	return True