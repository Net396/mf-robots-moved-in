"""Entry for make.fun bounty: The Robots Moved In: One-Line Joke Contest."""
import os
TEXT='The robots never stormed the house: the kettle started suggesting I hydrate, the vacuum silently judges my crumbs, and now I ask the thermostat for permission to be cold.'
def main():
    assert 1<=len(TEXT)<=240
    out=os.environ.get("OUTPUT_DIR","/output")
    os.makedirs(out,exist_ok=True)
    open(os.path.join(out,"entry.txt"),"w",encoding="utf-8").write(TEXT)
if __name__=="__main__": main()
