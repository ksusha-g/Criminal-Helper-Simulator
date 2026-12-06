init python:
    class Alchemy(MiniGame):
        def __init__(self, task):
            super().__init__(task)

            self.target_recipe = task.target_recipe

            self.ingredients = {
                "sagebrush": {
                    "name": "Полынь",
                    "count": 6,
                    "x": 1400,
                    "y": 100,
                    "image": "sagebrush.webp",
                    "width": None,
                    "height": None
                },
                "mandrake": {
                    "name": "Корень мандрагоры",
                    "count": 3,
                    "x": 100,
                    "y": 70,
                    "image": "mandrake.jpg",
                    "width": 200,
                    "height": 200
                }
            } 

            self.cauldron = {
                "sagebrush": 0,
                "mandrake": 0
            }

            self.recipes = {
                "heal" : {"sagebrush": 1, "mandrake": 1},
                "kill": {"sagebrush": 3, "mandrake": 1},
                "truth": {"sagebrush": 5, "mandrake": 0}
            }

            self.recipe_names = {
                "heal": "Лечебное зелье",
                "kill": "Смертельное зелье",
                "truth": "Зелье правды"
            }

            self.recipe_descriptions = {
                "heal": "Зелье, восстанавливающее силы и исцеляющее раны.",
                "kill": "Опасное зелье, способное лишить жизни.",
                "truth": "Зелье, заставляющее выпившего говорить правду."
            }

            if self.target_recipe not in self.recipes:
                raise ValueError(
                    f"Неизвестный рецепт: {self.target_recipe}"
                )

            self.success = None


        def add_to_cauldron(self, ingredient):
            if self.state == MiniGameState.FINISHED:
                return False

            if self.state == MiniGameState.READY:
                self.state = MiniGameState.RUNNING

            if ingredient not in self.ingredients:
                return False

            if self.ingredients[ingredient]['count'] <= 0:
                return False

            self.ingredients[ingredient]['count'] -= 1
            self.cauldron[ingredient] += 1

            return True


        def is_cauldron_empty(self):
            return not any(self.cauldron.values())


        def clear_cauldron(self):

            if self.state == MiniGameState.FINISHED:
                return

            if self.is_cauldron_empty():
                return

            for ingredient in self.cauldron.keys():
                self.cauldron[ingredient] = 0

            self.state = MiniGameState.READY


        def ingredient_dropped(self, drags, drop):
            if not drags:
                return

            ingredient = drags[0].drag_name

            if drop is not None and drop.drag_name == "cauldron":
                self.add_to_cauldron(ingredient)

            x = self.ingredients[ingredient]["x"]
            y = self.ingredients[ingredient]["y"]
            drags[0].snap(x, y)
            renpy.restart_interaction()


        def make_poison(self):
            if self.state == MiniGameState.FINISHED:
                return

            self.success = None

            for key, value in self.recipes.items():
                if self.cauldron == value:
                    self.success = key
                    break

            self.finish(self.evaluate_result())


        def evaluate_result(self):
            if self.success == self.target_recipe:
                return MiniGameResult.GOOD

            if self.success is not None:
                return MiniGameResult.MEDIUM

            return MiniGameResult.BAD
