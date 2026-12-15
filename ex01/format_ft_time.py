import time
import datetime

sec = time.time()
date = datetime.date.today()

print(f"Seconds since January 1, 1970: {sec:,.4f} or \
    {sec:.2e} in scientific notation")
print(date.strftime("%b %d %Y"))
