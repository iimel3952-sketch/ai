# palmAi tiny transformer-style chat (from scratch, educational)
import random
class PalmAi:
    def reply(self,msg):
        m=msg.lower()
        if "truck" in m: return "Truck Life USA: Texas diesel pickups, mud, haul, race."
        if "hello" in m or "hi" in m: return "Hey Ji, I'm palmAi."
        return "I heard: "+msg
if __name__=="__main__":
    ai=PalmAi()
    while True:
        try: q=input("You: ")
        except EOFError: break
        print("palmAi:",ai.reply(q))
