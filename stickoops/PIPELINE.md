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
   - YouTube (account youtube_frow-patmos = StickOops_0o0, @stickoops-0o0-x, channel UCXHIuTQVuYRxW3shnrk-Syg): paste stickoops/yt_upload.py into the workbench. A) default_channel() is StickOops: upload() (resumable, full metadata, publish_at schedules it). B) it is not (since 15 Dec ~15:50 the default is BLOODLINE - never touch it): upload_via_tool() private (Composio's tool broke 16-28 MB files on 15 Dec, so check it), then make_public() at the slot from the 05:20 posting task. Either way wait_processed() must say processed; if B fails, send the user the 1080p file + title/description/tags to upload in the app. categoryId 23, en, madeForKids false.
   - Facebook: FACEBOOK_PUBLISH_PAGE_REEL page 1520846821119903, file_url, video_state SCHEDULED, scheduled_publish_time.
   - Instagram: the daily 05:28 Colombo routine publishes (IG API cannot schedule): container with video_url + cover_url, poll FINISHED, media_publish. Max 5 hashtags.
8. Record everything in stickoops_log.json "episodes"; send the user the video + a short Tamil status.

## Quality upgrade (Dec 15, user: "high quality, 4K, better scripts, separate voices and characters, better editing")
- Template episode: ep03.py (+ chars3.py: Lawyer/Wife/Husband/PhotoKid with BigHands arms and suit sleeves; scene3.py: lawyer's office). Copy it to epNN.py and change the cast, set, timeline and shots.
- Script: anthropic-skills:yt-script - 8 hooks scored with hookscore.py --mode short, beat sheet in epN/script.txt, scriptlint.py --voice stickoops/voice.md --series stickoops/series.md. Send the user the script in Tamil (scene by scene, what each line means) before animating.
- Voices: design a new VoxCPM reference per new character (vox_ref.py), then 2 takes per line (vox_lines.py); pick by ASR (asr_check.py) and pitch (librosa pyin). Rate limits: each new gradio Client counts against the HF API limit (429 after ~12 quick clients) and one Client runs only one generation at a time - use at most 6 clients in parallel, spaced out.
- Clean takes and caption timings: epN/proc_vox3.py (phrases must match the real pauses of each take).
- Stills review (render_hq.py <module> still t1,t2,... dir 0.5) -> contact sheet -> fix framing, hands in frame, no overlapping heads.
- Render: ./render4k.sh <module> <mix.wav> <out_4k.mp4> <out_1080.mp4> (the 4K file is only an internal master: upload ONLY the 1080p CRF 14 copy, on all 3 platforms - user 15 Dec 13:43: no 4K). Run ONE render at a time (two at once ran out of memory).
- Cover: epN/cover.py (strong reaction frame + 2-line title, 1080x1920).
