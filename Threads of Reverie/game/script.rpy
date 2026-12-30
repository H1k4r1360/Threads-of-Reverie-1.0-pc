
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
image random_alley="images/random alleyway.png"
image fall="images/fall.png"
image fm="images/cg3.png"
image fm2="images/cg3,1.png"
image fm3="images/cg3,2.png"
image fm4="images/cg3,3.png"
image fm5="images/cg3,4.png"
image fm6="images/cg3,5.png"
image catch="images/cg 4.png"
image uni1="images/CG 5.png"
image uni2="images/CG 5.1.png"
image uni3="images/CG 5.2.png"
image uni4="images/CG 5.3.png"
image uni5="images/CG 5.4.png"
image uni6="images/CG 5.5.png"
image uni7="images/CG 5.6.png"
image uni8="images/CG 5.7.png"
image morn="images/cg6.png"
image bed="images/bed.png"
image morn1="images/scene 1.png"
image morn2="images/scene 2.png"
image morn3="images/scene 3.png"
image morn4="images/scene 4.png"
image morn5="images/scene 5.png"
image morn6="images/scene 6.png"
image morn7="images/scene 7.png"
image blinding="images/blank screen.png"
set naiche_points = 0
#minigame

#sprite animation
image player_idle:
     "images/neutral.png"
     0.5
     "images/breathe.png"
     0.5
     repeat

image player_walk:
     "images/walk1.png"
     0.12
     "images/walk2.png"
     0.12
     repeat

#game code
init python:
    import pygame

    class StreetWalk(renpy.Displayable):
        def __init__(self, **kwargs):
            super(StreetWalk, self).__init__(**kwargs)
            self.screen_width = 1900
            self.screen_height = 1080
            self.street_width = 3800
            self.player_width = 200
            self.player_height = 400
            self.player_x = 100.0
            self.player_y = 650
            self.speed = 350.0
            self.cafe_x = 3500.0
            self.camera_trigger = 1450.0
            self.camera_x = 0.0
            self.left = False
            self.right = False
            self.facing = 1
            self.last_time = None
            self.animation_time = 0.0
            self.street = renpy.displayable("images/street.png")
            self.idle_frames = [
                renpy.displayable("images/neutral.png"),
                renpy.displayable("images/breathe.png"),
            ]
            self.walk_frames = [
                renpy.displayable("images/walk1.png"),
                renpy.displayable("images/walk2.png"),
            ]
            self.finished = False

        def render(self, width, height, st, at):
            result = renpy.Render(
                self.screen_width,
                self.screen_height,
            )

            if self.last_time is None:
                self.last_time = st

            dt = max(0.0, min(st - self.last_time, 0.05))
            self.last_time = st

            direction = 0
            if self.left:
                direction -= 1
            if self.right:
                direction += 1

            if direction != 0 and not self.finished:
                self.player_x += direction * self.speed * dt
                self.facing = direction
                self.animation_time += dt
            else:
                self.animation_time = 0.0

            self.player_x = max(0.0, min(self.cafe_x, self.player_x))
            self.camera_x = max(
                0.0,
                min(
                    self.player_x - self.camera_trigger,
                    self.street_width - self.screen_width,
                ),
            )

            street_render = renpy.render(
                self.street,
                self.street_width,
                self.screen_height,
                st,
                at,
            )
            result.blit(street_render, (-int(self.camera_x), 0))

            if direction != 0 and not self.finished:
                frame_index = int(self.animation_time / 0.12) % len(self.walk_frames)
                sprite = self.walk_frames[frame_index]
            else:
                frame_index = int(st / 0.5) % len(self.idle_frames)
                sprite = self.idle_frames[frame_index]

            if self.facing == -1:
                sprite = Transform(sprite, xzoom=-1.0)

            player_render = renpy.render(
                sprite,
                self.player_width,
                self.player_height,
                st,
                at,
            )
            result.blit(
                player_render,
                (
                    int(self.player_x - self.camera_x),
                    self.player_y,
                ),
            )

            if self.player_x >= self.cafe_x:
                self.finished = True
                self.left = False
                self.right = False
                renpy.timeout(0)
            else:
                renpy.redraw(self, 0.016)

            return result

        def event(self, ev, x, y, st):
            if self.finished:
                return "reached_cafe"

            if ev.type == pygame.KEYDOWN:
                if ev.key in (pygame.K_LEFT, pygame.K_a):
                    self.left = True
                elif ev.key in (pygame.K_RIGHT, pygame.K_d):
                    self.right = True
            elif ev.type == pygame.KEYUP:
                if ev.key in (pygame.K_LEFT, pygame.K_a):
                    self.left = False
                elif ev.key in (pygame.K_RIGHT, pygame.K_d):
                    self.right = False

            raise renpy.IgnoreEvent()

