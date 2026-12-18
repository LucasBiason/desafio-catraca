"""Local payment simulator. No storage or card data enters this process."""

import json
import os
import time
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

PROFILES = {
    "fast_accept": "approved",
    "slow_accept": "approved",
    "fast_decline": "declined",
    "slow_decline": "declined",
}


class Client:
    def __init__(self):
        self.url = os.environ["PAYMENT_JOBS_URL"]
        self.headers = {
            "Authorization": "Bearer " + os.environ["PAYMENT_SERVICE_TOKEN"],
            "Content-Type": "application/json",
        }

    def poll(self):
        with urlopen(Request(self.url, headers=self.headers), timeout=2) as response:
            return json.load(response)

    def deliver(self, job):
        outcome = PROFILES[job["profile"]]
        path = self.url + "/" + job["jobId"] + "/result"
        data = json.dumps({"outcome": outcome}).encode()
        with urlopen(Request(path, headers=self.headers, data=data), timeout=2):
            pass


def main():
    client = Client()
    while True:
        try:
            for job in client.poll():
                client.deliver(job)
        except (HTTPError, URLError, TimeoutError, ConnectionError):
            # A due job remains in the backend until acknowledged.
            time.sleep(0.5)
        time.sleep(0.25)


if __name__ == "__main__":
    main()
