from pydantic_settings import BaseSettings
import streamlit as st

from dotenv import load_dotenv

load_dotenv()


class Config(BaseSettings):
    activities_url: str = st.secrets["ACTIVITIES_URL"]
    leaderboard_url: str = st.secrets["LEADERBOARD_URL"]
    page_timeout: int = 400
    leaderboard_timeout: int = 6000
    refresh_data_interval: int = 3600


config = Config()