screen street_walking():
    modal True
    add StreetWalk()
    text "Press A / D or the arrow keys to walk! -Hikari, your absolutely awesome dev.":
        xpos 30
        ypos 30
        size 40
        color "#003366"
                       

transform street_light_flicker:
    alpha 0.0
    linear 0.1 alpha 1.0
    linear 0.1 alpha 0.0
    repeat

define pov = Character("[povname]", color="#8ab79f")
define y = Character("You", color="#8ab79f")
define a = Character("Asher", color="#c81847")
define c = Character("Cloaked Figure", color= "#5A0000")
define q = Character("???")
define l = Character("Louvene", color="#df9ef0")
define n = Character("Naiche", color="#b5cdec")
define nvl_narrator = Character(None, kind=nvl)
default naiche_points = 0


define config.adv_nvl_transition= None
define config.nvl_adv_transition= Dissolve(0.3)
label start:

    scene screen_black
    $ povname = renpy.input ("Identify yourself, Thread.", length=20)
    $ povname =povname.strip()

    if not povname:
        $ povname= "Sage"
    y "Voice Recognition Code: This is [povname]."

    "What's your gender? (for pronouns)"
    menu:
        "Female":
            $ pronoun1 = "She"
            $ pronoun2 = "Her"
            $ pronoun3 = "Her"
            $ pronoun4 = "The girl"
            $ pronoun5 = "girl"
            jump gender_chosen
        "Male":
            $ pronoun1 = "He"
            $ pronoun2 = "Him"
            $ pronoun3 = "His"
            $ pronoun4 = "The boy"
            $ pronoun5 = "boy"
            jump gender_chosen
        "Non- binary":
            $ pronoun1 = "They"
            $ pronoun2 = "Them"
            $ pronoun3 = "Their"
            $ pronoun4 = "Them"
            $ pronoun5 = "adult"
            jump gender_chosen

