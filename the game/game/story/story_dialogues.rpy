define you = Character("Я",
    screen='dialogs_self')
define ofela = Character("Офеля",
    screen='dialogs')


label ofela_day_1:

    # Указываем, что сейчас идёт сюжетная встреча
    $ is_story_encounter = True


    scene background

    show expression current_interaction_character.image as character at client_size
    show table

    show screen newspaper_screen
    show screen states

    ofela "Привет... Я кое-что натворил("
    ofela "Ты мне поможешь?"

    window hide
    menu:

        "Помочь":
            you "Умойся. Я очищу твой топор."
            ofela "Спасибо!!!"

            # Получаем настоящий объект Task из GameData
            $ task = game_data.tasks["clean_weapon"]
            $ requested_weapon = "axe"

            jump start_task

        "Отказаться":
            $ ofela_helped = False
            ofela "😭😭😭 (("

            jump finish_story_encounter
