

image bg shower= "images/shower.png"
image bg hallway = "images/Uni hallway.png"
image bg dorm light off = "images/light off bed.png"
image bg dorm light on = "images/light on bed.png"
define pov = Character("[povname]")
define n = Character("You")


define config.adv_nvl_transition= None
define config.nvl_adv_transition= Dissolve(0.3)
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

    nvl_narrator "Mom sent you a text message."
    e_nvl "Hey sweetheart"
    e_nvl "Had dinner yet?"
    n_nvl "Uh, not yet?"
    n_nvl "Haven't had time to get groceries this week"
    n_nvl "The professors are just dumping work on us."
    e_nvl "Well, midterms are coming up."
    e_nvl "Don't be home too late"
    e_nvl "love you <3"
    n_nvl "Love you too <3"

    "You look at your phone doomscrolling a bit, before deciding \"Okay, I stink.\"and get in the shower."
    scene bg shower
    play sound "audio/shower.mp3" volume 0.5

    pause
