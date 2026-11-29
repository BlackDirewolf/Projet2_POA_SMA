import math
from robot import Robot, REFUSE

class Manager():
    def __init__(self,name,grid,commands,delivery_robots):
        self.name = name
        self.grid = grid
        self.commands = commands
        self.delivery_robots = delivery_robots
        self.trace = []                                     

    def log(self,sender,receiver,msg_type,content=""):
        self.trace.append(f"{sender} -> {receiver} : {msg_type} {content}".rstrip())

    def save_trace(self,path):
        with open(path,"w",encoding="utf-8") as f:
            f.write("\n".join(self.trace) + "\n")
    
    def set_grid(self):
        for robot in self.delivery_robots:
            robot.grid_info[0] = len(self.grid) 
            robot.grid_info[1] = len(self.grid[0])

    def do_delivery(self,robot_index):
        return self.delivery_robots[robot_index].do_delivery()
        
    def sort_proposals(self,proposals):
        for i in range(len(proposals)):
            for j in range(len(proposals)-1):
                if(proposals[j][0] > proposals[j+1][0]):
                    proposals[j],proposals[j+1] = proposals[j+1], proposals[j]

    def propose_delivery(self,command):
        proposals = []                                      
        for i, robot in enumerate (self.delivery_robots):
            self.log(self.name, robot.name, "cfp", str(command))
            robot_offer  = robot.announce_cost(command)
            if( robot_offer != REFUSE and robot_offer > 0):
                self.log(robot.name, self.name, "proposal", f"offer = {robot_offer}")
                proposals.append([robot_offer, i])
            else:
                self.log(robot.name, self.name, "refused")

        self.sort_proposals(proposals)
        while(len(proposals) > 0):
            robot_index = proposals[0][1]
            robot = self.delivery_robots[robot_index]
            self.log(self.name, robot.name, "accept-proposal", f"payment = {proposals[0][0]}")
            if(self.do_delivery(robot_index)):
                self.log(robot.name, self.name, "inform", f"delivery done, real cost = {robot.true_cost}")
                self.pay_robot(robot_index, proposals[0][0])
                for p in proposals[1:]:                       
                    self.log(self.name, self.delivery_robots[p[1]].name, "reject-proposal")
                return True
            self.log(robot.name, self.name, "failure", "Task reassigned")   
            proposals.pop(0)
            
        return False

    def start_work(self):
        for command in self.commands:
            self.propose_delivery(command)

    def pay_robot(self,index,payment):
        self.delivery_robots[index].receive_payment(payment)
        #self.delivery_robots[index].receive_payment(15)