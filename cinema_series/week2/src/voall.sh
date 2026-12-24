VO=/root/.claude/skills/synced/a95940af-8934-462a-9c20-43c52aabc0b4_064d4247-8b58-43a2-8ee9-de35ac236e06/free-voiceover/vo.py
for n in trip spider nora photo chat part soak; do (cd $n && python3 $VO make script.txt --out m1 --format wav --voices "linda=af_bella+2,mike=am_fenrir,mom=bf_emma-2,goo=am_puck+4,spidey=am_puck+5,nora=af_kore,lion=bm_george-3,lioness=af_sarah-3,steve=am_eric" >vo.log 2>&1); done
python3 asr.py {trip,soak,spider,nora,photo,chat,part}/m1.wav > voall.txt 2>&1
