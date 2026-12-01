# pylint: disable=consider-using-enumerate, missing-module-docstring
# pylint: disable=consider-using-dict-items
# pylint: disable=redefined-outer-name


# Mateo Moreno
# CS 313E
# Final Term Project

import heapq
from collections import deque


class Player:
    """
    A class to represent a soccer player.
    """
    def __init__(self, name, positions, shooting, passing, defending,
                 speed, physicality, goalkeeping = None):
        self.name = name
        self.positions = positions
        self.shooting = shooting
        self.passing = passing
        self.defending = defending
        self.speed = speed
        self.physicality = physicality
        self.goalkeeping = goalkeeping
        self.overall = self.calc_overall()

    def calc_overall(self):
        """
        Calculate the overall rating of the player based on their attributes.
        """
        if "gk" in self.positions:
            self.overall = self.goalkeeping
        else:
            self.overall = (self.shooting + self.passing + self.defending +
                        self.speed + self.physicality) / 5

        return self.overall

    def display_player(self):
        """
        Display the player's information.
        """
        print(f"Player: {self.name}")
        print(f"Position: {self.positions}")
        print(f"Shooting: {self.shooting}")
        print(f"Passing: {self.passing}")
        print(f"Defending: {self.defending}")
        print(f"Speed: {self.speed}")
        print(f"Physicality:{self.physicality} ")

        if "gk" in self.positions:
            print(f"Goalkeeping: {self.goalkeeping}")

        print(f"Overall: {self.overall}")

class Team:
    """
    A class to represent a soccer team.
    """
    def __init__(self):
        self.roster = []

    def add_player(self, player):
        """
        Add a player to the team's roster.
        """
        self.roster.append(player)

    def remove_player(self, name):
        """
        Remove a player from the team's roster by name.
        """
        for player in self.roster:
            if player.name.lower() == name.lower():
                self.roster.remove(player)
                return True

        return False

    def search_player(self, name):
        """
        Search for a player in the team's roster by name.
        """
        for player in self.roster:
            if player.name.lower() == name.lower():
                return player

        return None

    def edit_player(self, name, positions, shooting, passing, defending,
                    speed, physicality, goalkeeping=None):
        """
        Edit a player's attributes in the team's roster.
        """
        player = self.search_player(name)

        if player is None:
            return False

        player.positions = positions
        player.shooting = shooting
        player.passing = passing
        player.defending = defending
        player.speed = speed
        player.physicality = physicality
        player.goalkeeping = goalkeeping
        player.calc_overall()

        return True

    def display_roster(self):
        """
        Display the team's roster.
        """
        print("\nCURRENT ROSTER")

        if len(self.roster) == 0:
            print("The roster is empty")
            return

        for player in self.roster:
            print(f"{player.name}: {player.positions} - {player.overall:.2f}")

    def sort_players(self):
        """
        Sort the players in the team's roster by their overall rating in descending order.
        """
        # insertion sort
        for i in range(1, len(self.roster)):
            current_player = self.roster[i]
            j = i - 1

            while j >= 0 and (
                self.roster[j].overall < current_player.overall or
                (self.roster[j].overall == current_player.overall and
                 self.roster[j].name.lower() > current_player.name.lower())
            ):
                self.roster[j + 1] = self.roster[j]
                j -= 1

            self.roster[j + 1] = current_player

class Formation:
    """
    A class to represent a soccer formation.
    """
    def __init__(self):
        self.formation = None

    def select_formation(self, formation):
        """
        Select a formation for the team.
        """
        if formation not in ["4-3-3", "4-4-2"]:
            return False

        self.formation = formation
        return True

    def get_positions(self):
        """
        Get the positions required for the selected formation.
        """
        positions = []
        if self.formation == "4-3-3":
            positions = {
                "gk": 1,
                "cb": 2,
                "lb": 1,
                "rb": 1,
                "cdm": 1,
                "cm": 1,
                "cam": 1,
                "lw": 1,
                "rw": 1,
                "st": 1
            }

        elif self.formation == "4-4-2":
            positions = {
                "gk": 1,
                "cb": 2,
                "lb": 1,
                "rb": 1,
                "cm": 2,
                "lm": 1,
                "rm": 1,
                "st": 2
            }

        else:
            return None

        return positions

