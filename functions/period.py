from datetime import datetime, timedelta
from zoneinfo import ZoneInfo
from utils.config import SAMARKAND

def period_range(period, reference_date=None):
    tz = SAMARKAND
    utc = ZoneInfo("UTC")
    ref = reference_date or datetime.now(tz).date()
    if period == "day":
        start_local = datetime.combine(ref, datetime.min.time(), tzinfo=tz)
        end_local = start_local + timedelta(days=1)
    elif period == "week":
        monday = ref - timedelta(days=ref.weekday())
        start_local = datetime.combine(monday, datetime.min.time(), tzinfo=tz)
        end_local = start_local + timedelta(weeks=1)
    elif period == "month":
        start_local = datetime.combine(
            ref.replace(day=1), datetime.min.time(), tzinfo=tz
        )
        if ref.month == 12:
            next_month = datetime(ref.year + 1, 1, 1).date()
        else:
            next_month = datetime(ref.year, ref.month + 1, 1).date()
        end_local = datetime.combine(next_month, datetime.min.time(), tzinfo=tz)
    elif period == "year":
        start_local = datetime.combine(
            datetime(ref.year, 1, 1).date(), datetime.min.time(), tzinfo=tz
        )
        end_local = datetime.combine(
            datetime(ref.year + 1, 1, 1).date(), datetime.min.time(), tzinfo=tz
        )
    else:
        raise ValueError("period must be 'day', 'week', 'month', or 'year'")
    fmt = "%Y-%m-%d %H:%M:%S"
    return {
        "start_utc": start_local.astimezone(utc).strftime(fmt),
        "end_utc": end_local.astimezone(utc).strftime(fmt),
        "start_local": start_local.strftime(fmt),
        "end_local": end_local.strftime(fmt),
    }