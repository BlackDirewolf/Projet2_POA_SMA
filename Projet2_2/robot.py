import random

REFUSE = "refuse"  

def honest_offer(true_cost):
    return true_cost


STRATEGIES = {
    "honesty": honest_offer,
}


class Robot:
    def __init__(self, name, strategy, grid_info, dist_max=None):
        self.name = name
        self.strategy = strategy
        self.grid_info = grid_info      # [n, m] 
        self.dist_max = dist_max        

        self.cur_pos = [random.randint(0, grid_info[0] - 1),
                        random.randint(0, grid_info[1] - 1)]

        
        self.command = None             # dict {departure, arrival}
        self.true_cost = None           
        self.offer = None               # announced cost

        # Statistiques
        self.gain = 0
        self.total_cost = 0             # path really done
        self.deliveries = 0


    def estimate_path(self, command):
        dep, arr = command["departure"], command["arrival"]
        to_pickup = abs(self.cur_pos[0] - dep[0]) + abs(self.cur_pos[1] - dep[1])
        to_dropoff = abs(arr[0] - dep[0]) + abs(arr[1] - dep[1])
        return to_pickup + to_dropoff
    

    def announce_cost(self, command):
        cost = self.estimate_path(command)
        if self.dist_max is not None and cost > self.dist_max:
            return REFUSE
        offer = STRATEGIES[self.strategy](cost)
        self.command = command
        self.true_cost = cost
        self.offer = offer
        return offer

    def do_delivery(self):
        self.cur_pos = list(self.command["arrival"])
        self.total_cost += self.true_cost
        self.deliveries += 1
        return True

    def receive_payment(self, payment):
        self.gain += payment - self.true_cost
        self.command = self.true_cost = self.offer = None