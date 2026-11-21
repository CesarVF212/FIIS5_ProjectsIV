import numpy as np
SPEED_OF_SOUND_IN_STRATOSPHERE = 295.07


class UnitsTranslator:

    """
    Class dedicated to translate units related to the Physics module.
    All it's methods are static, so it is formed as a way of organizing these funtions, not as a class itself.
    """


    @staticmethod
    def calculate_velocity_from_mach(height, mach):
        """
        Calculate the velocity from mach (dynamic).
        
        Args: 
            height: height of the plane. 
            mach: mach speed of the plane. 

        Returns:
            Current speed.

        Raises: 
            ValueError: if height or mach are negative.
        """

        if height < 0 or mach < 0:
            return ValueError("ERROR: Wrong units for height or Mach number")

        # Calculate the temperature of the air.
        if(height < 11000):
            temperature = 288.15 - 0.0065 * height
            c = np.sqrt(1.4 * 285.05 * temperature)
            return c

        else:
            return SPEED_OF_SOUND_IN_STRATOSPHERE


    @staticmethod
    def calculate_mach_from_velocity(height, velocity):
        """
        Calculate mach for velocity (dynamic).

        Args: 
            height: height of the plane. 
            velocity: instant velocity of the plane. 

        Returns:
            Current mach number.

        Raises: 
            ValueError: if height or velocity are negative.        
        """

        if height < 0 or velocity < 0:
                return ValueError("ERROR: Wrong units for height or velocity number")

        # Calculate the temperature of the air.
        if(height < 11000):
            temperature = 288.15 - 0.0065 * height
            c = np.sqrt(1.4 * 285.05 * temperature)
            return velocity / c

        else:
            return velocity / SPEED_OF_SOUND_IN_STRATOSPHERE