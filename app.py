import pandas as pd
import urllib.parse
import folium
from streamlit_folium import st_folium

import streamlit as st

st.set_page_config(
    page_title="MediFind",
    page_icon="💊",
    layout="wide"
)

st.title("💊 MediFind")
st.subheader("Medicine Search and Information System")

st.write("Find medicines easily using the search box.")

medicines = [
    {"name": "Paracetamol", "category": "Pain Relief", "price": 20, "stock": "Available"},
    {"name": "Cetirizine", "category": "Allergy", "price": 25, "stock": "Available"},
    {"name": "Vitamin C", "category": "Vitamins", "price": 50, "stock": "Available"},
    {"name": "Antacid", "category": "Digestion", "price": 30, "stock": "Out of Stock"},
    {"name": "ORS", "category": "Hydration", "price": 20, "stock": "Available"},
    {"name": "Cough Syrup", "category": "Cough Care", "price": 80, "stock": "Available"}
]

st.divider()

search = st.text_input("🔍 Search for a medicine")

category = st.selectbox(
    "Select Category",
    ["All", "Pain Relief", "Allergy", "Vitamins",
     "Digestion", "Hydration", "Cough Care"]
)

results = medicines

if search:
    results = [
        m for m in results
        if search.lower() in m["name"].lower()
    ]

if category != "All":
    results = [
        m for m in results
        if m["category"] == category
    ]

st.subheader("Medicine Details")

if results:
    for medicine in results:
        with st.container(border=True):
            st.write("### 💊", medicine["name"])
            st.write("Category:", medicine["category"])
            st.write("Price: ₹", medicine["price"])
            st.write("Stock:", medicine["stock"])
else:
    st.warning("No medicines found.")

st.divider()

st.info(
    "This is a demonstration medicine inventory. "
    "It does not provide medical advice or prescriptions. "
    "Consult a qualified healthcare professional before using medicines."
)

st.caption("© 2026 MediFind | Medicine Finder Project")

st.divider()

st.header("📍 Hyderabad Medical Shops")

pharmacies = [
    {
        "name": "Apollo Pharmacy",
        "area": "Banjara Hills",
        "lat": 17.4156,
        "lon": 78.4347
    },
    {
        "name": "MedPlus Pharmacy",
        "area": "Ameerpet",
        "lat": 17.4375,
        "lon": 78.4482
    },
    {
        "name": "Wellness Forever",
        "area": "Jubilee Hills",
        "lat": 17.4326,
        "lon": 78.4071
    }
]

st.info("Demo pharmacy locations. Please verify addresses before visiting.")

m = folium.Map(
    location=[17.425, 78.435],
    zoom_start=12
)

for shop in pharmacies:
    folium.Marker(
        location=[shop["lat"], shop["lon"]],
        popup=f'{shop["name"]} - {shop["area"]}',
        tooltip=shop["name"]
    ).add_to(m)

st_folium(m, width=None, height=450)

st.divider()

st.header("🏥 Medical Stores")
st.write("Find nearby medical stores and their contact details.")

try:
    pharmacies = pd.read_csv("pharmacies.csv")

    search_area = st.text_input(
        "🔍 Search by pharmacy name or area"
    )

    if search_area:
        pharmacies = pharmacies[
            pharmacies["Name"].str.contains(
                search_area, case=False, na=False
            ) |
            pharmacies["Area"].str.contains(
                search_area, case=False, na=False
            )
        ]

    if not pharmacies.empty:

        st.write(f"Medical stores found: {len(pharmacies)}")

        for _, shop in pharmacies.iterrows():

            with st.container(border=True):

                st.subheader("🏥 " + str(shop["Name"]))

                st.write("📍 Area:", shop["Area"])
                st.write("🏠 Address:", shop["Address"])
                st.write("📞 Phone:", shop["Phone"])
                st.write("🕒 Opening Hours:", shop["Opening Hours"])
                st.write("💊 Stock:", shop["Stock Status"])

                address = str(shop["Address"]) + ", Hyderabad"

                map_url = (
                    "https://www.google.com/maps/search/?api=1&query="
                    + urllib.parse.quote(address)
                )

                st.link_button(
                    "📍 Get Directions",
                    map_url
                )

    else:
        st.warning("No medical stores found.")

except FileNotFoundError:
    st.error("pharmacies.csv file not found. Please check your project folder.")

