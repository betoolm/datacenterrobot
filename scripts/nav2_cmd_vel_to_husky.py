#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist

class CmdVelBridge(Node):
    def __init__(self):
        super().__init__('nav2_cmd_vel_to_husky')
        self.pub = self.create_publisher(Twist, '/husky2/joy_teleop/cmd_vel', 10)
        self.sub = self.create_subscription(Twist, '/cmd_vel', self.cb, 10)
        self.get_logger().info('Bridging /cmd_vel -> /husky2/joy_teleop/cmd_vel with safety limits')

    def cb(self, msg):
        out = Twist()

        # Very conservative speed limits for first Nav2 test
        out.linear.x = max(min(msg.linear.x, 0.08), -0.05)
        out.linear.y = 0.0
        out.linear.z = 0.0

        out.angular.x = 0.0
        out.angular.y = 0.0
        out.angular.z = max(min(msg.angular.z, 0.20), -0.20)

        self.pub.publish(out)

def main():
    rclpy.init()
    node = CmdVelBridge()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
