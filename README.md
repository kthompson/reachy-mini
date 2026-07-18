# reachy-mini-hello

Small Python scripts for controlling a wireless Reachy Mini robot, built with
the [`reachy_mini`](https://github.com/pollen-robotics/reachy_mini) SDK.

## Setup

Requires Python 3.10+ (the SDK does not support 3.9).

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

Make sure your Reachy Mini is powered on and connected to the same Wi-Fi
network as your computer. The daemon runs automatically on the robot; the
SDK connects to it over the network (`reachy-mini.local` by default).

## Scripts

- **`hello.py`** — connects, enables the motors, pops the head up, wiggles
  the antennas, then settles back to neutral.
- **`react_to_sound.py`** — a simple "aware" idle behavior:
  - Antennas twitch proportionally to how loud the room is.
  - The head tracks and follows the closest detected face via the camera
    (`start_head_tracking()`), with the body rotating in to help
    (`automatic_body_yaw=True`) once the head alone can't turn far enough.

  Run it and Ctrl+C to stop:

  ```bash
  python react_to_sound.py
  ```
