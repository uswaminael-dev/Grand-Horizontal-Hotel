import streamlit as st
from pymongo import MongoClient

MONGO_URI = "mongodb://localhost:27017/"
DATABASE_NAME = "GrandHorizonHotel"


@st.cache_resource
def get_client():
    """Create and cache MongoDB client."""
    client = MongoClient(
        MONGO_URI,
        serverSelectionTimeoutMS=5000
    )

    # Check whether MongoDB is running
    client.admin.command("ping")

    return client


def get_database():
    """Return the hotel database."""
    try:
        client = get_client()
        return client[DATABASE_NAME]

    except Exception as error:
        st.error(f"MongoDB Connection Failed: {error}")
        return None


def get_collection_count(database):
    """Return the number of collections."""
    if database is None:
        return 0

    return len(database.list_collection_names())


def get_total_documents(database):
    """Calculate total documents across all collections."""
    if database is None:
        return 0

    total = 0

    for collection_name in database.list_collection_names():
        total += database[collection_name].count_documents({})

    return total