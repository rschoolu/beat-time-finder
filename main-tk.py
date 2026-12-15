# lil tool
# TKINTER VERSION
# (I would rather use pygame, but BWAH)
# BWAH, Moepi7, copyrighted...
import tkinter as tk # convention
from tkinter import ttk
import tkinter.simpledialog
import math, pathlib, os, datetime, sys
import pyglet

os.chdir(pathlib.Path(__file__).parent) # change directory

root = tk.Tk()
root.title("Beat Time Finder")

g_width = 600
g_height = 400

root.geometry(f"{g_width}x{g_height}")

# ai font help
if sys.platform == "win32":
    pyglet.options["win32_gdi_font"] = True

pyglet.font.add_directory("./resources/fonts")

gtc = "YosugaNoSoraFont"

logoFrame = ttk.Frame(root,width=g_width,height=g_height*0.1)

title = ttk.Label(logoFrame, text="Beat Time Finder",font=(gtc,18))

title.place(x=0, y=0)

# first lets make textboxes
logoFrame.place(x=0,y=0)

argsFrame = ttk.Frame(root,width=g_width/2,height=g_height)

tkEntries = {

}

def isTimeCode(string):
    if not string.__contains__(":"):
        return False
    try:
        parts = [int(p) for p in string.split(":")]
    except:
        return False
    if [isinstance(part,int) for part in parts].__contains__(False):
        return False
    return True

def timecodeToFrames(timecode,fps):
    split = timecode.split(":")
    if split.__len__() > 1:
        return int(split[0])*fps+int(split[1])
    else:
        return int(split[0])

def framesToTimecode(frames,fps):
    remainder = frames % fps
    floor = math.floor(frames/fps)
    return str(floor) + ":" + str(remainder).rjust(2,"0")

for i in range(4):
    guy = ["bpm","fps","offset","beats"][i]
    h = 30
    e = ttk.Entry(argsFrame,width=3*int(g_width/48))
    tkEntries[guy] = e
    e.place(x=int(g_width/8),y=h*i)
    ttk.Label(argsFrame,text=f"{guy.upper() if guy == "bpm" or guy == "fps" else guy.capitalize()}: ", font=(gtc,12)).place(x=0,y=h*i)

    def fixFPS(event):
        txt = event.widget.get()
        try:
            xxx = int(txt)
            if xxx > 0:
                pass
            else:
                0/0 # purposefully fail
        except:
            event.widget.delete(0, tk.END)
            event.widget.insert(0, "1")

    def fixFloat(event):
        txt = event.widget.get()
        try:
            xxx = float(txt)
            if xxx < 0:
                0/0 # purposefully fail
        except:
            event.widget.delete(0, tk.END)
            event.widget.insert(0, "0")

    def fixTimecode(event):
        txt = event.widget.get()
        try:
            if not isTimeCode(txt):
                localFPS = int(guy["fps"].get())
                event.widget.delete(0, tk.END)
                new = framesToTimecode(txt,localFPS)
                event.widget.insert(0, new)
        except:
            event.widget.delete(0, tk.END)
            event.widget.insert(0, "0:00")
                

    


    # thank you gemini for this code here:

    # 1. Run your save/update logic on FocusOut
    match guy:
        case "fps":
            e.insert(0,"30")
        case "bpm":
            e.insert(0,"100")
        case "offset":
            e.insert(0,"0:00")
        case "beats":
            e.insert(0,"16")


    if guy == "bpm":
        e.bind("<FocusOut>", fixFloat)
    elif guy == "fps" or guy == "beats":
        e.bind("<FocusOut>", fixFPS)
    elif guy == "offset":
        e.bind("<FocusOut>",fixTimecode)
        

    # 2. Make Return move focus to the main window, which triggers FocusOut
    e.bind("<Return>", lambda event: root.focus_set())

