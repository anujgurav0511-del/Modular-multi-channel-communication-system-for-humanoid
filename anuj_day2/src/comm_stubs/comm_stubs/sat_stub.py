import rclpy
from rclpy.node import Node
from std_msgs.msg import String

class SatStub(Node):
    def __init__(self):
        super().__init__('sat_stub')
        self.pub = self.create_publisher(String, 'sat_channel', 10)
        self.timer = self.create_timer(2.0, self.timer_callback)

    def timer_callback(self):
        msg = String()
        msg.data = "Satellite channel active: Downlink 2.2GHz, SNR=12dB"
        self.get_logger().info(msg.data)
        self.pub.publish(msg)

def main(args=None):
    rclpy.init(args=args)
    node = SatStub()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()
