exec(open("vo/listen.py").read().split("for v in V:")[0].replace("listen.txt", "final.txt"))
ask("FINAL", [part("final"), "This is the finished sound of a short teaser. 1) Transcribe the Persian speech in Latin phonetics with start and end seconds. 2) Is any word masked by the music or effects? 3) Is the mood dark true-crime? 4) Any click, echo or distortion problem? Be critical."])