label gender_chosen:
    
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
    y "I mean...I'm not thaaaattt hungry...but I also am."
    y "UGH WHY DO ONLINE DELIVERY APPS NOT DELIVER THIS LATE???"

    scene bg hallway

    play sound "audio/SIGH.mp3" volume 0.5
    
    "With a sigh, you drag yourself out of your dorm, not bothering to change out of your pj's."
    stop sound fadeout 0.5

    y "I mean..it's not like anyone's going to be there this late...right?"
    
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
    y "Oh please. You wouldn't do that. You love me too much."
    a "Don't flatter yourself. I just don't want to deal with your whining tomorrow."
    y "Rude. I was going to buy you an icecream to make up for it but I guess you don't want it.."
    scene mm

    a "Give me that."
    "You simply smirk at your cunning."
    scene sigh
    a "You're such a pain, I swear."
    y "But you know you love me~"
    scene smirk
    a "Nope. Thanks for the icecream, sucker."
    y "Hey! Oh wait, that's right, it's because you have someone else you love right? What was her name?"
    scene shut_up
    a "Don't you dare. Shut up."
    y "It was..Serenity, wasn't it?~"
    scene cg_1
    a "I'm locking up."
    y "ASHER WAIT MY DUDE I WAS JUST JOKING YOU KNOW HOW I AM I'M AN IDIOT!"
    scene smirk
    "It's Asher's turn to smirk now. You scowl. Darn it. You've been outwitted yet again."
    "You walk the aisles of the store and get some instant ramen, an ice cream for Asher, and pay at the counter."
    scene o
    a "Want me to walk you home?"
    "It's then an idea for payback sparks in your mind."
    y "I'll be fine. But save that gentlemanly behavior for Serenity okay~?"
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
    scene screen_black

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
    "..."
    scene random_alley
    "You're definetly lost. Where is this place?"
    "You look behind to see if the figure is still following you and it is."
    "You step back and trip over a rock. You flail your arms trying to find your balance as you fall."
    scene fall
    pause 1.0
    scene screen_black
    "You squeeze your eyes shut. You wait for the fall, but it never comes. Instead a pair of arms catch you before you fall, and help you up."
    y "Huh..?"
    "You open your eyes to meet a pair of gold ones. And a pair of grinning aquamarine ones."
    scene fm
    "An identical girl and boy about your age, with the same ephmeral lavender-white hair, though the girl's is darker."
    scene fm2
    q "Well, well, well. If it isn't the very person we've been looking for, Sis."
    scene fm3
    q "It seems we meet again, harbringer."
    scene fm
    c "Threads. What an absolute pleasure to meet you again."
    c "Hand [pronoun4] over."
    scene fm4
    q "See, here's the thing. I don't quite feel like handing over unsuspecting harmless people over to you at the moment. Do you, Louvene?"
    scene fm3
    q "Not really, brother."
    scene fm2
    q "There you have it. You already know what I'm going to say next."
    scene fm5
    c "I do. But I'll give you a chance anyway."
    scene fm6
    q " Very well, then. Go to hell, loser."
    c "First you, then I."
    scene catch
    "The figure rushes towards you, the breeze whipping their cloak off, and you're just about to catch a glimpse of their face, and then-"
    "You're back on campus."
    scene uni1
    y "What the-!?"
    scene uni3
    q "Relax, will you?"
    scene uni2
    q "He's right. You're quite safe now."
    q "You must be rather confused. and perhaps terrified. I'm Louvene."
    scene uni4
    q "And I'm Naiche. The cooler, older, hotter twin, clearly."
    scene uni5
    l "Older by 60 seconds. And you certainly don't act like it. WHAT was that back there?"
    l "WHY would you taunt him like that?"
    scene uni6
    n "Because he's a prick and I enjoy pissing him off."
    play sound "audio/SIGH.mp3" volume 0.5
    "Louvene rubs her forehead as if she mentally can't bear him."
    scene uni7
    l "Apologies. My brother can be a bit of an idiot at times."
    n "Hey!"
    n "I am not an idiot."
    "He flicks Louvene's forehead, sighing in a mock-dissapointed way."
    scene uni8
    n "Anyways...I do have some advice for you, you know, to prove I'm not an idiot. Do try to forget what you saw today."
    n "Au revoir."
    scene screen_black
    scene bg hallway
    "You blink, confused, and in that instant, they're gone."
    "You walk back to your dorm, disoriented from the events of the night, and flop onto your bed not even bothering to take your shoes off"
    scene bg dorm light off
    scene bed
    menu:
        "You close your eyes.":
            jump sleep
        "You close your eyes.":
            jump sleep
        "You close your eyes.":
            jump sleep

label sleep:
    scene screen_black
    "As darkness takes over, you can't help but realise that you have been in your pajamas the entire night."
    "And atleast 4 people have seen you in them."
    "You groan internally. Whatever happened to \"Nobody will be there this time of night\" ?"
    "What a night."
    "And those twins...that cloaked guy called them something...threads?"
    "And just what did he want with you?"
    "Whatever he wanted, you are grateful for their help."
    "As your consciousness fades away, you think about those unusual twins."
    "That girl was pretty serious. And that boy was the polar opposite."
    "You're more intrigued about:" 
    "({color=#f00}Route Selection.{/color})"

    menu:
        "Naiche.":
            jump route_naiche
        "Louvene.":
            jump route_louvene


