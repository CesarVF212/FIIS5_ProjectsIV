import moderngl as mgl
import sys
from .shader import Shader

VERTEX = """
#version 330
in vec3 in_position;
uniform mat4 m_proj;
uniform mat4 m_view;
out vec3 world_pos;

void main() {
    world_pos = in_position;
    gl_Position = m_proj * m_view * vec4(in_position, 1.0);
}
"""

FRAGMENT = """
#version 330
in vec3 world_pos;
out vec4 fragColor;

void main() {
    // Casillas de 100 m alternando dos verdes.
    float checker = mod(floor(world_pos.x / 10.0) + floor(world_pos.z / 10.0), 2.0);
    vec3 color = mix(vec3(0.12, 0.50, 0.18), vec3(0.18, 0.60, 0.24), checker);
    fragColor = vec4(color, 1.0);
}
"""

SIZE = 2000


class Ground(Shader):

    def __init__(self, ctx):
        vertices = [
            -SIZE, 0.0, -SIZE,
             SIZE, 0.0, -SIZE,
            -SIZE, 0.0,  SIZE,
             SIZE, 0.0,  SIZE,
        ]
        super().__init__(ctx, VERTEX, FRAGMENT, vertices, mgl.TRIANGLE_STRIP)