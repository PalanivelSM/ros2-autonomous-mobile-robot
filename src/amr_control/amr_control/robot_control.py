import rclpy
from rclpy.node import Node


class RobotControl(Node):

     def __init__(self):
          super().__init("robot_control")
          #robot position 
          self.x = 0.0
          self.y = 0.0
          self.theta = 0.0  # heading angle
          self.v = 0.0  # linear velocity
          self.w = 0.0  # angular velocity

def main():
     # initialize ROS2
     rclpy.init()

     # Create Robotcontrol object
     node = RobotControl()

     #Keep the node running
     rclpy.spin(node)

     #Destroy the node
     node.destroy_node()

     # Shutdown ROS2
     rclpy.shutdown()

