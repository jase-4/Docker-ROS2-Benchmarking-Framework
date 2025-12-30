import rclpy
from rclpy.node import Node
from rclpy.action import ActionClient
from nav2_msgs.action import NavigateToPose
from geometry_msgs.msg import PoseStamped
from nav_msgs.msg import Odometry, Path
import json
import time
import os
import math

WAYPOINTS = [
    (0.5, 0.5),
    (2.5, 0.0),
    (5.5, 5.5),
    (-4.5, 4.5),
    # (-7.0, -6.0),
    # (6.0, -6.0),
    # (0.5, -0.5),
]

class WaypointRunner(Node):
    def __init__(self, test_id_arg=None):
        super().__init__('waypoint_runner')

        base_id = test_id_arg or os.environ.get('TEST_ID', 'unknown_test')
        timestamp = int(time.time())
        self.test_id = f"{base_id}_{timestamp}"
        
        self.start_time = time.time()
        self.waypoints_reached = 0
        self.total_distance = 0.0
        self.last_pose = None
        self.path_points = []
        self.planned_distance = 0.0
        self.current_wp = 0

        self.results_dir = '/root/results'
        os.makedirs(self.results_dir, exist_ok=True)

        self._client = ActionClient(self, NavigateToPose, 'a200_0000/navigate_to_pose')

        self.create_subscription(Odometry, '/a200_0000/platform/odom', self.odom_callback, 10)
        self.create_subscription(Path, '/a200_0000/plan', self.plan_callback, 10)

        self.get_logger().info(f'Test ID: {self.test_id}')
        self.get_logger().info('Waiting for Nav2 action server...')
        self._client.wait_for_server()
        self.get_logger().info('Nav2 action server ready')

        self.send_next_waypoint()

    def odom_callback(self, msg):
        current_pose = msg.pose.pose.position
        if self.last_pose:
            dx = current_pose.x - self.last_pose.x
            dy = current_pose.y - self.last_pose.y
            self.total_distance += math.sqrt(dx**2 + dy**2)
        self.last_pose = current_pose
        self.path_points.append({
            'x': current_pose.x, 
            'y': current_pose.y, 
            'timestamp': time.time()
        })

    def plan_callback(self, msg):
        """Capture planned path distance from Nav2"""
        if len(msg.poses) > 1:
            distance = 0.0
            for i in range(len(msg.poses) - 1):
                p1 = msg.poses[i].pose.position
                p2 = msg.poses[i + 1].pose.position
                dx = p2.x - p1.x
                dy = p2.y - p1.y
                distance += math.sqrt(dx**2 + dy**2)
            self.planned_distance = distance
            self.get_logger().debug(f'Plan distance: {distance:.2f}m')

    def calculate_straight_line_distance(self):
        """Calculate total straight-line distance between all waypoints"""
        total = 0.0
        for i in range(len(WAYPOINTS) - 1):
            x1, y1 = WAYPOINTS[i]
            x2, y2 = WAYPOINTS[i + 1]
            distance = math.sqrt((x2 - x1)**2 + (y2 - y1)**2)
            total += distance
        return total

    def send_next_waypoint(self):
        if self.current_wp >= len(WAYPOINTS):
            self.get_logger().info('All waypoints completed!')
            self.save_metrics(success=True)
            rclpy.shutdown()
            return

        x, y = WAYPOINTS[self.current_wp]
        goal = NavigateToPose.Goal()
        goal.pose = PoseStamped()
        goal.pose.header.frame_id = 'map'
        goal.pose.header.stamp = self.get_clock().now().to_msg()
        goal.pose.pose.position.x = x
        goal.pose.pose.position.y = y
        goal.pose.pose.orientation.w = 1.0

        self.get_logger().info(f'Sending waypoint {self.current_wp + 1}/{len(WAYPOINTS)}: ({x:.2f}, {y:.2f})')
        send_goal_future = self._client.send_goal_async(
            goal, 
            feedback_callback=self.feedback_callback
        )
        send_goal_future.add_done_callback(self.goal_response_callback)

    def goal_response_callback(self, future):
        goal_handle = future.result()
        if not goal_handle.accepted:
            self.get_logger().error('Goal rejected by Nav2')
            self.save_metrics(success=False)
            rclpy.shutdown()
            return
        
        self.get_logger().info('Goal accepted by Nav2')
        result_future = goal_handle.get_result_async()
        result_future.add_done_callback(self.result_callback)

    def result_callback(self, future):
        status = future.result().status
        if status == 4:  # SUCCEEDED
            self.get_logger().info(f'✓ Waypoint {self.current_wp + 1} reached')
            self.waypoints_reached += 1
        else:
            self.get_logger().warn(f'✗ Waypoint {self.current_wp + 1} failed (status={status})')
            self.save_metrics(success=False)
            rclpy.shutdown()
            return

        self.current_wp += 1
        self.send_next_waypoint()

    def feedback_callback(self, feedback_msg):
        distance = feedback_msg.feedback.distance_remaining
        self.get_logger().debug(f'Distance remaining: {distance:.2f}m')

    def save_metrics(self, success):
        end_time = time.time()
        
        # Calculate straight-line distance (optimal path)
        straight_line_distance = self.calculate_straight_line_distance()
        
        # Calculate path efficiency (closer to 1.0 = more efficient)
        path_efficiency = (straight_line_distance / self.total_distance 
                          if self.total_distance > 0 else 0)
        
        metrics = {
            'test_id': self.test_id,
            'timestamp': time.ctime(),
            'success': success,
            'total_waypoints': len(WAYPOINTS),
            'waypoints_reached': self.waypoints_reached,
            'completion_time': end_time - self.start_time,
            'distance_traveled': self.total_distance,
            'straight_line_distance': straight_line_distance,
            'planned_distance': self.planned_distance,  # From Nav2 (for comparison)
            'path_efficiency': path_efficiency,  # 0.0 to 1.0 (0% to 100%)
            'num_path_points': len(self.path_points),
            'path': self.path_points
        }
        
        output_file = f"{self.results_dir}/metrics_{self.test_id}.json"
        with open(output_file, 'w') as f:
            json.dump(metrics, f, indent=2)
        
        # Log summary
        self.get_logger().info('='*60)
        self.get_logger().info(f'Test Complete: {self.test_id}')
        self.get_logger().info(f'Success: {success}')
        self.get_logger().info(f'Waypoints: {self.waypoints_reached}/{len(WAYPOINTS)}')
        self.get_logger().info(f'Time: {metrics["completion_time"]:.2f}s')
        self.get_logger().info(f'Distance: {self.total_distance:.2f}m (optimal: {straight_line_distance:.2f}m)')
        self.get_logger().info(f'Path Efficiency: {path_efficiency*100:.1f}%')
        self.get_logger().info(f'Metrics saved to {output_file}')
        self.get_logger().info('='*60)


def main():
    rclpy.init()
    node = WaypointRunner()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        node.get_logger().warn('Interrupted by user')
        node.save_metrics(success=False)
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()