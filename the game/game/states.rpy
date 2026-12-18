screen states():

    add 'states.png':
        xalign 0.01
        zoom 0.7

    $ time_image = "images/time/time{}.png".format(
        game.current_day.current_hour
    )

    add time_image

    text [player.get_money()]:
        size 70
        xpos 125
        ypos 25
    
    text [player.get_reputation()]:
        size 70
        xpos 125
        ypos 130