# Full Name:Ahmed Hussein

home_team = "Lions"
away_team = "Eagles"
home_goals = 0
away_goals = 0
possession = 52.5
is_finished = False
man_of_match = None

print(home_team, type(home_team))
print(home_goals, type(home_goals))
print(possession, type(possession))
print(is_finished, type(is_finished))
print(man_of_match, type(man_of_match))

home_goals = home_goals + 1
print("Goal! Lions", home_goals, "Eagles", away_goals)

away_goals = away_goals + 1
print("Goal! Lions", home_goals, "Eagles", away_goals)

home_goals = home_goals + 1
print("Goal! Lions", home_goals, "Eagles", away_goals)

possession = possession - 4.5
print("possession:", possession)

is_finished = True
man_of_match = "Omar"
print(is_finished, man_of_match, type(man_of_match))

fans_text = "12500"
fans = int(fans_text) + 500
print(fans)

print("Final score: " + str(home_goals) + " - " + str(away_goals))

print(int(52.9))
print("Lions scored " + str(home_goals))