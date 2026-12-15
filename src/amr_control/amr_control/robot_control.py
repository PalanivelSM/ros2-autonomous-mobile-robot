import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist


class RobotControl(Node):

    def __init__(self):
        super().__init__("robot_control")

        # Robot position
        self.x = 0.0
        self.y = 0.0
        self.theta = 0.0

        # Robot velocity
        self.v = 0.0
        self.w = 0.0

        # Velocity command subscriber
        self.subscription = self.create_subscription(
            Twist,
            "/cmd_vel",
            self.cmd_vel_callback,
            10
        )

        self.get_logger().info("Robot control node started")

    def cmd_vel_callback(self, msg):

        # Receive velocity commands
        self.v = msg.linear.x
        self.w = msg.angular.z

        # Display received velocity
        self.get_logger().info(
            f"Linear velocity: {self.v:.2f} m/s, "
            f"Angular velocity: {self.w:.2f} rad/s"
        )


def main():
    rclpy.init()

    node = RobotControl()

    try:
        rclpy.spin(node)

    except KeyboardInterrupt:
        pass

    finally:
        node.destroy_node()
        rclpy.try_shutdown()


if __name__ == "__main__":
    main()
