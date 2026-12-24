# pypurs: raw
import time
from datetime import datetime


def now():
    return float(int(time.time() * 1000.0))


def getTimezoneOffset():
    local_dt = datetime.now().astimezone()
    off = local_dt.utcoffset()
    if off is None:
        return 0.0
    # JS getTimezoneOffset returns UTC - local in minutes
    return float(-off.total_seconds() / 60.0)
