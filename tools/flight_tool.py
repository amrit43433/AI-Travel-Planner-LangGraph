import os
import requests
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("AVIATIONSTACK_API_KEY")


# FUNCTION

def search_flights(querry):
    url = "https://api.apilayer.net/aviationstack/v1/flights"

    params = {
        "access_key" : API_KEY,
        "limit" : 5
    }

    response = requests.get(url, params=params)

    data = response.json()

    flights = []

    if "data" in data:

        for flight in data["data"][:5]:

            airline = flight.get(
                "airline", {}
            ).get("airline_name","Unknown")

            departure = flight.get(
                "departure", {}
            ).get("airport","unknown")

            arrival = flight.get(
                "arrival",{}
            ).get("airport","unknown")

            status = flight.get("flight_status", "Unknown")

            flights.append(
                f"""
Airline: {airline}
Departure: {departure}
Arrival: {arrival}
Status: {status}
"""
            )


    return "\n".join(flights)