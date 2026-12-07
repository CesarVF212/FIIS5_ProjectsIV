import moderngl as mgl
import pygame as pg


class Text:
    def __init__(self, ctx, screen_size, font_size=30):
        self.ctx = ctx
        self.screen_w, self.screen_h = screen_size
        self.font = pg.font.SysFont("Arial", font_size)
        self.texture = None
        self.last_text = None

        self.prog = ctx.program(
            vertex_shader="""
                #version 330
                uniform vec2 offset;
                uniform vec2 size;
                out vec2 uv;
                void main() {
                    vec2 p = vec2(gl_VertexID & 1, gl_VertexID >> 1);  // (0,0) (1,0) (0,1) (1,1)
                    uv = p;
                    gl_Position = vec4(offset + vec2(p.x, -p.y) * size, 0.0, 1.0);
                }
            """,
            fragment_shader="""
                #version 330
                uniform sampler2D tex;
                in vec2 uv;
                out vec4 frag;
                void main() { frag = texture(tex, uv); }
            """,
        )
        self.vao = ctx.vertex_array(self.prog, [])

    def draw(self, text, x=10, y=10, color=(255, 255, 255)):
        if text != self.last_text:
            img = self.font.render(text or " ", True, color)

            self.size = img.get_size()
            
            if self.texture:
                self.texture.release()
            
            self.texture = self.ctx.texture(self.size, 4, pg.image.tostring(img, "RGBA"))
            self.last_text = text

        w, h = self.size
        
        self.prog["offset"].value = (x / self.screen_w * 2 - 1, 1 - y / self.screen_h * 2)
        self.prog["size"].value = (w / self.screen_w * 2, h / self.screen_h * 2)

        self.ctx.disable(mgl.DEPTH_TEST)
        self.ctx.enable(mgl.BLEND)
        self.texture.use(0)
        self.vao.render(mgl.TRIANGLE_STRIP, vertices=4)
        self.ctx.disable(mgl.BLEND)
        self.ctx.enable(mgl.DEPTH_TEST)