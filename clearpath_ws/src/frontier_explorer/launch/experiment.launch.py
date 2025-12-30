from time import sleep
from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription, TimerAction, RegisterEventHandler, Shutdown, ExecuteProcess
from launch.event_handlers import OnProcessExit
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch_ros.actions import Node
from launch.substitutions import PathJoinSubstitution
from launch_ros.substitutions import FindPackageShare


def generate_launch_description():

    # ------------------------
    # Gazebo Simulation
    # ------------------------
    gazebo = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            PathJoinSubstitution([
                FindPackageShare("clearpath_gz"),
                "launch",
                "simulation.launch.py"
            ])
        ),
        launch_arguments={
            "rviz": "false",  # disable RViz
          
        }.items()
    )

    # ------------------------
    # SLAM
    # ------------------------
    slam = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            PathJoinSubstitution([
                FindPackageShare("clearpath_nav2_demos"),
                "launch",
                "slam.launch.py"
            ])
        ),
        launch_arguments={"use_sim_time": "true"}.items()
    )

    # # ------------------------
    # # Scan Throttle
    # # ------------------------
    scan_throttle = Node(
        package="topic_tools",
        executable="throttle",
        name="scan_throttle",
        arguments=[
            "messages",
            "/a200_0000/sensors/lidar2d_0/scan",
            "8.0",
            "/scan_throttled"
        ],
        parameters=[{"use_sim_time": True}],
        output="screen"
    )

    # ------------------------
    # Nav2
    # ------------------------
    nav2 = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            PathJoinSubstitution([
                FindPackageShare("clearpath_nav2_demos"),
                "launch",
                "nav2.launch.py"
            ])
        ),
        launch_arguments={"use_sim_time": "true"}.items()
    )

    # # ------------------------
    # # Frontier Explorer (delayed)
    # # ------------------------
    waypoint_runner = Node(
            package="frontier_explorer",
            executable="explore",
            name="frontier_explorer",
            parameters=[{"use_sim_time": True}],
            output="screen"
        )
    

    delayed_explorer = TimerAction(
        period=15.0,   # seconds (adjust if needed)
        actions=[waypoint_runner]
    )

    shutdown_event = RegisterEventHandler(
        OnProcessExit(
            target_action=waypoint_runner,
            on_exit=[
                # Kill any running Gazebo processes
                ExecuteProcess(
                    cmd=['pkill', '-f', 'gz'],
                    shell=True,
                    name='gazebo_kill'
                ),
                Shutdown()
            ]
        )
    )


    return LaunchDescription([
        gazebo,
        slam,
        scan_throttle,
        nav2,
        delayed_explorer,
        shutdown_event
    ])
