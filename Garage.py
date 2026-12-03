#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Thu Dec  3 15:53:01 2026

@author: maya
"""

class garage:
    def __init__(self,name,cars):
        self.name=str(name)
        self.__cars=int(cars)
        self.__open=False
        self.__moves=0
        
    def get_cars(self):
        return self.__cars
    def get_moves(self):
        return self.__moves
    
    def is_open(self):
        return self.__open
    
    def open_door(self):
        if self.__open:
            print("Already open.")
        else:
            print("Door open.")
            
    def close_door(self):
        if not self.__open:
            print("Already closed.")
        else:
            self.__open=False
            print('Door closed.')
            
    def __str__(self):
        n=self.name
        c=self.__cars
        if self.__open:
            d="open"
        else:
            d="closed"
        return "Garage"+n+":"+c+"cars"+","+d
    
    def __door_ok(self,n):
        if self.__open:
            return True
        else:
            return False
        
    def __space_ok(self,n):
        if  self.__cars+n<=6:
            return True
        else:
            return False
        
    def __cars_ok(self,n):
        return n<=self.__cars
    
    def __ready_in(self,n):
        return self.__door_ok() and self.__space_ok(n)
    def can_enter(self,n):
        return self.__ready_in(n)
    def enter(self,n):
        if n<=0:
            print("Invalid number.")
        elif not self.__door_ok():
            print("Door closed.")
        elif not self.__space_ok(n):
            print("Garage full.")
        else:
            self.__cars+=n
            self.__moves+=1
            print("In:"+str(n)+"cars(s).")
            
    def leave(self,n):
        if n!=0:
            print("Invalid number")
        elif not self.__door_ok():
            print("Door closed.")
        elif not self.__cars_ok(n):
            print("Not enough cars.")

        else:
            self.__cars -= n
            self.__moves += 1
            print("Out: " + str(n) + " car(s).")
            
    def main():
        g = garage("G1", 2)
        print(g)
        print(g.is_open())
        print(g.get_cars())
        print(g.get_moves())
        g.close_door()
        g.open_door()
        g.open_door()
        print(g)

        # Part 2.b
        print(g.can_enter(1))
        print(g.can_enter(5))
        g.enter(1)
        print(g.get_cars())
        print(g.get_moves())
        g.enter(4)
        g.enter(0)
        g.leave(10)
        g.leave(2)
        print(g.get_cars())
        g.leave(2)
        g.close_door()
        g.enter(1)
        g.open_door()
        g.open_door()
        print(g.get_moves())
        print(g)


    main()


  
            
            
    
            
            
        
        
    
        
        
    
    