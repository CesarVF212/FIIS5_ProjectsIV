
# import numpy as np
# import moderngl


# class Ground:

#     VERTEX_SHADER = """
#     #version 330

#     in vec3 in_position;

#     uniform mat4 mvp;

#     out vec2 world_position;

#     void main() {

#         world_position = in_position.xz;

#         gl_Position = mvp * vec4(in_position, 1.0);
#     }
#     """

#     FRAGMENT_SHADER = """
#     #version 330

#     in vec2 world_position;

#     out vec4 fragColor;

#     // Pseudo-random noise
#     float hash(vec2 p) {

#         return fract(
#             sin(dot(p, vec2(127.1, 311.7)))
#             * 43758.5453
#         );
#     }

#     // Value noise
#     float noise(vec2 p) {

#         vec2 i = floor(p);
#         vec2 f = fract(p);

#         f = f * f * (3.0 - 2.0 * f);

#         float a = hash(i);
#         float b = hash(i + vec2(1.0, 0.0));
#         float c = hash(i + vec2(0.0, 1.0));
#         float d = hash(i + vec2(1.0, 1.0));

#         return mix(
#             mix(a, b, f.x),
#             mix(c, d, f.x),
#             f.y
#         );
#     }

#     void main() {

#         // Large-scale color variation
#         float broad_noise = noise(world_position * 8.0);

#         // Medium-scale grass variation
#         float medium_noise = noise(world_position * 150.0);

#         // Fine detail
#         float fine_noise = noise(world_position * 800.0);

#         vec3 dark_grass = vec3(0.055, 0.16, 0.035);
#         vec3 light_grass = vec3(0.16, 0.32, 0.075);

#         vec3 grass = mix(
#             dark_grass,
#             light_grass,
#             medium_noise
#         );

#         grass *= 0.85 + broad_noise * 0.3;
#         grass += (fine_noise - 0.5) * 0.035;

#         fragColor = vec4(grass, 1.0);
#     }
#     """

#     def __init__(self, ctx, size=1000.0):

#         self.ctx = ctx

#         # Compile shaders
#         self.program = ctx.program(
#             vertex_shader=self.VERTEX_SHADER,
#             fragment_shader=self.FRAGMENT_SHADER
#         )

#         # Create horizontal plane at Y = 0
#         vertices = np.array([
#             [-size, 0.0, -size],
#             [ size, 0.0, -size],
#             [-size, 0.0,  size],
#             [ size, 0.0,  size],
#         ], dtype="f4")

#         self.vbo = ctx.buffer(vertices.tobytes())

#         self.vao = ctx.vertex_array(
#             self.program,
#             [
#                 (self.vbo, "3f", "in_position")
#             ]
#         )

#     def render(self, projection_matrix, camera_matrix):

#         # Calculate Model-View-Projection matrix
#         mvp = projection_matrix @ camera_matrix

#         self.program["mvp"].write(
#             mvp.astype("f4").T.tobytes()
#         )

#         self.vao.render(
#             mode=moderngl.TRIANGLE_STRIP
#         )

#     def release(self):

#         self.vao.release()
#         self.vbo.release()
#         self.program.release()
