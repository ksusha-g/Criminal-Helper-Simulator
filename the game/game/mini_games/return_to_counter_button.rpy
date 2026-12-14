screen return_to_counter(exit_action):
    textbutton "Вернуться к прилавку":
        background Crop(
            (1280, 901, 467, 90),
            'return_button.png'
        )

        xpos 1280
        ypos 901

        xsize 467
        ysize 90

        text_xalign 0.5
        text_yalign 0.5

        text_size 30
        text_color "#222222"
        text_hover_color "#777777"

        action exit_action