#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Tue Dec  1 14:22:44 2026

@author: maya
"""

class locker:
    def __init__(self,name,pin):
        self.name=name
        self.__pin=pin
        self.__closed=True
        self.__wrong=0 
        
        
    def get__wrong(self):
        return self.__wrong
    
    def is_closed(self):
        return self.__closed
    
    def __stuck(self):
        if self.__wrong>=3:
            return True
        else:
            return False
        
    def is_stuck(self):
        return self.__stuck()
    
    def close(self):
        if self.__stuck():
            print("Locker is stuck")
        elif self.__closed:
            print("Already closed")
        else:
            self.__closed=True
            print("Closed.")
    
    def set_pin(self,pin):
        if self.__closed:
            print("Cannot change pin")
        else:
            self.__pin=pin
            print("Pin changed")
            
    def __str__(self):
        if self.__stuck():
            s="stuck"
            
        elif self.__closed:
            s="closed"
            
        else:
            s="open"
            
        return "Locker"+ self.name + ":" + s
    
    def open(self,pin):
        if self.__stuck():
            print("Locker stuck.")
        elif not self.__stuck:
            print("Already open.")
            
        elif pin!=self.__pin:
            self.__wrong+=1
            print("Wrong pin.")
            
            if self.__stuck():
                print("Locker stuck.")
                
        else:
            self.__closed=False
            self.__wrong=0
            print("Open.")
            
    
    