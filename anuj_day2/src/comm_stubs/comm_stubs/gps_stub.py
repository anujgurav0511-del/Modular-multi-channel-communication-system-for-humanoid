import rclpy
from rclpy.node import Node
from std_msgs.msg import String

class GPSStub(Node):
    def __init__(self):
        super().__init__('gps_stub')
        self.pub = self.create_publisher(String, 'gps_channel', 10)
        self.timer = self.create_timer(2.0, self.timer_callback)

    def timer_callback(self):
        msg = String()
        msg.data = "GPS channel active: Lat=19.0760, Lon=72.8777"
        self.get_logger().info(msg.data)
        self.pub.publish(msg)

def main(args=None):
    rclpy.init(args=args)
    node = GPSStub()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()
