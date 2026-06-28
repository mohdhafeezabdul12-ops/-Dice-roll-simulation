import numpy as np
import matplotlib.pyplot as plt

stay_wins = 0
switch_wins = 0
for i in range(10000):
    car_door = np.random.randint(0, 3)
    player_pick = np.random.randint(0, 3)
    
    doors = [0,1,2]
    available_for_monty = [d for d in doors if d != car_door and d!= player_pick]
    monty_opens = np.random.choice(available_for_monty)
    
    switch_doors = [ d for d in doors if d !=player_pick and d != monty_opens][0]
    
    if player_pick == car_door: 
        stay_wins += 1
    
    if switch_doors == car_door:
        switch_wins += 1
        
stay_rate = stay_wins / 10000
switch_rate = switch_wins / 10000

print(f"The stay win rate is : {stay_rate:.4f}")
print(f"The switch win rate is : {switch_rate:.4f}")

bars = ["Stay", "Switch"]
heights = [stay_rate, switch_rate]
plt.bar(bars, heights)
plt.xlabel("Strategy")
plt.ylabel("Win Rate")
plt.title("Monty Hall: Stay vs Switch")
plt.savefig("Monty hall")
plt.show()