label route_naiche:
    "You finally fall asleep, exhausted from the day's events."
    "...."
    "...."
    q "Wakey, wakey, eggs and bakey!"
    y "H..huh..?"
    scene blinding
    "You squint your eyes because of the harsh sunlight streaming into your eyes all of a sudden."
    y "How are you.."
    scene morn
    "You look up to see striking cerulean eyes staring down at you, through a fluffy cloud of white hair."
    n "Lockpicking comes very handy apparently."
    y "... Alright. That's it. I'm going insane."
    y "Crazy person just broke in, other crazy person just tried to KILL me last night. WHAT IS GOING ON?!"
    scene morn1
    n "Careful you'll wake up the entire dormitory,[povname]"
    y "I don't freaking care. AND HOW DO YOU KNOW MY NAME?!"
    scene morn2
    n "Magic."
    y "Magic my foot. And what do you want now? I thought you wanted me to forget everything. This doesn't exactly help."
    scene morn3
    n "I never wanted you to forget everything. It was just a piece of advice."
    y "You are insufferable. You still haven't told me what you're doing here."
    scene morn4
    n "I'm here, because I thought I'd seen you somewhere before, and I was right."
    "He flops on to your spinny chair and spins around for a moment, his white locks twirling in the air."
    n "You're in my Quantum physics class."
    y "..you study here?"
    n " Well duh. I may be plenty smart already, but a bit more knowledge doesn't hurt anyone."
    n "I'm also here because using my good looks and amazing intellect, I've figured out why Despair was out following you last night."
    y "Despair?"
    n "The guy from last night."
    y "Okay, and pray tell, Mr Detective, why was he following me then?"
    n "Because you, my dear [povname], might be a thread."
    y "Thread? Isn't that what that guy called you last night? What's going on? AND WHAT DOES ANY OF THIS HAVE TO DO WITH THREAD?!"
    n "Patience, young grasshopper. Ahem, allow me to explain to you what threads are. Threads are the pillars upholding reality, or rather fate."
    n "Of course there is a thread  for reality, but they haven't been found yet."
    n "Everything the Threads do is to uphold this timeline's tapestry of fate and make sure it doesn't get tarnished or ragged."
    n "Each Thread has a power pertaining to their role."
    n "For example, my sister Louvene is the Thread of Time, and she can mess about with time a little bit, but not too much."
    n "We aren't given any super fancy powers or anything, but it could sure help in this line of work."
    y "And you're saying I might be one of these..threads?"
    n "Yup."
    y "Which one, then?"
    n "I don't know? I just met you, like...a few hours ago."
    n "We'll only know once you do something weird by accident."
    n "..."
    n "So done anything weird yet?"   
    "You glare at him, not amused."
    y "Is there anything else I can do to find out?"
    n "Nope. Which brings me to the 3rd reason I'm here."
    y "Which is?"
    n "After I deducted you might be a Thread and that you're in my class, I went and told Louvene."
    "He pouts, grumbling."
    n "And she told me to keep an eye on you, to make sure no accidents happen in the sight of citizens.So basically, I have to babysit. UGH."
    n "And get this, she told me to not do anything stupid while I'm here. Can you believe it?"
    y "Yeah, I can."
    "You get out of bed, and show him the door."
    y "And I don't need to be babysat; so you can leave now."
    n "It's not like I want to babysit you, but I can't let you go walk around without supervision."
    y "I'm not a kid!"
    n "Fine, then let me put it this way."
    n "If me or any of the other Threads aren't there to make sure no one sees it when your abilities suddenly activate...."
    n "You'll be whisked away to a labratory and be tested on for the rest of your life, before you can even say no."
    y "Ha?"
    "He starts walking out the door."
    y "w-WAIT!! What do you mean!??"
    "He turns to you with a devilish smirk."
    n "I thought you were too old to be babysat?"
    y "I still am, but...You can't just leave me here after saying something like that?!"
    y "What if I really do get kidnapped and experimented on?!"
    n "Hmm, I thought you were already a big [pronoun5] already?"
    y "Ugh! You know what? I am! This is probably just some elaborate stunt anyway."
    "He gives a thoughtfull look."
    n "Mr.Creepy figure from last night would disagree."
    "You shudder at the thought of that figure."
    n "Anyways, if you ever change your mind about being babysat...meet me at Basil's. It's where I usually do all my work."
    n "Ciao, [povname]."
    "He winks, and walks off. You sigh."
   
    menu:
     "He can't be serious. Threads? The whole idea is utterly ridiculous.":
          jump death_2
     "This sounds ridiculous. But...that figure from last night means he might be telling the truth.":
           jump yay_you_beat_death

