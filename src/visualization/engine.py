import math
import sys

import glm
import moderngl as mgl
import pygame as pg

from .concorde import Concorde
from .shaders.ground import Ground

from .text import Text

WIDTH, HEIGHT = 1920, 1080
UP = glm.vec3(0, 1, 0)


class GraphicsEngine:
    """
    Complete Graphics Engine. Uses moderngl and Pygame to create a complete window and manage its rendering.
    Relies moving and shaders to delegated classes.
    """

    def __init__(self, frame_rate):
        pg.init()

        # Using at least OPENGL 3.3.
        pg.display.gl_set_attribute(pg.GL_CONTEXT_MAJOR_VERSION, 3)
        pg.display.gl_set_attribute(pg.GL_CONTEXT_MINOR_VERSION, 3)
        pg.display.gl_set_attribute(pg.GL_CONTEXT_PROFILE_MASK, pg.GL_CONTEXT_PROFILE_CORE)

        # Pixel depth. 24 Bits.
        pg.display.gl_set_attribute(pg.GL_DEPTH_SIZE, 24)

        # Display size and double buffering enabled.
        pg.display.set_mode((WIDTH, HEIGHT), pg.OPENGL | pg.DOUBLEBUF)
        pg.display.set_caption("Concorde Sonic Boom Simulation")

        # Creating a MGL context. Everything happends hear.
        # It is recieved by the shaders and concorde classes to prepare the rendering.
        self.ctx = mgl.create_context()
        self.ctx.enable(mgl.DEPTH_TEST)

        # Time between frames.
        self.delta_time = 1 / frame_rate

        # Window open flag.
        self.is_running = True

        # Inicialización of ground, sky, Concorde models, etc.
        self.ground = Ground(self.ctx)
        self.concorde = Concorde(self.ctx)

        # -> Camera incialization.
        self.initialize_camera()

        # Trap the cursor into the window.
        pg.event.set_grab(True)
        pg.mouse.set_visible(False)
        pg.mouse.get_rel()

        # Create text container. Maximum of 5 texts.
        self.texts = [Text(self.ctx, (WIDTH, HEIGHT)) for _ in range(5)]
        self.storedTexts = []

    def initialize_camera(self):
        self.cam_pos = glm.vec3(0, 2, 0)
        self.yaw = 0.0
        self.pitch = 0.0
        self.sensitivity = 0.2
        self.move_speed = 20.0
        self.mouse_captured = False
        self.proj_matrix = glm.perspective(glm.radians(60), WIDTH / HEIGHT, 0.1, 50000.0)

    def getCameraPosition(self):
        return self.cam_pos

    def setCameraPosition(self, new_position):
        self.cam_pos = new_position
        

    def forward(self):
        """
            Computes the place where the simulation is looking at.
        """
        yaw, pitch = glm.radians(self.yaw), glm.radians(self.pitch)
        return glm.normalize(glm.vec3(
            math.cos(yaw) * math.cos(pitch),
            math.sin(pitch),
            math.sin(yaw) * math.cos(pitch),
        ))

    @property
    def view_matrix(self):
        front = self.forward()
        return glm.lookAt(self.cam_pos, self.cam_pos + front, UP)

    def update(self):

        # Mouse.
        dx, dy = pg.mouse.get_rel()
        self.yaw += dx * self.sensitivity
        self.pitch = max(-89.0, min(89.0, self.pitch - dy * self.sensitivity))

        # Keyboard.
        keys = pg.key.get_pressed()

        # Using the yaw, we have to compute the movement (FPS inspiration).
        yaw = math.radians(self.yaw)
        forward = glm.vec3(math.cos(yaw), 0, math.sin(yaw))   # To where you are looking.
        right = glm.vec3(-math.sin(yaw), 0, math.cos(yaw))    # To your right.
        
        self.cam_pos += forward * self.delta_time * (keys[pg.K_w] - keys[pg.K_s])
        self.cam_pos += right * self.delta_time * (keys[pg.K_d] - keys[pg.K_a])

    def render(self):
        self.ctx.clear(0.08, 0.08, 0.10)

        self.ground.render(self.proj_matrix, self.view_matrix)
        self.concorde.render(self.proj_matrix, self.view_matrix)

        # Add the selected texts. Move the location of the texts depending on how many they are.
        y = 10
        for t, line in zip(self.texts, self.storedTexts):
            t.draw(line, 10, y)
            y += 30

        # Clean the stored texts when they're drawn in the window.
        self.storedTexts.clear()

        pg.display.flip()

    def handle_events(self):
        for event in pg.event.get():
            if event.type == pg.QUIT:
                self.is_running = False
            elif event.type == pg.KEYDOWN:
                if event.key == pg.K_ESCAPE:
                    self.is_running = False

        # TODO: Add pause menu to manage variables.


    def add_text(self, text):
        self.storedTexts.append(text)

    def quit(self):
        pg.quit()
        sys.exit()