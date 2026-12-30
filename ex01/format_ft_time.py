import time
from datetime import datetime

tm = time.time()
print(f"Seconds since January 1, 1970: {tm:,.4f} or {tm:.2e} \
in scientific notation")

current_date = datetime.now()
print(current_date.strftime("%b %d %Y"))
