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
        self.raw = ""
        self.bit = 0

    #I could sep but... I don't care
    def evalToNum(self, d,v,b):
        #d = ""
        #v = 0.0
        #b = 0
        self.raw = d
        self.val = v
        self.bit = int(b) & 0xFFFFFFFF

    #ONLY FOR USE ON VERIFIED INPUT x_x !!!
    @classmethod
    def _to_res32(cls, val) -> "Num":

        f32 = float(n.float32(val))
        bit = int(n.float32(f32).view(n.uint32))
        ob = cls([f"{f32:.9}"])
        ob.evalToNum(f"{f32:.9g}", f32, bit)
        return ob

    def __add__(self, o: "Num") -> "Num":
        return Num._to_res32(self.val + o.val)

    def __sub__(self, o: "Num") -> "Num":
        return Num._to_res32(self.val - o.val)

    def __mul__(self, o: "Num") -> "Num":
        return Num._to_res32(self.val * o.val)

    def __truediv__(self, o: "Num") -> "Num":
        if o.val == 0:
            raise ZeroDivisionError("NO DIVIDE BY ZERO")
        return Num._to_res32(self.val / o.val)


    #THESE ARE THE REAL DISPLAYS TO OUTPUT
    @property
    def disHex(self) -> str:
        return f"{self.bit:08X}"

    @property
    def disFP(self) -> str:
        return f"{self.val:.9g}"

    @property
    def disBin(self) -> str:
        return f"{self.bit:032b}"

    @property
    def disSEM(self) -> str:
        b = self.disBin
        return f"{b[0]} {b[1:9]} {b[9:]}"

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
        b = int(n.float32(v).view(n.uint32))
        super().evalToNum(d,v,b)

    def parseNum(self,inp):
        num = float(inp)
        if not m.isfinite(n.float32(num)):
            raise ValueError("Value is not finite or it exceeds 32-bits")
        return inp

class HEX(Num):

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
        #Validate size too
        cln = inp.strip().removeprefix("0x").removeprefix("0X")
        if cln.startswith("-") or len(cln) > 8:
            raise ValueError("")
        num = int(cln, 16)
        #realistcally this here could autoconvert the hex into an int but I'll recast as str for now
        return hex(num)         

class StdHEX(FP):

    def parseNum(self,inp):
        return super().parseNum(str(int(inp, 16)))

class SEM(Num):

    def __init__(self,val):
        if isinstance(val, str):
            val = val.strip().split()
        elif not isinstance(val, list):
            raise TypeError

        if len(val) == 1 and len(val[0]) == 32:
            s = val[0]
            val = [s[0], s[1:9], s[9:]]
        
        if len(val) != 3:
            raise ValueError("Expected 3 parts")
            
        l = []
        for p, maxx in zip(val, (1,8,23)):
            cln = self.cleanInput(p)[0]
            if len(cln) > maxx:
                    raise ValueError(f"Part exceeds the {maxx} bits limit")
            l.append(cln.zfill(maxx))
        super().__init__(l)
        #else:
        #super().__init__(self.cleanInput(val))
        self.evalToNum()     
            #i = 1
            #try:
            ##    for e in val:
            #        #the first hack cuz I'm lazy
            #        match i:
            #            case 1:
            #                if len(e) > 1:
            #                    raise ValueError
            #            case 2:
            #                if len(e) > 8:
            #                    raise ValueError
            #            case 3:
            #                if len(e) > 23:
            #                    raise ValueError

            #        l.append(self.cleanInput(e)[0])
            #        i += 1
            #except(ValueError,TypeError):
            #    l = []
            
            

    #This sanitizes the input float string and returns a list of our floats/ints as numbers
    #def cleanInput(self,inp) -> list:
        #return super().cleanInput(inp)        

    def evalToNum(self):
        d = " ".join(self.val)
        b = int("".join(self.val),2)
        v = float(n.uint32(b).view(n.float32))
        super().evalToNum(d,v,b)

    def parseNum(self,inp):
        if any(nono not in "01" for nono in inp):
            raise ValueError
        int(inp, 2)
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
        cln = inp.strip().removeprefix("0b").removeprefix("0B")
        if cln.startswith("-") or len(cln) > 32:
            raise ValueError("")
        int(cln, 2)
        return cln     

class StdBN(FP):

    def parseNum(self, inp):
       return super().parseNum(str(int(inp,2)))


    
