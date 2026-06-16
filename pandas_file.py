import pandas as pd

players = {
    "players": ["Ronaldo","Virat","Rohit","Messi"],
    "goals" : [7,8,9,4]
}

df = pd.DataFrame(players)
print(df)
print(df["goals"].sum )
print(df[df["goals"] > 5])                    


