
import re
from weather_tool import get_weather

def weather_agent(question: str):
    q = question.lower()

    city_match = re.search(r"in ([a-zA-Z ]+)", q)
    city = city_match.group(1).strip() if city_match else None

    if "yesterday" in q:
        day = "yesterday"
    elif "tomorrow" in q:
        day = "tomorrow"
    else:
        day = "today"

    if not city:
        return "Sorry, I couldn't detect the city."

    return get_weather(city, day)
