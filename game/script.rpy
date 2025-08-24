define mc     = Character("main character", color="#0000FF")
define killer = Character("dude that killed your dad", color="#FF0000")
define pg     = Character("some guy in the park", color="FF0000")
define sensei = Character("teach", color="FF0000")
define js     = Character("john smith", color="#FF0000")

label start:
    scene bg void
    play music "audio/music.ogg"

    "once upon a time-"
    mc "when"
    "uh like maybe a couple weeks ago"
    mc "ok sorry continue"
    "there was this guy-"
    mc "who"
    "you"
    mc "oh right"
    mc "k go on"
    "he-"
    mc "wait let me guess"
    mc "uh ok a couple weeks ago"
    mc "uhh"
    mc "was this when I went to the grocery store"
    "no"
    mc "uhh"
    mc "ok I give up, your turn"
    "he woke up-"
    mc "oh right yeah no I got this"

    show text "{color=#FFFFFF}like a couple weeks prior{/color}" at truecenter
    with dissolve
    pause 1
    hide text
    with dissolve

    scene bg bedroom
    with dissolve
    show mc groggy

    play music "audio/phonering.ogg"
    "you wake up to the sound of your phone ringing"
    mc "yeah I know I can hear it"

label phonering:
menu:
    "answer the phone":
        jump answerphone
    "don't answer the phone":
        jump dontanswer

label dontanswer:
    stop music
    "you ignore it, like the rest of your problems"
    play music "audio/phonering.ogg"
    "but they call again"
    mc "damnit"
    jump phonering

label answerphone:
    play music "audio/music.ogg"
    show mc groggy at left with move
    show killer silhouette at right with moveinright

    killer "I killed your father"
    show mc confused
    mc "who is this"
    killer "wtf you think I'm going to give away the ending this soon"
    show mc thinking
    mc "good point"
    killer "seriously man why would someone keep playing this game past 30
            seconds if I just gave away the end like that"
    killer "it's not a murder mystery if the murderer identifies himself in his
            second line"
    killer "are you stupid"
    show mc annoyed
    mc "ok chill I'll play the game properly"
    mc "but do you really think anyone will keep playing this either way"
    killer "whatever get lost nerd"
    play audio "audio/phonedisconnect.ogg"
    hide killer
    "he hung up"
    mc "I am aware"
    show mc confident
    mc "aight time to track this guy down"

menu:
    "triangulate the location of his phone":
        jump triangulate
    "give up":
        jump gameover

label triangulate:
    show mc confused
    mc "do I look like I know how to do that"

menu:
    "give up":
        jump gameover

label gameover:
    scene bg gameover
    with dissolve
    hide mc
    "you were too dumb to find the killer"
    mc "yeah fuck you"
    mc "I'm uninstalling this bullshit game"
    "ok fine try again"
    mc "ty"

label notgameover:
    scene bg notgameover
    with dissolve
    pause

    scene bg bedroom
    with dissolve
    show mc at left

menu:
    "walk around aimlessly":
        jump walkaround
    "give up again":
        jump gameoveragain

label gameoveragain:
    scene bg gameover
    with dissolve
    hide mc
    "once again, you were too dumb to find the killer"
    mc "I swear to god man just let me play the game"
    "ok ok here you go"
    jump notgameover

label walkaround:
    show mc confused
    mc "wtf kind of strategy is that"
    "do you have a better idea?"
    show mc
    mc "touché"

    scene bg park
    with dissolve
    show mc
    mc "hey has anyone seen a male human that looks like a murderer and is
        capable of operating a telephone"
    show mc at left with move
    show pg at right with moveinright
    pg "no"
    show mc annoyed
    mc "I wasn't talking to you jackass"
    pg "there's no one else here"
    mc "fuck you there is in my imagination"
    pg "why are you so hostile"
    mc "alcoholism"
    pg "oh sorry"
    pg "my name's john smith nice to meet you"
    mc "no one asked get lost"
    show mc

    $ visitedschool = False
    $ visitedmurderscene = False
    $ visitedpolice = False
    $ visitedcanada = False

label whereto:
mc "aight where to next"

menu:
    "the school":
        if not visitedschool:
            jump school
        elif visitedmurderscene and visitedpolice and visitedcanada:
            jump school2
        else:
            jump schoolfail
    "the scene of the murder" if not visitedmurderscene:
        jump murderscene
    "the police station" if not visitedpolice:
        jump police
    "canada" if not visitedcanada:
        jump canada

