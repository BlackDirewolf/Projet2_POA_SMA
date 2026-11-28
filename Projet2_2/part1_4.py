import sys
import random
from manager import Manager
from robot import Robot

# --- Parameters
WIDTH = 13
HEIGHT = 1
NB_ROBOTS = 2
NB_DELIVERIES = 2




def create_grid(height,width):
    return [["."] * width for i in range(height)]








def main(argv):                   

    grid = create_grid(HEIGHT,WIDTH)
    robots = [Robot(f"R{i}", "honesty", [HEIGHT,WIDTH]) for i in range(NB_ROBOTS)]
    robots2 = [Robot(f"R{i}.2", "honesty", [HEIGHT,WIDTH]) for i in range(NB_ROBOTS)]
    robots[0].cur_pos = robots2[0].cur_pos = [0,6]
    robots[1].cur_pos = robots2[1].cur_pos = [0,9]
    
    commands = []
    
    commands.append({"departure": [0,7], "arrival": [0,12]})
    commands.append({"departure": [0,4], "arrival": [0,3]})

    commands2 = commands.copy()
    commands2[0], commands2[1] = commands2[1], commands2[0]
    
    
    chief = Manager("Manager1", grid, commands, robots)
    chief2 = Manager("Manager2", grid, commands2, robots2)

    

    chief.start_work()
    chief2.start_work()


    print("Mesures Manager 1 :")
    print(f"  livraisons effectuées : {sum(r.deliveries for r in robots)} / {NB_DELIVERIES}")
    print(f"  coût total            : {sum(r.total_cost for r in robots)}")
    for r in robots:
        print(f"  {r.name} ({r.strategy}) : {r.deliveries} livraisons, coût {r.total_cost}, gain {r.gain}")


    print("Mesures Manager 2 :")
    print(f"  livraisons effectuées : {sum(r.deliveries for r in robots2)} / {NB_DELIVERIES}")
    print(f"  coût total            : {sum(r.total_cost for r in robots2)}")
    for r in robots2:
        print(f"  {r.name} ({r.strategy}) : {r.deliveries} livraisons, coût {r.total_cost}, gain {r.gain}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))

