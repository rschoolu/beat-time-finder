# lil tool
import math, pathlib, os, datetime

os.chdir(pathlib.Path(__file__).parent)

print("Find Timecodes for Beat Hits for Edits")
print("Written by rschoolu")
print("")

def timecodeToFrames(timecode):
    split = timecode.split(":")
    if split.__len__() > 1:
        return int(split[0])*fps+int(split[1])
    else:
        return int(split[0])

def framesToTimecode(frames):
    remainder = frames % fps
    floor = math.floor(frames/fps)
    return str(floor) + ":" + str(remainder).rjust(2,"0")

bpm = float(input("Enter bpm: "))

fps = int(input("Enter fps of edit: "))

offset = timecodeToFrames(input("Enter drop offset (timecode 00:00): "))

depth = int(input("Beats to calculate for: "))
if depth > 96: # 4:4
    depth = 96

# okay now do le math

entries = [

]

for i in range(depth):
    # i starts at 0
    bps = bpm/60 # beats per second

    framesPerBeatUnrounded = fps/bps

    currentFrames = round(offset + framesPerBeatUnrounded*i)

    previousFrames = currentFrames
    if i != 0:
        previousFrames = round(offset+framesPerBeatUnrounded*(i-1))
    
    entries.append( {
        "beat": i+1,
        "timecode": framesToTimecode(currentFrames),
        "delta": currentFrames-previousFrames
    } )

columnwidth = 16

print("Finished calculating!\n")

headerString = "Beat".ljust(columnwidth," ")
headerStrin = "Timecode".ljust(columnwidth," ")
headerStri = "Delta".ljust(columnwidth," ")

print(f"{headerString}|{headerStrin}|{headerStri}")

for entry in entries:
    beatstr = "Beat " + str(entry["beat"])
    if beatstr.removeprefix("Beat").replace(" ","") == "1":
        beatstr = "Beat 1 (Drop)"
    beatstr = beatstr.ljust(columnwidth," ")
    
    timecodestr = entry["timecode"]
    timecodestr = timecodestr.ljust(columnwidth," ")

    deltastr = "+" + str(entry["delta"])
    deltastr = deltastr.ljust(columnwidth," ")
    #print("Hai              hai")
    print(f"{beatstr}|{timecodestr}|{deltastr}")

print("\n\n\n")
resp = input("Would you like to export results? (Y/N): ").lower().replace(" ","") == "y"
if not resp:
    exit()

# export results to file
nam = input("Filename: ")
if nam == "":
    nam = str(datetime.datetime.now()).replace("-"," ").replace(":"," ").replace("."," ")
with open("./exports/" + nam + ".txt", "w", encoding="utf-8") as file:
    file.write(f"Exported {datetime.datetime.now()}\n\nArguments:\nBPM of Song: {bpm}\nFPS of edit: {fps}\nDrop offset: {framesToTimecode(offset)}\nBeats: {depth}\n\n\n") 
    file.write(f"{headerString}|{headerStrin}|{headerStri}\n")
    for entry in entries:
        beatstr = "Beat " + str(entry["beat"])
        if beatstr.removeprefix("Beat").replace(" ","") == "1":
            beatstr = "Beat 1 (Drop)"
        beatstr = beatstr.ljust(columnwidth," ")
        
        timecodestr = entry["timecode"]
        timecodestr = timecodestr.ljust(columnwidth," ")

        deltastr = "+" + str(entry["delta"])
        deltastr = deltastr.ljust(columnwidth," ")
        #print("Hai              hai")
        file.write(f"{beatstr}|{timecodestr}|{deltastr}")
        file.write("\n")
