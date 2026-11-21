import moderngl as mgl
import numpy as np


class Shader:

    def __init__(self, ctx, vertex, fragment, vertices, mode=mgl.TRIANGLES):
        self.mode = mode
        self.program = ctx.program(vertex_shader=vertex, fragment_shader=fragment)
        self.vbo = ctx.buffer(np.array(vertices, dtype="f4").tobytes())
        self.vao = ctx.vertex_array(self.program, [(self.vbo, "3f", "in_position")])

    def render(self, proj_matrix, view_matrix):
        self.program["m_proj"].write(proj_matrix)
        self.program["m_view"].write(view_matrix)
        self.vao.render(self.mode)