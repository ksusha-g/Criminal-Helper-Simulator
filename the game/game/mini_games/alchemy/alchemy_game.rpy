screen alchemy_screen(alchemy):

    modal True

    text "Заказ: [alchemy.recipe_names[alchemy.target_recipe]]":
        xalign 0.5
        yalign 0.05
        size 35
        color "#ffffff"

    draggroup:

        drag:
            drag_name "cauldron"
            draggable False
            droppable True

            xalign 0.3
            yalign 0.8

            add "cauldron.webp":
                zoom 3.0

        for ingredient, data in alchemy.ingredients.items():

            if data["count"] > 0:

                if data["count"] > 1:

                    drag:
                        drag_name (ingredient + "_stack")
                        draggable False
                        droppable False

                        xpos data["x"]
                        ypos data["y"]

                        add data["image"]:
                            xsize data["width"]
                            ysize data["height"]

                drag:
                    drag_name ingredient
                    draggable (alchemy.state != MiniGameState.FINISHED)
                    droppable False
                    dragged alchemy.ingredient_dropped

                    xpos data["x"]
                    ypos data["y"]

                    add data["image"]:
                        xsize data["width"]
                        ysize data["height"]

    for ingredient, data in alchemy.ingredients.items():

        text "[data['name']]: [data['count']]":
            xpos data["x"]
            ypos (data["y"] + 220)
            size 25
            color "#ffffff"

    
    frame:
        xalign 0.05
        yalign 0.65

        xsize 350

        background "#333333cc"
        padding (20, 15)

        vbox:
            spacing 10

            text "Содержимое котла":
                size 28
                color "#ffffff"

            if alchemy.is_cauldron_empty():

                text "Котёл пуст":
                    size 22
                    color "#aaaaaa"

            else:

                for ingredient, count in alchemy.cauldron.items():

                    if count > 0:

                        text "[alchemy.ingredients[ingredient]['name']]: [count]":
                            size 22
                            color "#ffffff"

    textbutton "Recipefc":
        xalign 0.5
        yalign 0.2
        action Show('recipes_book', alchemy=alchemy)


    textbutton "Приготовить зелье":
        xalign 0.5
        yalign 0.8
        action Function(alchemy.make_poison)
        sensitive (alchemy.state != MiniGameState.FINISHED)

    textbutton "Очистить котёл":
        xalign 0.7
        yalign 0.8
        action Function(alchemy.clear_cauldron)


    if alchemy.state == MiniGameState.FINISHED:

        if alchemy.success is not None:

            text "Получено: [alchemy.recipe_names[alchemy.success]]":
                xalign 0.5
                yalign 0.7
                size 30
                color "#ffffff"

        else:

            text "Не удалось приготовить зелье":
                xalign 0.5
                yalign 0.7
                size 30
                color "#ff5555"


    textbutton "Вернуться к прилавку":
        xalign 0.5
        yalign 0.9
        action [Hide("recipes_book"), Return("exit")]