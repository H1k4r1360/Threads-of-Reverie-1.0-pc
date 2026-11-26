
image bg shower= "images/shower.png"
image bg hallway = "images/Uni hallway.png"
image bg dorm light off = "images/light off bed.png"
image bg dorm light on = "images/light on bed.png"
image street_light_off = "images/light off street.png"
image street_light_on = "images/light on street.png"
image bg konbini="images/Konbini.png"
image cg_1="images/cg.png"
image mm="images/cg1- -_-.png"
image o="images/cg1- -o-.png"
image sigh="images/cg1- -o-111.png"
image smirk="images/cg1- ^v^.png"
image shut_up="images/cg1- shut up.png"
image spookie="images/ooh spoookiee.png"
image spookie_closer="images/ooh spoookiee 2.png"
image hide_away="images/alley.png"
image found="images/found.png"
image game_over_1="images/death.png"
image screen_black="images/black.png"
transform street_light_flicker:
    alpha 0.0
    linear 0.1 alpha 1.0
    linear 0.1 alpha 0.0
    repeat

define pov = Character("[povname]", color="#8ab79f")
define n = Character("You", color="#8ab79f")
define a = Character("Asher", color="#c81847")
define c = Character("Cloaked Figure", color= "#000000")
define nvl_narrator = Character(None, kind=nvl)


define config.adv_nvl_transition= None
define config.nvl_adv_transition= Dissolve(0.3)
label start:

    scene screen_black
    $ povname = renpy.input ("Identify yourself, Thread.", length=20)
    $ povname =povname.strip()

    if not povname:
        $ povname= "Sage"
    n "Voice Recognition Code: This is [povname]."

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

    "The steam and running hot water feel great on your skin, but also make you a 1000 times more tired as if today's weariness has well and truly seeped into your bones."
    "You finish your shower and get out, drying yourself off and putting on your pajamas."
    stop sound fadeout 0.5
    scene bg dorm light on
    
    "After you get dressed, you contemplate a few minutes on whether you should go to the convenience store."
    n "I mean...I'm not thaaaattt hungry...but I also am."
    n "UGH WHY DO ONLINE DELIVERY APPS NOT DELIVER THIS LATE???"

    scene bg hallway

    play sound "audio/SIGH.mp3" volume 0.5
    
    "With a sigh, you drag yourself out of your dorm, not bothering to change out of your pj's."
    stop sound fadeout 0.5

    n "I mean..it's not like anyone's going to be there this late...right?"
    
    scene street_light_on

    "Anyway, what does it matter? Lots of people probably wear pajamas to convenience stores."
    "As you make your way to the store, you notice the streetlamps flicker much more than usual."
    
    scene street_light_off
    show street_light_on at street_light_flicker

    "But that's probably just your imagination."
    "..."
    scene bg konbini
    "You finally make it to the convenience store, just in the nick of time." 
    scene cg_1
    "For you just caught Asher locking up, and after a lot of pleading, he finally agrees not to lock up yet."

    a "I can't believe this. I was about to go home." 
    a "You just HAD to come, didn't you?"
    a "It's a good thing for you that I'm your best friend, cause if not I would have locked up and ditched you a long time ago."
    n "Oh please. You wouldn't do that. You love me too much."
    a "Don't flatter yourself. I just don't want to deal with your whining tomorrow."
    n "Rude. I was going to buy you an icecream to make up for it but I guess you don't want it.."
    scene mm

    a "Give me that."
    "You simply smirk at your cunning."
    scene sigh
    a "You're such a pain, I swear."
    n "But you know you love me~"
    scene smirk
    a "Nope. Thanks for the icecream, sucker."
    n "Hey! Oh wait, that's right, it's because you have someone else you love right? What was her name?"
    scene shut_up
    a "Don't you dare. Shut up."
    n "It was..Serenity, wasn't it?~"
    scene cg_1
    a "I'm locking up."
    n "ASHER WAIT MY DUDE I WAS JUST JOKING YOU KNOW HOW I AM I'M AN IDIOT!"
    scene smirk
    "It's Asher's turn to smirk now. You scowl. Darn it. You've been outwitted yet again."
    "You walk the aisles of the store and get some instant ramen, an ice cream for Asher, and pay at the counter."
    scene o
    a "Want me to walk you home?"
    "It's then an idea for payback sparks in your mind."
    n "I'll be fine. But save that gentlemanly behavior for Serenity okay~?"
    "You giggle and dash out of the store before he can catch you."
    scene cg_1
    pause 1.0
    scene street_light_on
    "As you walk back home, you're so tired, you're dragging your feet. You can't wait to get home already but then..."
    
    scene street_light_off
    show street_light_on at street_light_flicker

    "The street lamps flicker more rapidly. As if on cue, you feel a prickle at the back of your neck."
    "You have no idea why, but you are filled with DREAD."
    "Complete and absolute DREAD."
    "You don't know why, because there is nothing there."

    menu:
        "Look around.":
            jump look_round
        "Run":
            jump run_away
 
label look_round:
    scene spookie
    "As you look around you spot a hooded black figure."
    "As it advances toward you, you know instinctively, you need to RUN."
    scene street_light_on
    "After running for what seems like ages, you pause and look back."
    "That was a mistake."
    scene spookie_closer
    "The figure is advancing even more quickly now."
    jump continue_1

label run_away:
    "You instinctively run, in fear. After a while you look back, certain it's just paranoia."
    scene spookie
    "A hooded black figure is following you."
    jump continue_1


label continue_1:
    menu:
        "Hide.":
            jump hide_from
        "{color=#f00}Run. RUN. RUN.{/color}":
            jump run_faster

label hide_from:
    scene hide_away
    "You duck into an alley and hide. You hold your breath. You squeeze your eyes shut."
    scene screen_blackblack

    "After an eternity, you open your eyes."
    scene found

    "Messy black hair with silver eyes stare back at you."
    c "Found you."

    "You open your mouth to scream. But nothing comes out."
    "But there’s a wet stickiness spreading throughout your body."
    scene game_over_1

    "Your eyelids droop and eventually even the warmth of your blood is gone."
    scene screen_black
    
    "GAME OVER."
    return

label run_faster:
    scene street_light_on
    "You run. As fast as you can. No, faster. You look behind."
    scene spookie
    "The hooded black figure is still following after you."
    "You turn the corner hoping to lose them and keep running for god knows how long."
    return
