screen clean_weapon_screen(clean_weapon):
    use minigame_background

    text 'Очищено на [int(clean_weapon.clean_progress * 100)]%':
        xalign 0.5 
        yalign 0.03

    add clean_weapon.clean_image:
        xpos clean_weapon.weapon_x
        ypos clean_weapon.weapon_y

    add clean_weapon.dirty_image:
        alpha clean_weapon.dirty_alpha
        xpos clean_weapon.weapon_x
        ypos clean_weapon.weapon_y
    
    draggroup:

        drag:
            add 'napkin.png'

            drag_name 'napkin'

            draggable True

            xpos 1300
            ypos 600
            
            activated clean_weapon.start_drag
            dragging clean_weapon.update_drag
            dragged clean_weapon.finish_drag

    textbutton "?":
        xalign 0.98
        yalign 0.02
        text_size 40
        text_color "#ffcc33"
        text_bold True
        action Show("minigame_help", game=clean_weapon)

    use return_to_counter(Return("exit"))