import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist
from nav_msgs.msg import Odometry

class SwarmNode(Node):
    """
    ROS2 Node integration for SwarmXplorer agents, bridging decentralized
    algorithmic controllers with hardware/simulation communication interfaces.
    """
    def __init__(self, agent_id):
        super().__init__(f'swarm_node_{agent_id}')
        self.agent_id = agent_id
        self.publisher = self.create_publisher(Twist, f'/agent_{agent_id}/cmd_vel', 10)
        self.subscription = self.create_subscription(
            Odometry,
            f'/agent_{agent_id}/odom',
            self.odom_callback,
            10
        )
        self.current_position = None

    def odom_callback(self, msg):
        self.current_position = (
            msg.pose.pose.position.x,
            msg.pose.pose.position.y
        )

    def publish_velocity(self, linear, angular):
        twist = Twist()
        twist.linear.x = float(linear)
        twist.angular.z = float(angular)
        self.publisher.publish(twist)

def main(args=None):
    rclpy.init(args=args)
    node = SwarmNode(agent_id=1)
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
