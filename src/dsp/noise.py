import numpy as np

class SoundGenerator: 
    """
        Class delegated to the generation of noise and waves.
    """

    def generate_white_noise(self, durationSeconds, mean = 0, std_deviation = 0.1):
        """
            Generates a white noise wave of the desired lenght plucking values from a normal distribution.
            Args:
                durationSeconds: duration of the wave in seconds.
                mean, std_deviation: parameters of the Normal Distribution.
            Returns:
                array: numpy array containing the white noise 
                (with a high pass aplied at 20Hz and a low pass in 20000, to clear headroom and remove unwanted frequencies).
            Throws:
                ValueError: if the duration is less or equal than 0.
        """
        if durationSeconds <= 0: 
            raise ValueError("ERROR (generate_white_noise): The duration is less or equal than 0.")

        num_samples = int(self.samplerate * durationSeconds)

        # Generate the values using a normal distribution.
        array = np.random.normal(mean, std_deviation, num_samples)

        # Basic filtering. High and Low pass filters around the audible spectrum.
        array = self.apply_highPass(array, 20, 4)
        array = self.apply_lowPass(array, 20000, 4)
        
        return array