import scipy as sp
import numpy as np

class SoundFilters:
    """
    Class delegated to the creation of audio filtering functions.
    TODO: use fitlering methods optimized for real time.
    """

    def check_valid_frequency(self, freq):
        """
            Checks if a frequency is valid (not negative) and located in de audible spectrum.
        """
        if freq > 20000 or freq < 20:
            raise ValueError("ERROR (SoundFilters): The range of frequencies where a filter can be applied are limited between 20-20000Hz")

    def check_valid_order(self, order):
        """
            Checks if the order of the filter is a natural number.
        """
        if order <= 0 or order % 1 != 0:
            raise ValueError("ERROR(SoundFilters): The order of the filter must be a natural number greater or equal than 1.")

    def apply_lowPass(self, array, freq, order=4):
        """
        Applies a lowpass filter to a given array.
        Args:
            array: numpy array.
            freq: frequency where the low pass filter will start to be applied.
            order: order of the attenuation. Directly correlated to db/oct. 
        Returns:
            filtered_array
        """
        try:
            self.check_valid_frequency(freq)
            self.check_valid_order(order)
        
        except ValueError as error:
            print(error)

        normal_cutoff = freq / self.nyq
            
        b, a = sp.signal.butter(order, normal_cutoff, btype="low")
        y = sp.signal.filtfilt(b, a, array)
        return y

    def apply_peaking_eq(self, array, freq, gain_db, Q=1.0):
        """
            Applies a bell curve (positive or negative0) around a given frequency.
            Args:
                array: numpy array.
                freq: central frequency.
                gain_db: amount of amplification.
                q: with of the curve (Lower Value = Wider curve).
            Returns:
                filtered_array
        """
        try:
            self.check_valid_frequency(freq)
            
        except ValueError as error:
            print(error)

        w0 = 2 * np.pi * (freq / self.nyq)
                    
        alpha = np.sin(w0) / (2 * Q)
        A = 10.0 ** (gain_db / 40.0) 

        # Coeficients.
        b0 = 1 + alpha * A
        b1 = -2 * np.cos(w0)
        b2 = 1 - alpha * A
        
        a0 = 1 + alpha / A
        a1 = -2 * np.cos(w0)
        a2 = 1 - alpha / A

        # Normalization.
        b = np.array([b0, b1, b2]) / a0
        a = np.array([a0, a1, a2]) / a0

        y = sp.signal.filtfilt(b, a, array)
        return y
    
    
    def apply_highPass(self, array, freq, order=4):
        """
        Applies a highpass filter to a given array.
        Args:
            array: numpy array.
            freq: frequency where the highpass pass filter effect will end. It removes frequencies bellow this point.
            order: order of the attenuation. Directly correlated to db/oct. 
        Returns:
            filtered_array
        """
        try:
            self.check_valid_frequency(freq)
            self.check_valid_order(order)

        except ValueError as error:
            print(error)

        normal_cutoff = freq / self.nyq
        
        b, a = sp.signal.butter(order, normal_cutoff, btype="high")
        y = sp.signal.filtfilt(b, a, array)
        return y;