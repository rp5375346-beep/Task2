#Create ipl2026 player team of Mi
class player:
    def __init__(self, jersey_no, name, runs, wickets, team):
        self.jersey_no = jersey_no
        self.name = name
        self.runs = runs
        self.wickets = wickets
        self.team = team

    def _repr(self):
        return f"{self.name} (Jrsy: {self.jersey_no})"


mi_team = []

# Adding 11 players to the list
mi_team.append(player(45, "Rohit Sharma", 7878, 23, "MI"))
mi_team.append(player(12, "Ryan Rickelton", 450, 0, "MI"))
mi_team.append(player(63, "Tilak Varma", 1200, 2, "MI"))
mi_team.append(player(33, "Hardik Pandya", 2500, 64, "MI"))
mi_team.append(player(50, "Sherfane Rutherford", 800, 5, "MI"))
mi_team.append(player(20, "Naman Dhir", 300, 8, "MI"))
mi_team.append(player(54, "Shardul Thakur", 400, 105, "MI"))
mi_team.append(player(11, "Mayank Markande", 50, 60, "MI"))
mi_team.append(player(88, "Allah Ghazanfar", 10, 15, "MI"))
mi_team.append(player(18, "Trent Boult", 20, 110, "MI"))
mi_team.append(player(93, "Jasprit Bumrah", 60, 160, "MI"))


print(f"Total players in MI list: {len(mi_team)}")
for p in mi_team:
    print(p)