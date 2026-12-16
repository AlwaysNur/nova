from skills import music, volume, time, github, weather, parcels, wikipedia

player = None

def play_music(query: str):
    global player
    stop_music()
    results = music.search_song(query)

    if not results:
        return "No matching songs found."

    song = results[0]

    player = music.play_song(song["videoId"])

    return {
        "status": "playing",
        "title": song["title"],
        "artist": song["artists"][0]["name"]
    }


def stop_music():
    global player

    if player is None or player.poll() is not None:
        return "Nothing is currently playing."

    player.terminate()
    player.wait()
    player = None

    return "Music stopped."


TOOLS = [

    {
        "type": "function",
        "function": {
            "name": "wikipedia_search",
            "description": "Search Wikipedia for information relevant to the user's question. Use this tool when you don't know an answer, are uncertain about factual details, or need to verify information. Search for specific topics, people, events, places, technologies, and historical facts. Use precise search queries to find the most relevant articles. Do not assume the first result is always the correct one.",
            "parameters": {
                "type": "object",
                "properties": {
                    "query": {
                        "type": "string",
                        "description": "The topic to search for"
                    }
                },
                "required": ["query"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "wikipedia_summary",
            "description": "Retrieve a Wikipedia article's introductory summary. Use this to obtain detailed information from a specific article. ",
            "parameters": {
                "type": "object",
                "properties": {
                    "title": {
                        "type": "string",
                        "description": "The exact Wikipedia article title"
                    }
                },
                "required": ["title"]
            }
        }
    },
        {
        "type": "function",
        "function": {
            "name": "play_music",
            "description": "Search YouTube Music and play a requested song.",
            "parameters": {
                "type": "object",
                "properties": {
                    "query": {
                        "type": "string",
                        "description": "Song title and artist."
                    }
                },
                "required": ["query"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "stop_music",
            "description": "Stop the currently playing music.",
            "parameters": {
                "type": "object",
                "properties": {},
                "required": []
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "set_volume",
            "description": "Set the audio volume from 0 to 10.",
            "parameters": {
                "type": "object",
                "properties": {
                    "level": {
                        "type": "integer",
                        "description": "Volume level, from 0 (muted) to 10 (maximum)."
                    }
                },
                "required": ["level"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "current_time",
            "description": "Get the current time.",
            "parameters": {
                "type": "object",
                "properties": {},
                "required": []
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "current_date",
            "description": "Get the current date.",
            "parameters": {
                "type": "object",
                "properties": {},
                "required": []
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "github_notification",
            "description": "Gets Github notifications.",
            "parameters": {
                "type": "object",
                "properties": {},
                "required": []
            }
        }
    },
        {
        "type": "function",
        "function": {
            "name": "weather",
            "description": "Gets the weather for the region.",
            "parameters": {
                "type": "object",
                "properties": {},
                "required": []
            }
        }
    },
        {
        "type": "function",
        "function": {
            "name": "get_parcels",
            "description": "Gets current parcels to track.",
            "parameters": {
                "type": "object",
                "properties": {},
                "required": []
            }
        }
    }
]


def execute_tool(name, arguments):
    available_tools = {
        "wikipedia_search": wikipedia.wikipedia_search,
        "wikipedia_summary": wikipedia.wikipedia_summary,
        "play_music": play_music,
        "stop_music": stop_music,
        "set_volume": volume.set_volume,
        "current_time": time.current_time,
        "current_date": time.current_date,
        "github_notification": github.github_notifications,
        "weather": weather.weather,
        "get_parcels": parcels.get_parcels
    }

    if name not in available_tools:
        return "Unknown tool."

    return available_tools[name](**arguments)