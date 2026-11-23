#this file is just to put some sanitizer stuff
#Note, might add a converter to create Num object from input

#HEAVY WIP 
#REPEAT, WIP!!!!!!!!

#can remove if numpy is 
import numpy as n
import math as m

#Base class to implement by subclass
class SanitizeInput:

    #If we use some num class then remove 
    @staticmethod
    def cleanInput(inp: str) -> list[str]:

        return inp.strip().split()
        
    @staticmethod
    def isAllowedInput(inp) -> None:
        
        #how is this going to work? are we feeding it str (easiest), num (annoying but easy), or Num class (harder but way more convienient) It'll start as string regardless, but it's important to know.
        #Also is it a string of inputs "1 + 2" or is it "1" "+" "2" or just "232 232 24" or "3434"
        if not isinstance(inp, str):
           raise TypeError("Not a valid input")
            

    @staticmethod
    def parseNum(inp):
        pass

    @staticmethod
    def reformatInput():
        pass

#Not sure how we gon do this? Do we want number or do we box into class and unbox into num? I'll leave it open
#Can rename ig? but current name for clarity. 
#Do we want auto select in or do we choose select in?
#As is written, any "4 + 6" will -> [4,6] and the + will drop

class HexSans(SanitizeInput):

    #This sanitizes hex input and creates a list of the hexes (it's a list of str for now)
    @classmethod
    def cleanInput(cls,inp) -> list:
        super().isAllowedInput(inp)
        cinput = super().cleanInput(inp)
        finIn = [ip if (ip := cls.parseNum(cinp)) is not None else cinp for cinp in cinput]
        if finIn:
            return finIn
        else:
            raise TypeError("Invalid Input")

    @staticmethod
    def parseNum(inp):
        try:
            if not isinstance(inp, str):
                return None
            num = int(inp, 16)
            #realistcally this here could autoconvert the hex into an int but I'll recast as str for now
            return hex(num) 
        except (ValueError, TypeError):
            return None
#TODO Clean this up to be Sign Exponent Mantissa input
#Will do later when I feel like it
class SEMSans(SanitizeInput):

    #Sanitizes SEM and will return a list of str SEM
    @classmethod
    def cleanInput(cls,inp) -> list:
        super().isAllowedInput(inp)
        cinput = super().cleanInput(inp)
        finIn = [ip if (ip := cls.parseNum(cinp)) is not None else cinp for cinp in cinput]
        if finIn:
            return finIn
        else:
            raise TypeError("Invalid Input")       
        

    @staticmethod
    def parseNum(inp):
        try:
            if not isinstance(inp, str):
                return None
            num = inp
            float(inp)
            #Again, will autoconvert to float since all SEM are float in python, but I will recast to str
            return num
        except (ValueError, TypeError):
            return None
    

class FPSans(SanitizeInput):

    #This sanitizes the input float string and returns a list of our floats/ints as numbers
    @classmethod
    def cleanInput(cls,inp) -> list:
        super().isAllowedInput(inp)
        cinput = super().cleanInput(inp)
        finIn = [ip if (ip := cls.parseNum(cinp)) is not None else cinp for cinp in cinput]
        if finIn:
            return finIn
        else:
            raise TypeError("Invalid Input")        

    @staticmethod
    def parseNum(inp):
        for typ in (int,float):
            try:
                num = typ(inp)
                #Tempfix
                if isinstance(num, float) and not m.isfinite(num):
                    return None
                return num 
            except (ValueError, TypeError):
                    continue
        return None
        
class BNSans(SanitizeInput):

    #This sanitizes the input binary (basex2) string and returns a list of our binary nums
    @classmethod
    def cleanInput(cls,inp) -> list:
        super().isAllowedInput(inp)
        cinput = super().cleanInput(inp)
        finIn = [ip if (ip := cls.parseNum(cinp)) is not None else cinp for cinp in cinput]
        if finIn:
            return finIn
        else:
            raise TypeError("Invalid Input")        

    @staticmethod
    def parseNum(inp):
        try:
            num = int(inp, 2)
            #Again again, will autoconvert to int since all bin are int in python, but I will recast to str
            return bin(num)
        except (ValueError, TypeError):
            return None
        
    
         
