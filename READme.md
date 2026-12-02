# <your package name>
It is a pygame publishers that displays the x, y coordinatea and displays them on the window. it then publishers them to a subscriber that turns them into positions for the xArm.

## Overview
UML class diagram (xarm_toolkit) and sequence diagram (click → topic → arm).
![alt text](image.png)
<video controls src="Arm.mov" title="Title"></video>
## Prerequisites
The following software and hardware are required:

## Software
Ubuntu 24.04, WSL2 or a Linux virtual machine.
ROS 2 Jazzy.
Python 3.
pip.
colcon.
Pygame.
xArm Python SDK.
HIDAPI.
## Hardware
UFactory xArm robotic arm.
xArm USB/HID connection.
For WSL2 users, USB device access may require usbipd-win to attach the xArm USB device to the Linux environment.

A suitable udev rule may also be required to configure USB device permissions.

## Installation
    pip install -e ".[mock,dev]"           # xarm_toolkit
    colcon build --packages-select <your_ros2_package>
    source install/setup.bash

## Running
Terminal 1: ros2 run <pkg> xarmsubscriber.py
Terminal 2: ros2 run <pkg> pygamepublisher.py
Terminal 3: ros2 node list / ros2 topic echo /target_xy

## Testing
pytest -v   (no hardware required — explain why)

## Demo


## Licence
Your licence choice + licences of bundled dependencies it is liscend under the MIT License and the
dpendiecieas are as follows