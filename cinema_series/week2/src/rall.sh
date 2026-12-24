cd /home/claude/toonml
for x in "spider 3_The_Spider" "photo 5_Safari_Photo" "nora 4_Not_Guilty" "chat 6_Wrong_Chat" "part 7_The_Big_Wardrobe" "soak 2_Its_Soaking" "trip 1_One_Trip"; do set -- $x; bash mk2.sh $1 $2 > $1/mk.log 2>&1; date >> $1/mk.log; echo $1 >> /tmp/tt/done; done
