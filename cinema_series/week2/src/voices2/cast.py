C=dict(
A=dict(
 mike="Male, American, late thirties, slightly nasal scratchy tenor voice with a tired crack in it. The loser husband of an adult animated sitcom. Expressive natural comic acting, like a real voice actor in a studio, close microphone.",
 linda="Female, American, thirty-five, warm smoky alto voice with a little rasp, sassy and supremely confident. The wife of an adult animated sitcom. Expressive natural comic acting, like a real voice actress in a studio, close microphone."),
B=dict(
 mike="Male, American, forty-five, low gravelly husky baritone voice, lazy and a bit dim. The dad of an adult animated sitcom. Expressive natural comic acting, like a real voice actor in a studio, close microphone.",
 linda="Female, American, thirty, bright crisp slightly nasal voice, quick and theatrical. The wife of an adult animated sitcom. Expressive natural comic acting, like a real voice actress in a studio, close microphone."))
S=dict(
 lion="Male, very deep velvety bass voice, slow, suave and seductive, a romantic movie star with a purr in his throat. Close microphone.",
 lioness="Female, deep husky mature voice, bored rich diva, dry and commanding, slight purr. Close microphone.")
photo=[
('linda',"Take my picture!","Bright, excited, flirting with the camera."),
('linda',"That's your THUMB!","Annoyed shout, disbelief, stressing the last word."),
('mike',"It's a good thumb.","Quiet, deadpan, slightly proud, completely serious."),
('linda',"Where's my HEAD?!","Outraged shout, voice rising sharply at the end."),
('mike',"I thought it looked better.","Mumbled, honest, not realising it is an insult. Small shrug."),
('linda',"AGAIN!","One furious barked command."),
('mike',"Honey! There's a LION!","Terrified panicked shout, high, voice cracking, out of breath."),
('linda',"Tell him to WAIT!","Impatient, irritated, calling over her shoulder, not scared at all."),
('lion',"Chin down... gorgeous.","Slow, low, smooth, flirting like a fashion photographer."),
('linda',"Finally! A REAL man!","Delighted, swooning, breathy laugh in the voice."),
('mike',"He eats PEOPLE!","Desperate high-pitched scream of protest, voice cracking."),
('linda',"At least he's INTERESTED!","Snappy sarcastic comeback, cutting, stressing the last word."),
('lioness',"Now take ours. And get the feet!","Bored, commanding, then sharp on the last sentence."),
]
C['C']=dict(mike=C['B']['mike'],linda=C['A']['linda'])
E_=" Expressive natural comic acting in an adult animated sitcom, like a real voice actor in a studio, close microphone."
S.update(
 mom="Female, seventy-five, sweet creaky old lady voice, warm, polite and secretly wicked."+E_,
 goo="A tiny happy cartoon slime creature, high bubbly squeaky wet voice, cheerful and innocent."+E_,
 spidey="A tiny polite cartoon spider, very high small squeaky voice, cute and shy."+E_,
 narr="Male, British, sixty, deep hushed velvety nature documentary narrator, slow awe and dry irony, whisper-close to the microphone. Perfectly serious.",
 nora="Female smart speaker assistant, smooth, calm, polite and emotionless, perfectly even synthetic announcer tone, clean studio sound.",
 lawyer="Male, American, forty, slick fast-talking television lawyer, polished confident baritone with a smile in the voice."+E_,
 judge="Male, seventy, booming pompous old judge, huge gravelly bass voice, now nervous."+E_,
 steve="Male, American, thirty, cheerful relaxed surfer dude voice, friendly and shameless."+E_,
 host="Male, American, forty-five, hyperactive TV infomercial host, big bright punchy salesman voice, huge smile, rising energy."+E_)
