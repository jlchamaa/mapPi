import logging
from handlers.league import League
from handlers.score import Score
log = logging.getLogger("mappy")


class NBALeague(League):
    @property
    def league_name(self):
        return "nba"

    async def update(self, obj, ws):
        await self.unsubscribe_topic(ws, f"/{self.league_name}/scoreboard")


class NBAScore(Score):
    @property
    def league_name(self):
        return "nba"

    async def handle(self, obj, ws):
        teams = obj.get("body", [])
        for team in teams:
            name = team["abbr"]
            score = int(team["stats"]["points"])
            self.record_score(name, score)