class Optimizer:
    """
    A class to optimize the team based on the selected formation.
    """
    def __init__(self, team, formation):
        self.team = team
        self.formation = formation
        self.starting_lineup = {}
        self.selected_players = []
        self.missing_positions = {}
        self.substitues = deque()

    def generate_lineup(self):
        """
        Generate the starting lineup based on the selected formation and the team's roster.
        """
        positions = self.formation.get_positions()

        if positions is None:
            print("Invalid formation")
            return None

        self.starting_lineup = {}
        self.selected_players = []
        self.missing_positions = {}

        # Create a heap for each required position
        heaps = {}

        for position in positions:
            heaps[position] = []

            for i in range(len(self.team.roster)):
                player = self.team.roster[i]

                if position in player.positions:
                    heapq.heappush(
                        heaps[position],
                        (-player.overall, player.name.lower(), i, player)
                    )

        # Select the highest-rated players
        for position in positions:
            self.starting_lineup[position] = []

            required = positions[position]

            while len(self.starting_lineup[position]) < required:
                if len(heaps[position]) == 0:
                    break

                best_player = heapq.heappop(heaps[position])[3]

                # Check if player was already selected
                if best_player in self.selected_players:
                    continue

                self.starting_lineup[position].append(best_player)
                self.selected_players.append(best_player)

            # Check if position has enough players
            if len(self.starting_lineup[position]) < required:
                self.missing_positions[position] = (
                    required - len(self.starting_lineup[position])
                )

        return self.starting_lineup

    def display_lineup(self):
        """
        Display the starting lineup and any missing positions.
        """
        if self.starting_lineup == {}:
            print("Generate a lineup first")
            return

        print("\nSTARTING LINEUP")

        for position in self.starting_lineup:
            print(f"\n{position.upper()}:")

            for player in self.starting_lineup[position]:
                print(f"  {player.name} - {player.overall}")

        if self.missing_positions:
            print("\nMISSING PLAYERS")

            for position in self.missing_positions:
                print(f"{position.upper()}: "
                      f"{self.missing_positions[position]} needed")
    def calc_team_rating(self):
        """
        Calculate the team's overall rating based on the starting lineup.
        """
        if len(self.selected_players) != 11:
            return None

        total = 0

        for player in self.selected_players:
            total += player.overall

        return total / 11

    # ANALYZE TEAM
    def analyze_team(self):
        """
        Analyze the team's performance based on the starting lineup.
        """
        if len(self.selected_players) == 0:
            print("Generate a lineup first")
            return None

        position_ratings = {}

        for position in self.starting_lineup:
            players = self.starting_lineup[position]

            if len(players) > 0:
                total = 0

                for player in players:
                    total += player.overall

                position_ratings[position] = total / len(players)

        if len(position_ratings) == 0:
            print("No positions available for analysis")
            return None

        strongest_position = None
        weakest_position = None

        for position in position_ratings:
            if strongest_position is None:
                strongest_position = position
                weakest_position = position

            else:
                if position_ratings[position] > position_ratings[strongest_position]:
                    strongest_position = position

                elif (position_ratings[position] ==
                      position_ratings[strongest_position] and
                      position < strongest_position):
                    strongest_position = position

                if position_ratings[position] < position_ratings[weakest_position]:
                    weakest_position = position

                elif (position_ratings[position] ==
                      position_ratings[weakest_position] and
                      position < weakest_position):
                    weakest_position = position

        team_rating = self.calc_team_rating()

        print("\nTEAM ANALYSIS")

        if team_rating is None:
            print("Team rating: Incomplete lineup")

        else:
            print(f"Team rating: {team_rating:.2f}")

        print("\nPOSITION RATINGS")

        for position in position_ratings:
            print(f"{position.upper()}: "
                  f"{position_ratings[position]:.2f}")

        print(f"\nStrongest position: {strongest_position.upper()}")
        print(f"Weakest position: {weakest_position.upper()}")

        return position_ratings

    # GENERATE SUBSTITUTE QUEUE
    def generate_substitutes(self):
        """
        Generate a queue of substitute players based on the team's roster and
        the selected starting lineup.
        """
        self.substitutes = deque()

        remaining_players = []

        for player in self.team.roster:
            if player not in self.selected_players:
                remaining_players.append(player)

        # Insertion sort by overall rating
        for i in range(1, len(remaining_players)):
            current_player = remaining_players[i]
            j = i - 1

            while j >= 0 and (
                remaining_players[j].overall < current_player.overall or
                (remaining_players[j].overall == current_player.overall and
                 remaining_players[j].name.lower() >
                 current_player.name.lower())
            ):
                remaining_players[j + 1] = remaining_players[j]
                j -= 1

            remaining_players[j + 1] = current_player

        for player in remaining_players:
            self.substitutes.append(player)

        print("\nSUBSTITUTES")

        for player in self.substitutes:
            print(f"{player.name} - {player.overall:.2f}")

    # REPLACE A STARTING PLAYER
    def replace_player(self, position, player_name):
        """
        Replace a starting player with a substitute.
        """
        if position not in self.starting_lineup:
            print("Invalid position")
            return False

        outgoing_player = None

        for player in self.starting_lineup[position]:
            if player.name.lower() == player_name.lower():
                outgoing_player = player
                break

        if outgoing_player is None:
            print("Player not found at this position")
            return False

        if len(self.substitutes) == 0:
            self.generate_substitutes()

        substitute = None
        queue_length = len(self.substitutes)

        # Find the highest-rated eligible substitute
        for i in range(queue_length):
            candidate = self.substitutes.popleft()

            if position in candidate.positions and substitute is None:
                substitute = candidate
            else:
                self.substitutes.append(candidate)

        if substitute is None:
            print("No eligible substitute available")
            return False

        self.starting_lineup[position].remove(outgoing_player)
        self.starting_lineup[position].append(substitute)

        self.selected_players.remove(outgoing_player)
        self.selected_players.append(substitute)

        self.substitutes.append(outgoing_player)

        print(f"{outgoing_player.name} replaced by {substitute.name}")

        return True

    # COMPARE FORMATIONS
    def compare_formations(self):
        """
        Compare the team ratings for two different formations.
        """
        original_formation = self.formation.formation
        results = {}

        print("\nFORMATION COMPARISON")

        for formation_name in ["4-3-3", "4-4-2"]:
            self.formation.select_formation(formation_name)

            self.generate_lineup()
            rating = self.calc_team_rating()

            results[formation_name] = rating

            if rating is None:
                print(f"{formation_name}: Cannot generate a complete team")

            else:
                print(f"{formation_name}: {rating:.2f}")

        # Restore the original formation
        if original_formation is not None:
            self.formation.select_formation(original_formation)
            self.generate_lineup()
            self.generate_substitutes()

        if results["4-3-3"] is not None and results["4-4-2"] is not None:
            if results["4-3-3"] > results["4-4-2"]:
                print("\n4-3-3 has the higher team rating")

            elif results["4-4-2"] > results["4-3-3"]:
                print("\n4-4-2 has the higher team rating")

            else:
                print("\nBoth formations have equal team ratings")

        return results



