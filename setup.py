from setuptools import find_packages, setup

package_name = 'student_xarm_control'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='Asher',
    maintainer_email='20147422@tafe.wa.edu.au',
    description='ROS 2 package for controlling an xArm using Pygame coordinates',
    license='MIT',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            'arm_subscriber = student_xarm_control.arm_subscriber:main',
            'pygame_publisher = student_xarm_control.pygame_publisher:main',
        ],
    },
)