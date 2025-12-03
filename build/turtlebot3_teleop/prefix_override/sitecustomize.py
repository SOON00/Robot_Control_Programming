import sys
if sys.prefix == '/usr':
    sys.real_prefix = sys.prefix
    sys.prefix = sys.exec_prefix = '/home/soon/Robot_Control_Programming/install/turtlebot3_teleop'