# SAMPLE ROSTER
team = Team()

team.add_player(Player("Alisson", ["gk"], 50, 70, 60, 75, 65, 91))
team.add_player(Player("Ederson", ["gk"], 50, 75, 60, 80, 65, 89))

team.add_player(Player("Van Dijk", ["cb"], 70, 85, 95, 80, 92))
team.add_player(Player("Saliba", ["cb"], 65, 85, 90, 88, 85))
team.add_player(Player("Konate", ["cb"], 65, 75, 90, 85, 90))
team.add_player(Player("Robertson", ["lb", "lm"], 75, 85, 85, 90, 80))
team.add_player(Player("Davies", ["lb"], 80, 82, 78, 96, 82))
team.add_player(Player("Hakimi", ["rb", "rm"], 80, 85, 80, 95, 85))
team.add_player(Player("Alexander-Arnold", ["rb", "rm"], 80, 95, 75, 85, 78))

team.add_player(Player("Rodri", ["cdm"], 80, 95, 95, 75, 90))
team.add_player(Player("Rice", ["cdm", "cm"], 75, 88, 92, 82, 88))
team.add_player(Player("De Bruyne", ["cm"], 90, 95, 65, 80, 75))
team.add_player(Player("Pedri", ["cm"], 78, 94, 70, 85, 65))
team.add_player(Player("Valverde", ["cm", "rm"], 85, 88, 82, 92, 88))
team.add_player(Player("Bellingham", ["cam", "cm"], 90, 90, 80, 85, 86))
team.add_player(Player("Bruno Fernandes", ["cam"], 88, 92, 65, 78, 75))

