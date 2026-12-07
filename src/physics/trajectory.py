import numpy as np
import glm

class Trajectory:

    """
        Class dedicated to caculate the trajectory of the plane.
        All it's methods are static, so it is formed as a way of organizing these funtions, not as a class itself.
    """

    @staticmethod
    def calculate_next_position(current_position, velocity, acceleration, attack_angle, step): 
        """
            Calculate the next position of the plane.
            
            Args: 
                current_position: 2D vector that represents the position of the plane.
                velocity: scalar value.
                acceleration: scalar value.
                attack_angle: scalar value in degrees.
                step: distance to the next moment of the simulation
    
            Returns:
                Next position.
        """

        attack_angle = np.deg2rad(attack_angle)
        
        # Calculate the component for velocity and acceleration.
        _vector = (
            -np.cos(attack_angle),
            0,
            np.sin(attack_angle)
        )
        
        velocity_vector = [velocity * x for x in _vector]
        acceleration_vector = [acceleration * x for x in _vector]

        # Using RMUA.
        return glm.vec3(
            current_position[0] + velocity_vector[0] * step
            + 0.5 * acceleration_vector[0] * step**2,

            current_position[1] + velocity_vector[1] * step
            + 0.5 * acceleration_vector[1] * step**2,

            current_position[2] + velocity_vector[2] * step
            + 0.5 * acceleration_vector[2] * step**2
    )

    @staticmethod
    def calculate_distance_gl3vectors(vector1, vector2):
        distance_vector = vector2 - vector1
        return np.sqrt(distance_vector.x**2 + distance_vector.y**2 + distance_vector.z**2)