label yay_you_beat_death:
    "He is so...ANNNOYING!!!! EVEN WORSE ANNOYINGLY ATTRACTIVE!!!"
    "That incredibly silky and fluffy looking soft white hair, like a cloud. And those eyes...UGH!!!" 
    "This is ridiculous,[povname]! You seriously cannot fall for some annoying yet beautiful stranger you just met!"
    "But...he does have a point. That person from last night was seriously creepy. And as much as you want to deny it...You need to go to Basil's."
    "You get dressed and head out to Basil's."
    call screen street_walking
    if _return == "reached_cafe":
      scene morn
      "You spot him almost immediately, with that mop of white hair."
      "You swear that guy has superhuman senses because he looks up and grins at you just as you walk towards him."
      y "You're here."
      n "You called."
      y "No, I did not. I don't even have your number."
      n "Yes, but I sensed it."
      "He must have seen your unamused look because he pouts."
      n "Never mind."
      n "Anyway. So you've decided to stick with me ?"
      y "I mean...It's better than dying. Or getting abducted."
      n "Good choice, good choice. Do you want anything? My treat."
      y "I'm good. Getting back to the matter at hand-"
      n "But the brownies here are to die for!"
      y "But, you were the one going on about getting-"
      n "I know, I know. But we're really not going to be doing anything, except for you being somewhere I can keep an eye on you, and right now that place is here, since i have an assignment ehich is due today."
      y "And you haven't started?"
      n "Well..I was..busy!"
      y "Doing what?"
      n "Saving you of course!"
      n "And as a reward for my services, surely I should get some help for my assignment?"
      "He looks hopefully at you, rather like a puppy."

      menu:
          "I'm not bored enough to even attempt that.":
              n "Oh man. Guess I'm going it alone..."
              "He looks a bit like a wounded puppy."
              "He starts working on his assignment, and you scroll through your phone, bored within a few minutes."
             "You sigh and help him anyway."
              "You can't ignore the way his face lights up, and how you can almost see his tail wagging."
               "...."
          "Fine. I guess I'll take one of those brownies after all.":
              "He grins; bright and unguarded, and taking you aback. You feel your face getting hot and turn away. He looks a bit like a puppy."
              "You begin to help him with the assignment and don't even notice the hours passing by."
              "...."
              "Naiche was right, these brownies are really good."
              "He's also surprisingly less annoying than you thought."
              "He steals a bite of your brownie."
              "You take it back. Naiche is...even more annoying than you thought."
      
            
      
      

label death_2:
  "..."
  "Threads. You snort. Honestly, you can't believe you actually fell for it at first."
  "Hours pass. You continue your classes, panicking over tests like usual."
  "At night, you head back to your dorm, tired and barely making it up the stairs."
  "You flop onto your bed, wishing you could just lie there and not wake up to tomorrow."
  "...Something sharp penetrates your chest."
  "Your wish is granted, as you lay in a pool of your own blood."
  "GAME OVER."
  return
    
    

label route_louvene:
    ""

    return
    
    
    
    
    
    
    
    
    
    
    
    
    return

 