team.add_player(Player("Vinicius", ["lw"], 95, 85, 40, 98, 75))
team.add_player(Player("Son", ["lw", "st"], 92, 85, 55, 92, 78))
team.add_player(Player("Salah", ["rw", "st"], 95, 90, 45, 92, 80))
team.add_player(Player("Saka", ["rw", "lm"], 90, 88, 60, 90, 75))

team.add_player(Player("Haaland", ["st"], 98, 75, 60, 90, 95))
team.add_player(Player("Mbappe", ["st"], 97, 85, 40, 99, 80))
team.add_player(Player("Kane", ["st"], 95, 90, 55, 75, 88))


print("Sample roster loaded:", len(team.roster), "players")

# INITIALIZE FORMATION AND OPTIMIZER
formation = Formation()
optimizer = Optimizer(team, formation)


# MAIN PROGRAM
while True:

    print("\n========== BEST STARTING 11 OPTIMIZER ==========")
    print("1. Add player")
    print("2. Remove player")
    print("3. Edit player stats")
    print("4. Search for player")
    print("5. Display roster")
    print("6. Generate starting 11")
    print("7. Player rankings")
    print("8. Team analysis")
    print("9. Compare formations")
    print("10. Replace starting player")
    print("0. Exit")

    choice = input("\nSelect an option: ").strip()

    # ADD PLAYER
    if choice == "1":
        name = input("Player name: ")

        positions = input(
            "Positions (separate multiple positions with commas): "
        ).lower().replace(" ", "").split(",")

        shooting = float(input("Shooting: "))
        passing = float(input("Passing: "))
        defending = float(input("Defending: "))
        speed = float(input("Speed: "))
        physicality = float(input("Physicality: "))

        goalkeeping = None

        if "gk" in positions:
            goalkeeping = float(input("Goalkeeping: "))

        player = Player(name, positions, shooting, passing,
                        defending, speed, physicality, goalkeeping)

        team.add_player(player)
        print("Player added successfully")

    # REMOVE PLAYER
    elif choice == "2":
        name = input("Enter player name: ")

        if team.remove_player(name):
            print("Player removed successfully")
        else:
            print("Player not found")

    # EDIT PLAYER
    elif choice == "3":
        name = input("Enter player name: ")
        player = team.search_player(name)

        if player is None:
            print("Player not found")

        else:
            positions = input(
                "New positions (separate with commas): "
            ).lower().replace(" ", "").split(",")

            shooting = float(input("New shooting: "))
            passing = float(input("New passing: "))
            defending = float(input("New defending: "))
            speed = float(input("New speed: "))
            physicality = float(input("New physicality: "))

            goalkeeping = None

            if "gk" in positions:
                goalkeeping = float(input("New goalkeeping: "))

            team.edit_player(name, positions, shooting, passing,
                             defending, speed, physicality, goalkeeping)

            print("Player updated successfully")

    # SEARCH PLAYER
    elif choice == "4":
        name = input("Enter player name: ")
        player = team.search_player(name)

        if player is None:
            print("Player not found")
        else:
            player.display_player()

    # DISPLAY ROSTER
    elif choice == "5":
        print("Option 5 selected")
        print("Roster Size:", len(team.roster))
        team.display_roster()

    # GENERATE STARTING 11
    elif choice == "6":
        selected_formation = input(
            "Choose formation (4-3-3 or 4-4-2): "
        )

        if formation.select_formation(selected_formation):
            optimizer.generate_lineup()
            optimizer.display_lineup()
            optimizer.generate_substitutes()

            rating = optimizer.calc_team_rating()

            if rating is not None:
                print(f"\nOverall Team Rating: {rating:.2f}")

        else:
            print("Invalid formation")

    # PLAYER RANKINGS
    elif choice == "7":
        team.sort_players()
        print("\nPLAYER RANKINGS")
        team.display_roster()

    # TEAM ANALYSIS
    elif choice == "8":
        optimizer.analyze_team()

    # COMPARE FORMATIONS
    elif choice == "9":
        optimizer.compare_formations()

    # REPLACE STARTING PLAYER
    elif choice == "10":
        position = input("Enter position: ").lower()
        name = input("Enter starting player to replace: ")

        optimizer.replace_player(position, name)

    # EXIT
    elif choice == "0":
        print("Thank you for using Best Starting 11 Optimizer!")
        break

    else:
        print("Invalid option")