FX=dict(goo='asetrate=26400,aresample=48000,atempo=0.9091',spidey='asetrate=24720,aresample=48000,atempo=0.9709')
trip=[
('linda',"Just make two trips.","Tired, reasonable, slight sigh, she has said this a hundred times. Brisk."),
('mike',"Two trips is how my father DIED.","Dark, grave, dramatic, like a war veteran. Brisk."),
('linda',"Your father's ALIVE.","Quick flat correction, dry disbelief."),
('mike',"Not to ME.","Low, bitter, wounded whisper-growl."),
('mom',"Need a hand, dear?","Sweet and helpful, quick."),
('mike',"I'm not WEAK, Margaret!","Strained shout through clenched teeth, carrying something very heavy, veins popping. Fast."),
('mom',"You're purple.","Calm, matter of fact, unimpressed."),
('linda',"You're back!","Bright pleased surprise, quick."),
('mike',"One... trip.","Completely out of breath, wheezing, proud, about to faint."),
('linda',"Where's the milk?","Casual innocent question, sweet."),
('mike',"Still! One! Trip!","Growling stubborn effort, each word forced out separately with a grunt."),
('linda',"Does anything else stretch?","Slow, playful, teasing curiosity, raised eyebrow."),
('mom',"Asking for a friend!","Cheeky, giggling, calling from downstairs."),
]
soak=[
('linda',"Mike. The PAN.","Flat, patient warning."),
('mike',"It's soaking.","Lazy, not looking up from his phone, bored."),
('linda',"MIKE! It grew HAIR!","Alarmed shout, disgusted."),
('mike',"It's soaking.","Same lazy bored tone, slightly annoyed."),
('linda',"Mike? It BLINKED.","Nervous frightened whisper."),
('mike',"At least SOMEONE looks at me.","Self-pitying, bitter mutter."),
('goo',"Morning, Dad!","Super cheerful, bright."),
('mike',"I'm not your DAD!","Panicked hoarse shout."),
('goo',"That's what Mom said.","Innocent, matter of fact, sweet."),
('linda',"He did the DISHES!","Thrilled, amazed, in love. Quick."),
('mike',"That's MOLD!","Furious desperate yell, very quick."),
('linda',"He's mold... with a JOB.","Cool, dreamy, proud, cutting on the last word."),
('goo',"Is Dad okay out there?","Worried, small and sweet."),
('linda',"Leave him. He's soaking.","Cold, calm, satisfied, slow last two words."),
]
spider=[
('narr',"The husband. Protector of the home.","Hushed reverence. Steady pace."),
('linda',"SPIDER!","Very short piercing terrified scream."),
('narr',"He smells danger. He brings... a slipper.","Suspenseful whisper, then dry disappointment."),
('mike',"I've got this.","Cocky, low, trying to sound like an action hero."),
('narr',"He has NOT got this.","Dry, flat, deadpan."),
('mike',"It took my slipper.","Shocked, quiet, humiliated. Quick."),
('narr',"The spider is now the man of the house.","Solemn, respectful announcement. Steady pace."),
('linda',"So... what do we do?","Frightened whisper, quick."),
('narr',"The couple choose a calm, sensible solution.","Warm, approving, completely serious."),
('linda',"Did we get it?","Breathless, hopeful, exhausted."),
('mike',"We got it.","Smug, satisfied, exhausted."),
('narr',"They did not get it.","Dry, flat, deadpan, quick."),
('spidey',"Marshmallow?","Polite sweet offer, rising question."),
]
nora=[
('lawyer',"Nora! What did his WIFE ask you?","Dramatic courtroom question, pointing. Brisk."),
('nora',"Monday. Is snoring a crime?","Even, pleasant, neutral reading."),
('nora',"Tuesday. Is it a crime, if he deserves it?","Even, pleasant, neutral reading."),
('linda',"Objection! He snores like a TRUCK!","Outraged shout, jumping up from her chair."),
('nora',"Playing: husband snoring.","Cheerful, even, neutral."),
('mom',"NOT guilty!","Quick loud decisive shout, delighted."),
('mike',"HEY!","One short outraged hoarse yell."),
('lawyer',"Then who ordered the SHOVEL?","Triumphant, accusing, suspenseful."),
('nora',"You did, Your Honor.","Even, pleasant, completely neutral."),
('judge',"Case DISMISSED!","Panicked hurried shout, voice cracking."),
]
chat=[
('mike',"My wife's cooking tastes like a crime scene.","Chuckling to himself while typing, smug whisper, very pleased with his joke."),
('mike',"Send to Dave.","Casual, smug, lazy."),
('mike',"That's not DAVE.","Sudden horror, voice rising into a panicked yelp."),
('mom',"I TOLD you, Linda.","Icy, smug, disapproving."),
('mike',"Delete! Delete! DELETE!","Frantic hoarse panic, louder every time, fast."),
('linda',"We all saw it.","Quiet, ice cold, very calm, threatening."),
('linda',"Dinner's READY.","Sing-song, far too sweet, dangerous."),
('mike',"I'm not HUNGRY!","Terrified whimpering yell."),
('linda',"Yes... you are.","Low, slow, deadly calm threat."),
('steve',"Hey, family!","Big cheerful hello, laid back."),
]
part=[
('host',"Is YOUR husband always at work?","Fake concern, pointing at the viewer, fast."),
('linda',"Every single DAY!","Overacted happy commercial smile, wink in the voice. Fast."),
('host',"Introducing... the BIG WARDROBE!","Huge showman reveal, fast build up."),
('host',"Fits COATS! Fits SHOES! Fits STEVE!","Punchy fast list, rising excitement."),
('steve',"Hi!","Short, friendly, relaxed."),
('mike',"Honey, I'm home!","Happy, tired, warm sing-song, suspecting nothing."),
('mike',"WHO is THAT?","Outraged confused yell, quick."),
('linda',"He came with the wardrobe.","Quick, calm, innocent, shameless."),
('host',"But WAIT! There's MORE!","Explosive excitement, fast."),
('mike',"How many are IN there?!","Desperate rising panic, fast, voice cracking."),
('host',"Order now, and get a FREE divorce lawyer!","Very fast energetic sales pitch."),
('lawyer',"Call me!","Quick, smooth, charming, wink."),
]
S['narrw']="Male, American, sixty-five, deep gravelly war documentary narrator, slow, grave and dramatic, close to the microphone. Perfectly serious."
war=[
('narrw',"Every marriage has one war.","Low, ominous, solemn opening line of a war film."),
('mike',"Honey? Are you stealing the blanket?","Freezing, half asleep, whispering with a shiver, slightly hurt."),
('linda',"I'm asleep.","Sleepy fake innocent, sweet, obviously lying."),
('linda',"Your feet are FREEZING!","Shocked shriek, then outraged, fast."),
('mike',"I'm asleep.","Smug, copying her, sing-song sleepy, very pleased with himself."),
('mike',"What is that SMELL?","Horrified, choking, trying not to breathe, voice cracking."),
('linda',"Good night.","Sweet, victorious, evil little smile in the voice. Quick."),
('narrw',"By four A.M., it got serious.","Grave, heavy, dramatic pause after the time."),
('linda',"That was my grandmother's.","Quiet, heartbroken, stunned."),
('mike',"We could... cuddle?","Shy, hopeful, shivering, voice small."),
('linda',"Fine.","Reluctant, defeated sigh, a tiny bit pleased."),
('linda',"There's another blanket in the closet.","Casual, flat, matter of fact, as if it is nothing."),
('mike',"Since WHEN?","Stunned, betrayed, voice rising."),
('linda',"Since the wedding.","Sweet, calm, completely shameless."),
('mike',"Finally... warm.","Deep blissful relieved sigh, melting, nearly crying with happiness."),
('linda',"Those are MINE.","Cold, quick, final."),
]
