import rclpy
from rclpy.node import Node
from std_msgs.msg import String
import random
import json

class TelemetryPublisher(Node):
    def __init__(self):
        super().__init__('telemetry_publisher')
        self.publisher_ = self.create_publisher(String, 'telemetry', 10)
        timer_period = 2.0  # publish every 2 seconds
        self.timer = self.create_timer(timer_period, self.publish_data)

    def publish_data(self):
        data = {
            "temperature": round(random.uniform(20, 30), 2),
            "humidity": round(random.uniform(40, 60), 2),
            "motion": random.choice([True, False]),
            "sound": round(random.uniform(30, 90), 2)
        }
        msg = String()
        msg.data = json.dumps(data)
        self.publisher_.publish(msg)
        self.get_logger().info(f'Publishing: {msg.data}')

def main(args=None):
    rclpy.init(args=args)
    node = TelemetryPublisher()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()
