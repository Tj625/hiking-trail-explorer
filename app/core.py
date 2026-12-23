import sqlite3
TRAILS=[{"name":"Lakeside Loop","difficulty":"easy","km":4.2,"elevation_m":80},{"name":"Pine Ridge","difficulty":"moderate","km":9.5,"elevation_m":420},{"name":"Summit Push","difficulty":"hard","km":14.0,"elevation_m":1100},{"name":"Waterfall Path","difficulty":"easy","km":3.0,"elevation_m":120}]
def search(difficulty=None,max_km=None,q=""):
    return [t for t in TRAILS if (not difficulty or t["difficulty"]==difficulty) and (max_km is None or t["km"]<=max_km) and q.lower() in t["name"].lower()]
def estimated_hours(trail):
    return round(trail["km"]/4 + trail["elevation_m"]/600,1)
class Log:
    def __init__(self,path=":memory:"):
        self.db=sqlite3.connect(path);self.db.execute("CREATE TABLE IF NOT EXISTS hikes(name TEXT,day TEXT)")
    def add(self,name,day): self.db.execute("INSERT INTO hikes VALUES(?,?)",(name,day));self.db.commit()
    def total_km(self):
        names=[r[0] for r in self.db.execute("SELECT name FROM hikes")]
        km={t["name"]:t["km"] for t in TRAILS}
        return round(sum(km.get(n,0) for n in names),1)
