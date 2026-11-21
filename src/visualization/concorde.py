from pathlib import Path
import moderngl_window as mglw
import glm

class Concorde:

    def __init__(self, ctx):

        self.ctx = ctx

        # Register context
        mglw.activate_context(ctx=self.ctx)

        # Model path
        self.model_path = (
            Path(__file__).parent
            / "assets"
            / "concorde"
            / "scene.gltf"
        )

        # Register model directory
        mglw.resources.register_dir(
            self.model_path.parent.resolve()
        )

        # Load GLTF scene
        self.scene = mglw.resources.scenes.load(
            mglw.meta.SceneDescription(
                path=self.model_path.name
            )
        )

        self.initial_center = self.scene.get_center()
        self.position = glm.vec3(0.0)

    def render(self, projection_matrix, camera_matrix):
        self.scene.draw(
            projection_matrix   = projection_matrix,
            camera_matrix       = camera_matrix
        )

    def setPosition(self, new_position):
        self.position = glm.vec3(new_position)

        translation = self.position - self.initial_center

        self.scene.matrix = glm.translate(
            glm.mat4(1.0),
            translation
        )

    def getPosition(self):
        return self.position
