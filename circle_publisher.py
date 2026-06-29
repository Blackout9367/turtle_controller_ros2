#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist

class CirclePublisher(Node):
    def __init__(self):
        super().__init__('circle_publisher_node')
        # Publisher to 'cmd_vel' topic with a queue size of 10
        self.publisher_ = self.create_publisher(Twist, '/cmd_vel', 10)
        
        # Timer to trigger the callback at 10 Hz (0.1 seconds interval)
        self.timer_period = 0.1  
        self.timer = self.create_timer(self.timer_period, self.timer_callback)
        self.get_logger().info('Circle Publisher Node has been started!')

    def timer_callback(self):
        msg = Twist()
        # Setting velocities as required by the assignment specs
        msg.linear.x = 0.2   # 0.2 m/s
        msg.angular.z = 0.5  # 0.5 rad/s
        
        self.publisher_.publish(msg)

def main(args=None):
    rclpy.init(args=args)
    node = CirclePublisher()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()
