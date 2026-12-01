Best starting 11 optimizer
CS 313E Term Project
Mateo Moreno
mm225952

Project Goal: Develop a soccer lineup optimizer that is able to generate the best team of 11 players based on a specific formation and the players available. It will evaluate player ratings, attributes, and more and determine which players will form the strongest squad. The user will be able to pick from two different popular formations and have substitutes on the bench as well. Finally, it will provide an analysis on the overall team.

Steps:
Receive the formation chosen by the user
Determine the required number of players for each position
Organize players into max heaps organized by position
Prioritize players with higher overall ratings
Remove a player once he has been selected
If a player can play multiple positions, check to see if the player is already selected to prevent being assigned twice in the same starting 11
Create an optimized starting 11
Place all remaining players into a queue which will account for substitutes ordered by overall rating
NOTE: For this project, user will have to manually input the players they want on their team

A player will have these characteristics:
Name
Position
Shooting Rating
Passing Rating
Defending Rating
Speed Rating
Physicality Rating
Goalkeeping Rating if keeper
Overall Rating

Features:
Feature 1: Management
Add players
Remove players
Edit player stats
Search for specific players
Display the current roster.

Feature 2: Generator
Select formation
Determine number of players needed for each position
Evaluate players 
Select best players from each position
Prevent duplicate players on the same team
Place remaining players into a substitute queue

Feature 3: Rankings
Players will be ranked by overall rating
Identify the strongest players in each position
Compare two or more players competing for the same position
If same ratings, use alphabet to determine the winner

Feature 4: Analysis
Calculate the team rating
Compare the average team ratings of different formations

Test Cases:
Adding a player : new player should appear in roster
Remove existing player : player disappears from roster
Search for a player : should identify the player and display that player’s information
Edit player stats: should update that players info
Generate 4-3-3 lineup
Generate 4-4-2 lineup
Two players with identical ratings : should handle both without errors
Not enough midfielders: should identify missing positions
Same player qualifies for multiple positions : player should only appear once
Compare 4-3-3 and 4-4-2 : should display both team ratings and help you choose the better one
Substitute selection: remaining players will be subs in a queue and be substituted if needed


Libraries
heapq: used for heap operations when raking players because I’ll be using max heap in order to rank the best players for the starting 11. I’ll need to simulate a max heap by storing negative overall ratings
collections: provides functionality for queues in order to get the next best players after the initial 11

Data Structures
Lists : store team roster, generated starting 11, and players’ positions
Dictionaries : used to store player information accessed by their names, stores required positions for each formation
Heaps : A max heap will be used to prioritize the highest rated players (negative ratings bc max heap)
Queues : will be used to manage the extra players who aren’t in the starting 11 and when a player needs to be replaced, we’ll be able to access the next best player


Classes:
Player Class
__init__() : initialize a player with name, position, and ratings
calc_overall() : calculate overall rating based on their attributes
display_player(): displays the player’s information and statistics

Team Class

__init__() : initializes an empty team roster
add_player() : add a new player
remove_player() : remove an existing player
search_player() : find a player using their name
display_roster() : display the current players on the team
sort_players() : sort players based on their overall ratings 

Formation Class
__init__() : initializes no formation because user has to pick
select_formation() : user will be able to choose a formation from two different options
get_positions() : we’ll need this to know how many and of what positions we need players for

Optimizer Class
generate_lineup() : selects the highest rated players from each position
calc_team_rating() : calculates average overall team rating from the starting 11
compare_formations() : compares the average ratings produced by different formations
display_lineup() : displays the current lineup of the best 11



Strengths
I expect this project to serve as an accurate way of being able to form a squad of 11 best players to use when trying to win against another team. I expect it will manage players, the team roster, and different formations to see which combinations work the best.

Weaknesses
Player ratings are up to the user. For example, the user can create their own player or search up the ratings of an existing player which could allow for overpowered teams. There are a lot of things that account for a best starting 11 like chemistry, injuries, and tactical strategies that this project doesn’t account for. Another weakness is that currently, the user has to manually input players and their ratings.


Improvements
This could be improved by adding a lot more detailed player stats, additional formations, team chemistry calculations, and more advanced optimization techniques that we haven’t learned yet. Also, we could improve time management by having more players ready to be used instead of manually typing in all of them.
