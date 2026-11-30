from prompt_toolkit import PromptSession
from dotenv import load_dotenv
from pathlib import Path

from libs.auth import first_auth, Client

env_path = Path(__file__).resolve().parent / ".env"
load_dotenv(dotenv_path=env_path, override=True)


def main() -> None:
	minitrix = Client(None, None, None, None)
	if not first_auth(minitrix):
		return

	session = PromptSession()
	current_room = ""

	while True:
		try:
			if current_room != "":
				line = session.prompt(f"{current_room} >> ")
			else:
				line = session.prompt(f"{minitrix.user_id.split(':')[0]} >> ")
		except KeyboardInterrupt:
			print("\nExiting...")
			break

		if not line:
			continue

		if line.lower() in ("/e", "/q"):
			print("Exiting...")
			break

		# Unknown command
		if line.startswith("/"):
			print(f"Unknown command: {line}")

if __name__ == "__main__":
	main()