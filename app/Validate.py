#this file is just to put some sanitizer stuff

#HEAVY WIP 
#REPEAT, WIP!!!!!!!!

#Aight gng Imma kermit sudoku

#can remove if numpy is 
import numpy as n
import math as m
from abc import ABC as Ab

#Base class to implement by subclass
#DO NOT INSTANTIATE BASE CLASS
class SanitizeInput(Ab):

    #If we use some num class then remove 
    #I TOLD YOU!!!
    def cleanInput(self,inp: str) -> list[str]:
        self.isAllowedInput(inp)
        cinput = inp.strip().split()
        #finIn = [ip if (ip := SanitizeInput.parseNum(self, cinp)) is not None else cinp for cinp in cinput]
        finIn = []
        for cinp in cinput:
            ip = SanitizeInput.parseNum(self, cinp)
            if ip is None:
                continue
            finIn.append(ip)
            
        if not finIn:
            raise TypeError("HALP")
        else:
            return finIn
        
    def isAllowedInput(self,inp) -> None:
        
        if not isinstance(inp, str):
           raise TypeError("Not a valid input")
            

    def parseNum(self,inp):
        try:
            if not isinstance(inp, str):
                return None
            return self.parseNum(inp)
        except (ValueError, TypeError):
            return None

    def reformatInput():
        pass

    #Not sure how we gon do this? Do we want number or do we box into class and unbox into num? I'll leave it open
#Can rename ig? but current name for clarity. 
#Do we want auto select in or do we choose select in?
#As is written, any "4 + 6" will -> [4,6] and the + will drop

#ARGHHHH I'll move this somewhere else later
class Num(SanitizeInput):
    def __init__(self, val: list[str]):
        #self.tp = int(tp)
        self.val = val
        self.disp = ""
        self.bit = 0

    #I could sep but... I don't care
    def evalToNum(self, d,v,b):
        #d = ""
        #v = 0.0
        #b = 0
        self.disp = d
        self.val = v
        self.bit = b

class Hex(Num):

    def __init__(self,val):
        #I'll just grab the first hex at l[0]
        super().__init__(self.cleanInput(val))
        self.evalToNum()

    #This sanitizes hex input and creates a list of the hexes (it's a list of str for now)
    #def cleanInput(self,inp) -> list:
        #return super().cleanInput(inp)
      
    def evalToNum(self):
        d = self.val[0]
        b = int(d, 16)
        v = float(n.uint32(b).view(n.float32))
        super().evalToNum(d,v,b)

    def parseNum(self,inp):
        num = int(inp, 16)
        #realistcally this here could autoconvert the hex into an int but I'll recast as str for now
        return hex(num)         


class SEM(Num):

    def __init__(self,val):
        if isinstance(val,list):
            l = []
            for e in val:
                l.append(self.cleanInput(e)[0])
            super().__init__(l)
        else:
            super().__init__(self.cleanInput(val))
        self.evalToNum()

    #This sanitizes the input float string and returns a list of our floats/ints as numbers
    #def cleanInput(self,inp) -> list:
        #return super().cleanInput(inp)        

    def evalToNum(self):
        d = " ".join(self.val)
        b = int("".join(self.val),2)
        v = float(n.uint32(b).view(n.float32))
        super().evalToNum(d,v,b)

    def parseNum(self,inp):
        int(inp, 2)
        return inp    
    
class FP(Num):

    def __init__(self,val):
        #I'll just grab the first hex at l[0]
        super().__init__(self.cleanInput(val))
        self.evalToNum()

    #This sanitizes the input float string and returns a list of our floats/ints as numbers
    #def cleanInput(self,inp) -> list:
        #return super().cleanInput(inp)
            
    def evalToNum(self):
        d = self.val[0] 
        v = float(d)
        b = n.float32(v).view(n.uint32)
        super().evalToNum(d,v,b)

    def parseNum(self,inp):
        num = float(inp)
        if isinstance(num, float) and not m.isfinite(num):
            raise ValueError("Value is not finite")
        return inp

class BN(Num):

    def __init__(self,val):
        #I'll just grab the first hex at l[0]
        super().__init__(self.cleanInput(val))
        self.evalToNum()

    #This sanitizes the input BN string and returns a list of BN
    #def cleanInput(self,inp) -> list:
        #return super().cleanInput(inp)   
         
    def evalToNum(self):
        d = self.val[0] 
        b = int(d,2)
        v = float(n.uint32(b).view(n.float32))
        super().evalToNum(d,v,b)

    def parseNum(self,inp):
        int(inp, 2)
        return inp     

     


    
