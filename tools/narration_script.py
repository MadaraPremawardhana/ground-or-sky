# Every line Sort-o-Tron can say. Each clip is a list of sentences, rendered one by one with pauses.
# Ids are used by the game: welcome_N, q1..q10, warn_N, up_N, all_N, tie_N, same_N,
# most_<q>_<a|b>, calc, teams, twins_<k>, pair_<k>, hello.
CLIPS = {}
def add(cid, *segs): CLIPS[cid] = list(segs)

# lobby welcomes (names are shown on screen, not spoken)
for i, segs in enumerate([
    ["Welcome!"], ["Hello there!", "Come on in!"], ["Another one!", "Brilliant!"], ["Ooh, someone new!", "Hello!"],
    ["Welcome aboard!"], ["Hey!", "Glad you could make it!"], ["Lovely!", "Make yourself at home."], ["Hi!", "Grab a seat!"],
    ["Oh, hello!"], ["Yes!", "More players!"]], 1):
    add(f"welcome_{i}", *segs)

add("hello", "Hello everyone!", "I'm Sort-o-Tron three thousand...", "and I'll be your host today!")

# the questions
add("q1", "Right!", "Let's begin!", "Question one!", "Tabs...", "or spaces?")
add("q2", "Question two!", "Ooh, this one splits families.", "Cereal first...", "or milk first?")
add("q3", "Right!", "Question three!", "Your code works perfectly, first time.",
    "Do you ship it, because you're clearly a genius?", "Or do you panic... because something is very, very wrong?")
add("q4", "Question four!", "Which would you rather have... forever?", "Unlimited storage?", "Or unlimited internet speed?")
add("q5", "Question five!", "Brace yourselves.", "Would you rather fight one giant bug, that crashes everything?",
    "Or a hundred tiny bugs... that each do something weird?")
add("q6", "Question six!", "For a whole week, you can only text in...", "emojis?", "Or binary?")
add("q7", "Question seven!", "Your brand new password is...", "a long, random word you'll never remember?",
    "Or your pet's name, plus one, two, three?")
add("q8", "Question eight!", "If your life were a video game, would you play...", "story mode, and follow the quests?",
    "Or sandbox mode, and build whatever you want?")
add("q9", "Question nine!", "Pick one superpower!", "Talk to animals?", "Or control computers... with your mind?")
add("q10", "And now...", "the final question!", "This one decides your team name!", "Pick your ride to school.",
    "A robot dog, that carries your bag?", "Or strap on some wings... and fly?")

# last five seconds
for i, segs in enumerate([
    ["Ooh!", "Five seconds left!"], ["Oh oh!", "You're about to run out of time!"], ["Quick, quick, quick!", "Five seconds!"],
    ["Hurry up!", "The clock's ticking!"], ["Come on!", "Five seconds to go!"], ["Ooh, it's getting tense!", "Five seconds!"]], 1):
    add(f"warn_{i}", *segs)
# time's up
for i, segs in enumerate([["And...", "time's up!"], ["That's time!", "Phones down!"], ["Time's up, everyone!"],
                          ["Aaand...", "that's it!", "Time!"], ["Stop!", "Time's up!"]], 1):
    add(f"up_{i}", *segs)
# everyone answered early
for i, segs in enumerate([["Everyone's in!", "Impressive!"], ["Ooh, that was quick!", "Everyone's answered!"],
                          ["Full house!", "Everyone's locked in!"], ["Wow!", "Everyone's answered already!"]], 1):
    add(f"all_{i}", *segs)
# result comments
for i, segs in enumerate([["A perfect split!", "Chaos!"], ["Exactly half and half!", "Fascinating!"],
                          ["It's a dead heat!", "This room is divided!"]], 1):
    add(f"tie_{i}", *segs)
for i, segs in enumerate([["Total agreement!", "Very suspicious!"], ["Everyone picked the same answer!", "Are you all the same person?"]], 1):
    add(f"same_{i}", *segs)
SHORT = {1:("tabs","spaces"), 2:("cereal first","milk first"), 3:("shipping it","panicking"), 4:("unlimited storage","unlimited speed"),
         5:("the giant bug","the hundred tiny bugs"), 6:("emojis","binary"), 7:("the random password","your pet's name"),
         8:("story mode","sandbox mode"), 9:("talking to animals","mind control"), 10:("the robot dog","the wings")}
TEMPL = [lambda w: ["The room has spoken!", f"{w.capitalize()} wins!"],
         lambda w: ["Most of you went for...", f"{w}!"],
         lambda w: ["And...", f"{w} takes it!"]]
for q, (a, b) in SHORT.items():
    add(f"most_{q}_a", *TEMPL[q % 3](a)); add(f"most_{q}_b", *TEMPL[(q+1) % 3](b))

# the reveal
add("calc", "Hmm...", "let me think.", "Comparing every single answer...", "testing every possible split...", "and...", "done!")
add("teams", "Sorting complete!", "Meet the Byte Hounds!", "And the Cloud Gliders!")
NUM = ["zero","one","two","three","four","five","six","seven","eight","nine","ten"]
for k in range(7, 11):
    add(f"twins_{k}", "And our brain-twins, right there on screen...",
        "agreed on every single question!" if k == 10 else f"agreed on {NUM[k]} out of ten!", "Spooky!")
for k in range(1, 7):
    add(f"pair_{k}", "And today's closest match...", f"agreed on {NUM[k]} out of ten.", "What a wonderfully varied bunch you are!")

if __name__ == "__main__":
    import json, os, sys
    from speak import render
    out = sys.argv[1]; os.makedirs(out, exist_ok=True)
    total = 0
    for cid, segs in CLIPS.items():
        total += render(segs, os.path.join(out, cid + ".mp3"))
    json.dump({cid: " ".join(s) for cid, s in CLIPS.items()}, open(os.path.join(out, "_lines.json"), "w"), indent=0)
    print(len(CLIPS), "clips,", round(total), "seconds of audio")
