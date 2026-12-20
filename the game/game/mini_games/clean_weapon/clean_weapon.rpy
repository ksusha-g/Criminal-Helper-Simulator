init python:

    class CleanWeapon(MiniGame):
        def __init__(self, task, weapon_area, weapon_type=None):
            super().__init__(task)

            self.weapon_area = weapon_area
            self.dirty_weapon = 1.0
            self.clean_progress = 0.0
            self.mouse_pressed = False
            self.clean_amount = 0.008

            self.setup_weapon(weapon_type)

        def setup_weapon(self, weapon_type=None):

            self.weapon_type = weapon_type or renpy.random.choice(
                #["axe", "sword"]
                ["axe"] #пока что только топор
            )

            self.clean_image = f"clean_{self.weapon_type}.png"
            self.dirty_image = f"dirty_{self.weapon_type}.png"

            self.weapon_image = Image(self.dirty_image)

            self.weapon_width, self.weapon_height = renpy.image_size(
                self.weapon_image
            )

            if self.weapon_type == "axe":
                self.weapon_x = 0
                self.weapon_y = 0
            else:
                self.weapon_x = 0
                self.weapon_y = 0

        @property
        def dirty_alpha(self): #прозрачность грязного оружия
            return self.dirty_weapon - self.clean_progress

        #вызываем в момент, когда игрок нажал на тряпочку   
        def start_drag(self, drags):
            self.mouse_pressed = True

        #вызываем во время движения мышкой
        def update_drag(self, drags):
            napkin = drags[0]

            #на всякий случай проверяем нажатие
            if not self.mouse_pressed:
                return

            #условие: тряпочка находится над оружием
            if not self.napkin_over_weapon(napkin):
                return
            
            if self.clean_progress <= 1.0:
                self.clean_progress += self.clean_amount

            if self.clean_progress < 0.65:
                self.result = MiniGameResult.BAD

            if self.clean_progress >= 0.65 and self.clean_progress < 1:
                self.result = MiniGameResult.MEDIUM

            if self.clean_progress >= 1:
                self.result = MiniGameResult.GOOD

            renpy.restart_interaction()

        def finish_drag(self, drags, drop):
            self.mouse_pressed = False

        #проверяет находится ли тряпочка над непрозрачными 
        #пикселями оружия
        def napkin_over_weapon(self, napkin):
            x = napkin.x - self.weapon_x + 110
            y = napkin.y - self.weapon_y + 60

            if not (0 <= x < self.weapon_width and
                    0 <= y < self.weapon_height):
                return False

            return renpy.is_pixel_opaque(
                self.weapon_image,
                self.weapon_width,
                self.weapon_height,
                0.0,
                0.0,
                x,
                y
            )