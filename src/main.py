import glm
import sounddevice as sd
import threading

from acoustics.motor import MotorSound
from physics.trajectory import Trajectory
from physics.units_translator import UnitsTranslator
from visualization.engine import GraphicsEngine

AUDIO_RATE = 44100
AUDIO_BLOCK = 256
AUDIO_CHANNELS = 2

INITIAL_HEIGHT = 8500
INITIAL_MACH = 0.95
INITIAL_POSITION = (5000, 100, -500)
INITIAL_ACCELERATION = 0
INITIAL_ATTACK_ANGLE = 10

FRAME_RATE = 120
STEP = 1 / FRAME_RATE

motor = MotorSound(duration=AUDIO_BLOCK / AUDIO_RATE)
first_call = True

stream_loaded = threading.Event()

def audio_callback(outdata, frames, time_info, status):
    global first_call

    if first_call:
        first_call = False
        stream_loaded.set()

    outdata[:] = motor.generate()


def main():

    # --- MAIN VARIABLES DECLARATIONS --- #
    velocity = UnitsTranslator.calculate_velocity_from_mach(INITIAL_HEIGHT, INITIAL_MACH)
    mach = INITIAL_MACH
    position = INITIAL_POSITION
    acceleration = INITIAL_ACCELERATION

    # Initialize te camera position to an empty glm3 vector.
    camera_position = glm.vec3(0, 0, 0)
    distance_to_concorde = Trajectory.calculate_distance_gl3vectors(position, camera_position)

    # Declaration of the GraphicsEngine.
    video_engine = GraphicsEngine(FRAME_RATE)

    # Set position of the Concorde.
    video_engine.concorde.setPosition(glm.vec3(position))
    
    print(f"The calculated distance is: {distance_to_concorde}")

    # Declare the Audio Stream.
    with sd.OutputStream(samplerate=AUDIO_RATE, blocksize=AUDIO_BLOCK,
                         channels=AUDIO_CHANNELS, callback=audio_callback) as stream:

        ready = stream_loaded.wait(timeout=2.0)
        print(f"Audio Stream Ready: {ready} | Stimated Latency: {stream.latency}")

        # The Engine Class controls the i/o for closing the application. That's why we depend on this loop.
        while video_engine.is_running:
            video_engine.handle_events()
            video_engine.update()

            position = Trajectory.calculate_next_position(
                position, velocity, INITIAL_ACCELERATION, INITIAL_ATTACK_ANGLE, STEP
            )

            video_engine.concorde.setPosition(position)

            # --- ADDING THE SPEED, ACCELERATION AND POSITION VARIABLES TO THE SCREEN.
            video_engine.add_text(f"Position: {position}")
            video_engine.add_text(f"Speed: {round(velocity, 3)}")

            try:
                mach = UnitsTranslator.calculate_mach_from_velocity(position.y, velocity)
                video_engine.add_text(f"Mach: {round(mach, 3)}")
            except ValueError:
                video_engine.add_text("Mach: N/A")

            video_engine.add_text(f"Acceleration: {acceleration}")

            video_engine.render()

        video_engine.quit()

if __name__ == "__main__":
    main()