screen recipes_page1():

    frame:
        xalign 0.8
        yalign 0.5
        xsize 1000
        ysize 600

        background "#66604f"

        textbutton "close":
            xalign 0.5
            action Hide("recipes_page1")

        textbutton "next":
            xalign 1.0
            yalign 1.0
            action Show("recipes_page2"), Hide("recipes_page1")


screen recipes_page2():
    
    frame:
        xalign 0.8
        yalign 0.5
        xsize 1000
        ysize 600

        background "#a29f95"

        textbutton "close":
            xalign 0.5
            action Hide("recipes_page2")

        textbutton 'prev':
            xalign 0.0
            yalign 1.0
            action Show("recipes_page1"), Hide("recipes_page2")

        textbutton 'next':
            xalign 1.0
            yalign 1.0
            action Show("recipes_page3"), Hide("recipes_page2")


screen recipes_page3():

    frame:
        xalign 0.8
        yalign 0.5
        xsize 1000
        ysize 600

        background "#66604f"

        textbutton "close":
            xalign 0.5
            action Hide("recipes_page3")

        textbutton 'prev':
            xalign 0.0
            yalign 1.0
            action Show("recipes_page2"), Hide("recipes_page3")
