from reachy_mini import ReachyMini
from reachy_mini.utils import create_head_pose
import numpy as np

with ReachyMini() as mini:
    print("Connected to Reachy Mini!")

    # Make sure the motors actually have torque before commanding moves
    print("Enabling motors...")
    mini.enable_motors()

    # Pop the head up
    print("Popping head up...")
    mini.goto_target(
        head=create_head_pose(z=20, mm=True, degrees=True),
        duration=0.6,
    )

    # Wiggle the antennas
    print("Wiggling antennas...")

    inside_angle = 15
    outside_angle = 45
    for _ in range(3):
        mini.goto_target(antennas=np.deg2rad([inside_angle, -inside_angle]), duration=0.25)
        mini.goto_target(antennas=np.deg2rad([-outside_angle, outside_angle]), duration=0.25)

    mini.goto_target(antennas=np.deg2rad([0, 0]), duration=0.3)

    # Head back down to neutral
    print("Settling back down...")
    mini.goto_target(
        head=create_head_pose(z=0, mm=True, degrees=True),
        duration=0.6,
    )

    print("Done!")
