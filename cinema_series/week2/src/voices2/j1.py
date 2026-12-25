import json
MA="Male, American, late thirties, slightly nasal scratchy tenor with a tired crack in it. Adult animated sitcom husband: dry, defeated deadpan that suddenly breaks into high panicked yelps. Very expressive comic acting, natural conversational rhythm, close microphone."
MB="Male, American, forty, low gravelly lazy baritone, half asleep, dumb confidence. Adult animated sitcom dad: mumbly and slow, then explodes in hoarse shouting. Very expressive comic acting, natural rhythm, close microphone."
LA="Female, American, mid thirties, rich smoky sassy voice with rasp, supremely confident. Adult animated sitcom wife: sugary sweet that turns to ice in one word, then furious shouting. Very expressive comic acting, natural rhythm, close microphone."
LB="Female, American, early thirties, bright sharp slightly nasal voice, fast and theatrical. Adult animated sitcom wife: sing-song sarcasm, dramatic gasps, high angry shrieks. Very expressive comic acting, natural rhythm, close microphone."
M="It's a good thumb. ... Honey! There's a LION! ... He eats PEOPLE! ... Two trips is how my father died. ... Not to me. ... It's soaking."
L="Take my picture! ... That's your THUMB! ... Where's my HEAD?! ... Tell him to wait. ... Finally! A real man. ... Your father's alive."
json.dump([['t/mA.wav',11,MA,M],['t/lA.wav',21,LA,L],['t/mB.wav',12,MB,M],['t/lB.wav',22,LB,L]],open('j1.json','w'))
