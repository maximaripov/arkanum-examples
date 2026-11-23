"""Runs bot.py against the API's response shape with fake network calls (no key or webhook needed).

    python test_bot.py
"""
import os
import sys
import tempfile
import types

PAGE1 = {"data": [
    {"ticker": "DKNG", "filing_url": "https://www.sec.gov/Archives/edgar/data/1810190/000181019026000018/0001810190-26-000018-index.htm",
     "insider": {"name": "Example Director", "roles": ["director"]}, "transaction": {"value": 1002100}},
    {"ticker": "FPS", "filing_url": "https://www.sec.gov/x",
     "insider": {"name": "Example CFO", "roles": ["cfo"]}, "transaction": {"value": 299996}},
], "next_cursor": "1"}
PAGE2 = {"data": [
    {"ticker": "GLXY", "filing_url": "https://www.sec.gov/y",
     "insider": {"name": "Example CEO", "roles": ["ceo", "director"]}, "transaction": {"value": 9864346}},
], "next_cursor": None}

requests_made, posted = [], []


class Resp:
    def __init__(self, body):
        self.body = body

    def json(self):
        return self.body

    def raise_for_status(self):
        pass


def get(url, params, headers, timeout):
    requests_made.append(params)
    return Resp(PAGE2 if params.get("cursor") else PAGE1)


def post(url, json, timeout):
    posted.append(json["content"])
    return Resp({})


sys.modules["requests"] = types.SimpleNamespace(get=get, post=post)
state = os.path.join(tempfile.mkdtemp(), ".last_run")
os.environ.update(ARKANUM_KEY="ark_test", DISCORD_WEBHOOK="https://discord.example/hook", STATE_FILE=state)
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bot  # noqa: E402

bot.main()
assert len(requests_made) == 2, requests_made                 # followed next_cursor to page 2
assert requests_made[0]["side"] == "buy"
assert len(posted) == 2, posted                              # FPS ($300K) is under the $500K default
assert posted[0].startswith("**DKNG**") and "bought $1,002,100" in posted[0]
assert os.path.exists(state)                                 # remembers the run for next time
print("ok:", *posted, sep="\n")