label school:
    $ visitedschool = True
    scene bg school
    with dissolve
    show mc at left
    show sensei at right
    mc "hey teach you seen any murderers about"
    sensei "No."
    mc "can you at least teach me english"
    mc "this game is hard to read without punctuation"
    sensei "Never let your schooling interfere with your education."
    mc "man why do I even come to school"
    sensei "I can’t give you a brain, but I can give you a diploma."
    sensei "Life itself was only futility, vain words, a squabble of cap and
            bells."
    mc "what"
    sensei "I am under no obligation to make sense to you."
    mc "whatever nerd"
    sensei "If you fall, stand tall, and come back for more."
    jump whereto

label school2:
    scene bg school
    with dissolve
    show mc at left
    show sensei at right
    mc "hey got any tips"
    sensei "You're not trying hard enough."
    mc "what if I'm too bad"
    sensei "I am patient with stupidity but not with those who are proud of it."
    mc "yeah yeah just give me the answer"
    sensei "Have you tried calling him back?"
    mc "good idea"
    jump backhome

label schoolfail:
    scene bg school
    with dissolve
    show mc at left
    show sensei at right
    sensei "You cannot go abroad without coming home a changed person."
    mc "whatever nerd"
    jump whereto

label murderscene:
    $ visitedmurderscene = True
    "you don't know where that is yet, dumbass"
    mc "damn good point"
    jump whereto

label police:
    $ visitedpolice = True
    "you can't"
    mc "what"
    "you live in an alternate universe where there are no police"
    mc "why"
    "because writing is hard"
    mc "this game sucks"
    jump whereto

label canada:
    $ visitedcanada = True
    "canada isn't real"
    mc "guess I should have paid attention in geography"
    jump whereto

label backhome:
    scene bg bedroom
    with dissolve
    show mc
    mc "wait, how'd he know the killer called me"
    mc "this game's writing is falling apart"
    "sorry man the deadline is in 15 hours and I still haven't drawn half the
     characters"
    mc "as if you spent more than 30 seconds on the first half"
    "whatever man just call him already"
    play music "audio/phonering.ogg"
    mc "ok ok"
    play music "audio/music.ogg"
    show mc at left with move
    show killer silhouette at right with moveinright
    killer "hey you've reached john smith who's this"
    mc "that was easy"
    js "oh shit"
    play audio "audio/phonedisconnect.ogg"
    hide killer
    "he hung up"
    mc "yeah I can hear the disconnect tone jesus christ"
    mc "hey didn't that guy in the park say his name was john smith"
    "yeah"
    mc "onward to the park"

    scene bg park
    with dissolve
    show mc annoyed at left
    show pg at right
    mc "alright kiddo your dad killing days are over"
    js "what"
    mc "don't act like I don't know who you are, kiddo"
    mc "or should I say"
    mc "JOHN SMITH"
    js "dude everyone's name is john smith"
    show mc confused
    mc "what"
    js "are you new"
    js "everyone in this universe is the same person except you"
    show mc thinking
    mc "oh damn that explains why I've never seen any two people in the same
        room before"
    js "yeah"
    mc "then you are the killer"
    js "well yes"
    mc "and my dad"
    js "yeah"
    mc "and the teacher"
    js "yep"
    mc "and the narrator"
    js "no that one's just the voice inside your head"
    js "you should probably get that checked out"
    mc "do you know any doctors around here"
    mc "wait... if doctors exist, you must be all of them too"
    js "now you get it"
    mc "then my dad is alive"
    mc "he staged his death"
    js "you're smarter than you look"
    "that's not saying much"
    show mc annoyed
    mc "fuck you"
    show mc thinking
    mc "if you're all the same person then how come you all look different"
    js "are you blind"
    js "we just wear different wigs"
    js "look very closely"
    hide pg with moveoutright
    show sensei at right with moveinright
    mc "damn I thought the artist just got lazy"
    "that might have been part of it"
    mc "but why the different identities"
    js "Look within, you are the world."
    hide sensei with moveoutright
    show killer at right with moveinright
    mc "who are you"
    js "the killer"
    mc "why did you kill my father"
    js "better ask him"
    hide killer with moveoutright
    show dad at right with moveinright
    mc "why did you kill yourself"
    js "I heard you the first time"
    js "we're the same person remember"
    mc "shut up dad"
    mc "so why"
    js "better ask a doctor"
    mc "what"
    hide dad with moveoutright
    show pg at right with moveinright
    "sorry I didn't bother drawing a doctor here's the park guy again"
    mc "what a mess"
    js "schizophrenia"
    mc "what"
    js "we're all a figment of your imagination"
    mc "then what makes you-"
    mc "what makes me qualified to diagnose myself"
    mc "I'm not a doctor"
    "I was sleep-deprived when I wrote this game give me a break"
    mc "but you're a figment of my imagination"
    mc "I didn't write this game"
    "go the fuck to sleep"
    "the end"
    "thanks for playing"

    return
