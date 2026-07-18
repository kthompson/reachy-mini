import time

import numpy as np

from reachy_mini import ReachyMini

MAX_ANTENNA_DEG = 30
VOLUME_TO_ANTENNA_SCALE = 150  # tune this: higher = more twitchy


def rms_volume(samples: np.ndarray) -> float:
    return float(np.sqrt(np.mean(np.square(samples))))


def main() -> None:
    with ReachyMini(automatic_body_yaw=True) as mini:
        print("Connected to Reachy Mini!")
        mini.enable_motors()

        mini.media.start_recording()
        mini.start_head_tracking()  # daemon-side face detection; turns the head to follow the closest face
        print("Listening and watching for faces... Ctrl+C to stop.")

        next_debug_print = 0.0

        try:
            while True:
                # Antennas react to how loud it is right now
                sample = mini.media.get_audio_sample()
                if sample is not None:
                    volume = rms_volume(sample)
                    angle = min(volume * VOLUME_TO_ANTENNA_SCALE, MAX_ANTENNA_DEG)
                    mini.set_target(antennas=np.deg2rad([angle, -angle]))

                    now = time.time()
                    if now >= next_debug_print:
                        next_debug_print = now + 0.5
                        face = mini.get_tracked_face()
                        print(f"volume={volume:.4f} antenna_angle={angle:.1f}deg face={face}", flush=True)

                time.sleep(0.02)
        except KeyboardInterrupt:
            print("\nStopping...")
        finally:
            mini.stop_head_tracking()
            mini.media.stop_recording()
            mini.goto_target(antennas=[0.0, 0.0], duration=1.0)
            print("Done!")


if __name__ == "__main__":
    main()
