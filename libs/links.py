# Auth
## GET
wellknown_url = "{url}/.well-known/matrix/client"
## GET -> Get login methods | POST -> Get access_token
login_methods_url = "{url}/_matrix/client/v3/login"
## POST
logout_url = "{url}/_matrix/client/v3/logout"

# Rooms
## GET
rooms_url = "{url}/_matrix/client/v3/joined_rooms"
## GET
room_info_url = "{url}/_matrix/client/v3/rooms/{room_id}/state/m.room.name"
## GET
users_pseudo_url = "{url}/_matrix/client/v3/rooms/{room_id}/joined_members"

# Messages history
## GET
sync_url = "{url}/_matrix/client/v3/sync"
## GET
messages_history = "{url}/_matrix/client/v3/rooms/{room_id}/messages"

# Actions
## PUT
send_message_url = "{url}/_matrix/client/v3/rooms/{room_id}/send/m.room.message/{txn_id}"
## PUT
send_reaction_url = "{url}/_matrix/client/v3/rooms/{room_id}/send/m.reaction/{txn_id}"
## PUT
typing_url = "{url}/_matrix/client/v3/rooms/{room_id}/typing/{user_id}"
## POST
update_read_marker_url = "{url}/_matrix/client/v3/rooms/{room_id}/read_markers"

# Server infos
version_url = "{url}/_matrix/client/versions"