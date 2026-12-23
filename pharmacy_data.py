
import requests
import pandas as pd

def get_pharmacies():

    query = """
    [out:json][timeout:45];
    (
      node["amenity"="pharmacy"](17.2,78.2,17.6,78.7);
      way["amenity"="pharmacy"](17.2,78.2,17.6,78.7);
    );
    out center tags;
    """

    servers = [
        "https://overpass.private.coffee/api/interpreter",
        "https://overpass-api.de/api/interpreter"
    ]

    headers = {
        "User-Agent": "MediFindStudentProject/1.0",
        "Accept": "application/json"
    }

    for url in servers:
        try:
            print("Connecting to:", url)

            response = requests.post(
                url,
                data={"data": query},
                headers=headers,
                timeout=60
            )

            response.raise_for_status()
            data = response.json()

            pharmacies = []

            for place in data.get("elements", []):

                tags = place.get("tags", {})

                lat = place.get("lat")
                lon = place.get("lon")

                if "center" in place:
                    lat = place["center"]["lat"]
                    lon = place["center"]["lon"]

                if lat is None or lon is None:
                    continue

                address_parts = [
                    tags.get("addr:housenumber"),
                    tags.get("addr:street"),
                    tags.get("addr:suburb"),
                    tags.get("addr:city"),
                    tags.get("addr:postcode")
                ]

                address = ", ".join(
                    part for part in address_parts if part
                )

                pharmacies.append({
                    "Name": tags.get("name", "Unnamed Pharmacy"),
                    "Address": tags.get("addr:full") or address or "Not listed",
                    "Area": tags.get("addr:suburb", "Not listed"),
                    "PIN Code": tags.get("addr:postcode", "Not listed"),
                    "Phone": tags.get("phone") or tags.get("contact:phone", "Not listed"),
                    "Opening Hours": tags.get("opening_hours", "Not listed"),
                    "Website": tags.get("website") or tags.get("contact:website", "Not listed"),
                    "Brand": tags.get("brand", "Not listed"),
                    "Latitude": lat,
                    "Longitude": lon
                })

            return pd.DataFrame(pharmacies)

        except (requests.RequestException, ValueError) as error:
            print("Server unavailable:", error)

    return None


if __name__ == "__main__":

    print("\nMEDIFIND - HYDERABAD PHARMACY SEARCH\n")

    df = get_pharmacies()

    if df is not None:
        df.to_csv("pharmacies.csv", index=False)

        print("\nTotal pharmacies found:", len(df))
        print(df.to_string(index=False))
        print("\nPharmacy data saved successfully!")

    else:
        print("\nPharmacy servers are unavailable.")
        print("Please try again later.")