def onSubmit():
    # actually calculate the guy

    printTreeView.delete(*printTreeView.get_children())

    _bpm = float(tkEntries["bpm"].get())
    _fps = int(tkEntries["fps"].get())
    _offsetFrames = timecodeToFrames(tkEntries["offset"].get(),_fps)
    _beats = int(tkEntries["beats"].get())

    # most of the code is copied from the cli tool

    for i in range(_beats):
        # i starts at 0
        bps = _bpm/60 # beats per second

        framesPerBeatUnrounded = _fps/bps

        currentFrames = round(_offsetFrames + framesPerBeatUnrounded*i)

        previousFrames = currentFrames
        if i != 0:
            previousFrames = round(_offsetFrames+framesPerBeatUnrounded*(i-1))

        printTreeView.insert("",tk.END,values=(f"Beat {i+1}",framesToTimecode(currentFrames,_fps),f"+{currentFrames-previousFrames}"))
        
        #entries.append( {
        #    "beat": i+1,
        #    "timecode": framesToTimecode(currentFrames),
        #    "delta": currentFrames-previousFrames
        #})
    return

submitButton = ttk.Button(argsFrame,width=4*int(g_width/48),text="Calculate",command=onSubmit)
submitButton.place(x=0,y=30*4)

def onExport():
    nam = tk.simpledialog.askstring("", "Filename (without extensions):", parent=root)
    if nam == "":
        nam = str(datetime.datetime.now()).replace("-"," ").replace(":"," ").replace("."," ")

    _bpm = float(tkEntries["bpm"].get())
    _fps = int(tkEntries["fps"].get())
    _offsetFrames = timecodeToFrames(tkEntries["offset"].get(),_fps)
    _beats = int(tkEntries["beats"].get())

    with open("./exports/" + nam + ".txt", "w", encoding="utf-8") as file:
        file.write(f"Exported {datetime.datetime.now()}\n\nArguments:\nBPM of Song: {_bpm}\nFPS of edit: {_fps}\nDrop offset: {framesToTimecode(_offsetFrames,_fps)}\nBeats: {_beats}\n")
        file.write("Exported from Tkinter GUI version\n\n\n") # no nut november haha
        file.write(f"{"Beat".rjust(20)}|{"Timecode".rjust(20)}|{"Delta".rjust(20)}\n")
        for id in printTreeView.get_children():
            entry = printTreeView.item(id,"values")
            beatstr = entry[0]
            if beatstr.removeprefix("Beat").replace(" ","") == "1":
                beatstr = "Beat 1 (Drop)"
            beatstr = beatstr.ljust(20," ")
            
            timecodestr = entry[1]
            timecodestr = timecodestr.ljust(20," ")

            deltastr = entry[2]
            deltastr = deltastr.ljust(20," ")
            #print("Hai              hai")
            file.write(f"{beatstr}|{timecodestr}|{deltastr}")
            file.write("\n")

exportButton = ttk.Button(argsFrame,width=4*int(g_width/48),text="Export Results",command=onExport)
exportButton.place(x=0,y=30*5)

printTreeView = ttk.Treeview(root,height=20,columns=("beat", "timecode", "delta"),show="headings")

printTreeView.heading("beat", text="Beat")
printTreeView.heading("timecode", text="Timecode")
printTreeView.heading("delta", text="Delta")

printTreeView.column("beat", width=int((g_width/2)/3), anchor="w")
printTreeView.column("timecode", width=int((g_width/2)/3), anchor="w")
printTreeView.column("delta", width=int((g_width/2)/3), anchor="w")

#gemini lowkey wrote the code to stop the dragging sorry
def handle_click(event):
    if printTreeView.identify_region(event.x, event.y) == "separator":
        return "break"

def handle_motion(event):
    if printTreeView.identify_region(event.x, event.y) == "separator":
        printTreeView.configure(cursor="arrow")
        return "break"

printTreeView.bind("<Button-1>", handle_click)
printTreeView.bind("<Motion>", handle_motion)

argsFrame.place(x=0,y=30)

printTreeView.place(x=g_width/2,y=30,width=g_width/2,height=g_height-30)


root.mainloop()