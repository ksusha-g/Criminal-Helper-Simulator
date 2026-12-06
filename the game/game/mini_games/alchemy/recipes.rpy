screen recipes_book(alchemy):

    default page = 0

    $ recipe_ids = list(alchemy.recipes.keys())
    $ recipe_id = recipe_ids[page]
    $ recipe = alchemy.recipes[recipe_id]

    frame:
        xalign 1.0
        yalign 0.5

        xsize 400
        ysize 600

        background "#66604f"

        padding (20, 20)

        vbox:
            spacing 20
            xfill True

            text "Книга рецептов":
                size 30
                xalign 0.5

            textbutton "Закрыть":
                xalign 1.0
                action Hide("recipes_book")

            text "[alchemy.recipe_names[recipe_id]]":
                size 28
                xalign 0.5

            text "[alchemy.recipe_descriptions[recipe_id]]":
                size 22

            text "Ингредиенты:":
                size 25

            for ingredient, count in recipe.items():

                if count > 0:

                    text "[alchemy.ingredients[ingredient]['name']]: [count]":
                        size 22

        hbox:
            xalign 0.5
            yalign 1.0
            spacing 20

            textbutton "Назад":
                action SetScreenVariable("page", page - 1)
                sensitive (page > 0)

            text "[page + 1] / [len(recipe_ids)]":
                yalign 0.5
                size 22

            textbutton "Далее":
                action SetScreenVariable("page", page + 1)
                sensitive (page < len(recipe_ids) - 1)