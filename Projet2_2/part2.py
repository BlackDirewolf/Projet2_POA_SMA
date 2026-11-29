import sys
import random
from manager import Manager
from robot import Robot

# --- Parameters
HEIGHT = 15
WIDTH = 15
NB_ROBOTS = 6
NB_DELIVERIES = 30
DEFAULT_SEED = 42
DIST_MAX = 20


def create_grid(height,width):
    return [["."] * width for i in range(height)]


def show_grid(grid, robots):
    counts = {}
    for r in robots:
        key = (r.cur_pos[0], r.cur_pos[1])
        counts[key] = counts.get(key, 0) + 1
    for y in range(len(grid)):
        line = ""
        for x in range(len(grid[0])):
            n = counts.get((y, x), 0)
            line += "." if n == 0 else ("R" if n == 1 else str(n))
            line += " "
        print(line)
    print()


def random_cell():
    return [random.randint(0, HEIGHT - 1), random.randint(0, WIDTH - 1)]


def create_commands(n):
    commands = []
    for i in range(n):
        departure = random_cell()
        arrival = random_cell()
        while (arrival == departure):        
            arrival = random_cell()
        commands.append({"departure": departure, "arrival": arrival})
    return commands


def main(argv):
    seed = DEFAULT_SEED
    random.seed(seed)                       

    grid = create_grid(HEIGHT, WIDTH)

    # robots = [Robot(f"R{i}", "honesty", [HEIGHT,WIDTH],DIST_MAX) for i in range(0,3)] + \
    #     [Robot(f"R{i}", "changing", [HEIGHT,WIDTH],DIST_MAX) for i in range(3,6)]

    robots = [Robot(f"R{i}", "honesty", [HEIGHT,WIDTH],DIST_MAX) for i in range(0,3)] + \
            [Robot(f"R{i}", "greedy", [HEIGHT,WIDTH],DIST_MAX) for i in range(3,4)] + \
            [Robot(f"R{i}", "optimistic", [HEIGHT,WIDTH],DIST_MAX) for i in range(4,5)] + \
            [Robot(f"R{i}", "changing", [HEIGHT,WIDTH],DIST_MAX) for i in range(5,6)]

    
    commands = create_commands(NB_DELIVERIES)
    chief = Manager("Manager1", grid, commands, robots)

    print(f"seed={seed} grille={HEIGHT}x{WIDTH} robots={NB_ROBOTS} livraisons={NB_DELIVERIES}\n")
    print("Positions de départ :")
    show_grid(grid, robots)

    chief.start_work()

    
    chief.save_trace(f"{argv[1]}.txt")

    print("Positions finales :")
    show_grid(grid, robots)

    print("Mesures :")
    print(f"  livraisons effectuées : {sum(r.deliveries for r in robots)} / {NB_DELIVERIES}")
    print(f"  coût total            : {sum(r.total_cost for r in robots)}")
    for r in robots:
        print(f"  {r.name} ({r.strategy}) : {r.deliveries} livraisons, coût {r.total_cost}, pannes {r.failures} , gain {r.gain}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))

