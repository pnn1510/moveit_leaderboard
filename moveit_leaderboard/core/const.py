import datetime
import os


TIMEZONE = datetime.timezone(
    datetime.timedelta(hours=int(os.environ.get("TIMEZONE", -7))), "UTC"
)
