import rclpy
from rclpy.node import Node
from std_msgs.msg import String

class LPDStub(Node):
    def __init__(self):
        super().__init__('lpd_stub')
        self.pub = self.create_publisher(String, 'lpd_channel', 10)
        self.timer = self.create_timer(2.0, self.timer_callback)

    def timer_callback(self):
        msg = String()
        msg.data = "LPD channel active: 433 MHz test packet"
        self.get_logger().info(msg.data)
        self.pub.publish(msg)

def main(args=None):
    rclpy.init(args=args)
    node = LPDStub()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()
