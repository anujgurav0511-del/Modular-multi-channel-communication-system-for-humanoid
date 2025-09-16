import rclpy
from rclpy.node import Node
from std_msgs.msg import String

class WifiStub(Node):
    def __init__(self):
        super().__init__('wifi_stub')
        self.pub = self.create_publisher(String, 'wifi_channel', 10)
        self.timer = self.create_timer(2.0, self.timer_callback)

    def timer_callback(self):
        msg = String()
        msg.data = "WiFi channel active: sample data 192.168.1.1"
        self.get_logger().info(msg.data)
        self.pub.publish(msg)

def main(args=None):
    rclpy.init(args=args)
    node = WifiStub()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()
