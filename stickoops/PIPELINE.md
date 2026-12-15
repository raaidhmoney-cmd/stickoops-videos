# StickOops daily episode pipeline (all in /home/claude/funny)

1. Pick the next title from stickoops/stickoops_log.json "queue" (skip ones already in "episodes"). Tighten the script if the punchline is weak; keep hook <= 2 s, 20-30 s total.
2. Voices (free): openbmb/VoxCPM-Demo /generate(text, control_instruction, ref_wav, use_prompt_text, prompt_text, 2.0, False, False).
   Clone from ep2/voxref refs for consistency: dad_1.wav (husband/dad, deep), mom_2.wav (wife/mom, calm), boy_1.wav (boy).
   New characters: design a ref with control_instruction, save to ep2/voxref/<name>.wav and reuse forever. Make 2 takes per line.
   See ep2/vox_ref.py, ep2/vox_lines.py.
3. ASR check every take: ep2/asr_check.py (k2-fsa space, 'Medical dictation English' model). Pick takes; process with a copy of ep2/proc_vox.py (phrases -> caption groups, -17 LUFS lines).
4. Animate: copy ep02.py -> epNN.py (cast: toon.Kid, chars2.Dad/Mom/Neighbor; scene.draw_room; anim_lib captions/hook/grade; sound_lib SFX incl. vine_boom, crickets, slurp, heart_pop).
   Review stills: python3 epNN.py stills t1,t2,... -> contact sheets; fix eyes (shock = lid_up ~88, lid_down ~78), framing, overlaps with captions (y 1470).
5. Render: ep2/render_all.sh pattern (2 parallel halves + sound mix + concat), check ffprobe 1080x1920 30fps, -14 LUFS, no black frames, contact sheet of the final.
6. Cover: ep2/cover.py pattern (frame + 2-line title). Copy video+cover to /home/claude/stickoops-videos/epNN/, commit, push.
7. Publish for next 7 PM New York (00:00 UTC):
   - YouTube (youtube_frow-patmos, verify channel UCVgDha1zVu4-6JZp7YwADIA): workbench download raw URL -> upload_local_file -> YOUTUBE_UPLOAD_VIDEO private -> PUT videos status.publishAt, en-US, madeForKids false, categoryId 23.
   - Facebook: FACEBOOK_PUBLISH_PAGE_REEL page 1520846821119903, file_url, video_state SCHEDULED, scheduled_publish_time.
   - Instagram: the daily 05:28 Colombo routine publishes (IG API cannot schedule): container with video_url + cover_url, poll FINISHED, media_publish. Max 5 hashtags.
8. Record everything in stickoops_log.json "episodes"; send the user the video + a short Tamil status.
