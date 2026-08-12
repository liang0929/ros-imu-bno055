from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():
    return LaunchDescription([
        Node(
            package='imu_bno055',
            executable='bno055_i2c_node',
            name='imu_node',
            namespace='imu',
            output='screen',
            parameters=[
                {'device': '/dev/i2c-7'},
                {'address': 40},   # 0x28
                {'frame_id': 'imu_link'}
            ],
            respawn=True,
            respawn_delay=2
        )
    ])

