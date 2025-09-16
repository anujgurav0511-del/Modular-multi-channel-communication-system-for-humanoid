import rclpy
from rclpy.node import Node
from std_msgs.msg import String

class ChannelSelector(Node):
    def __init__(self):
        super().__init__('channel_selector')
        self.declare_parameter('active_channel', 'wifi')
        self.subscription = None
        self.last_channel = None
        # set initial channel
        self.set_channel()
        # periodically re-check parameter (so you can change it via ros2 param set)
        self.create_timer(2.0, self.set_channel)

    def set_channel(self):
        try:
            channel = self.get_parameter('active_channel').get_parameter_value().string_value
        except Exception:
            channel = 'wifi'

        if channel == self.last_channel:
            return  # no change

        # destroy old subscription (if any)
        if self.subscription:
            try:
                self.destroy_subscription(self.subscription)
            except Exception:
                pass
            self.subscription = None

        topic_map = {
            'wifi': 'wifi_channel',
            'gps': 'gps_channel',
            'sat': 'sat_channel',
            'lpd': 'lpd_channel'
        }

        if channel in topic_map:
            topic = topic_map[channel]
            self.subscription = self.create_subscription(String, topic, self.listener_callback, 10)
            self.get_logger().info(f"Switched to channel: {channel} (listening to {topic})")
            self.last_channel = channel
        else:
            self.get_logger().warn(f"Unknown channel parameter: '{channel}'. Valid: {list(topic_map.keys())}")

    def listener_callback(self, msg):
        self.get_logger().info(f"[{self.last_channel}] Received: {msg.data}")

def main(args=None):
    rclpy.init(args=args)
    node = ChannelSelector()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()
