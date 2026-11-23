image bg hallway = "images/Uni hallway.png"
image bg dorm light off = "images/light off bed.png"
image bg dorm  light on = "images/light on bed.png"
define pov = Character("[povname]")
label start:
    $ povname = renpy.input ("Identify yourself, Thread.", length=20)
    $ povname =povname.strip()

    if not povname:
        $ povname= "Sage"
    pov "Voice Recognition Code: This is [povname]."

    "A Reminder: Your gender is simply your choice. There are no alternate routes based on this."

    scene bg hallway
    
    "You’re walking back to your dorm after a tiring day full of classes and lectures."
    "As you walk back, your stomach grumbles, and you suddenly remember you haven’t bought groceries yet."
    "Nor do you have any snacks at home. Not even a single measly packet of ramen."
    "Crap."
    scene bg dorm light off

    "You walk in, dumping your bag on the bed. Just then your phone pings. A notification."
    scene bg dorm light on

    "You dig your phone out of your jeans. It’s Mom."

    return
