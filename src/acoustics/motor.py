from dsp.audio_engine import Sound
import numpy as np

class MotorSound:
    """
        Class dedicated to convert a white noise wave into a motor sound.
        TODO: Change the sound as acceleration changes. Implement distance and Doppler Effect.
    """

    def __init__(self, duration, acceleration=0, distance=0):
        """
            Constructor.
            Args:
                duration: duration in seconds of the motor sound.
                acceleration: acceleration value of the aircraft.
        """
        self.duration = duration
        self.acceleration = acceleration
        self.distance = distance
        self.sound = Sound()

    def generate(self):
        """
        Generates the motor sound applying filters to a white noise wave.
        

        Returns:
            motor: numpy array containing the sound.
        """
        white_noise = self.sound.generate_white_noise(durationSeconds=self.duration)

        # Add a Band EQ between 0 and 3000 hz.
        motor = self.sound.apply_peaking_eq(white_noise, 200, 7.5, 0.20)

        # Add an extra small peak at 100Hz.
        motor = self.sound.apply_peaking_eq(motor, 100, 5, 5)

        # Highpass from 3500Hz.
        motor = self.sound.apply_lowPass(motor, 3500, 1)

        # Parse to stereo if needed.
        if motor.ndim == 1:
            motor = np.column_stack((motor, motor))

        return motor