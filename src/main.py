import glm
import sounddevice as sd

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


def audio_callback(outdata, frames, time_info, status):
    if status:
        print(status, flush=True)
    outdata[:] = motor.generate()


def main():
    velocity = UnitsTranslator.calculate_velocity_from_mach(INITIAL_HEIGHT, INITIAL_MACH)
    position = INITIAL_POSITION
    
    print("Velocidad inicial:", velocity)

    with sd.OutputStream(samplerate=AUDIO_RATE, blocksize=AUDIO_BLOCK,
                         channels=AUDIO_CHANNELS, callback=audio_callback):
        engine = GraphicsEngine(FRAME_RATE)

        engine.concorde.setPosition(glm.vec3(position))

        while engine.is_running:
            engine.handle_events()
            engine.update()

            position = Trajectory.calculate_next_position(
                position, velocity, INITIAL_ACCELERATION, INITIAL_ATTACK_ANGLE, STEP
            )

            engine.concorde.setPosition(position)
            engine.render()

        engine.quit()


if __name__ == "__main__":
    main()