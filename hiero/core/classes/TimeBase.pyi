"""Stubs generated automatically from Nuke's internal interpreter."""
from __future__ import annotations
import typing
from typing import *
import hiero
import nuke
import PySide6
from PySide6.QtWidgets import *
from PySide6.QtCore import Signal
from . import *
from typing import Any

class TimeBase:
    """
    This class and all of it's methods are unavailable in Nuke. Calls to methods on this object type will raise an exception.
    """
    def __new__(self,*args, **kwargs) -> Any:
        """
        Create and return a new object.  See help(type) for accurate signature.
        """
        ...
    def __repr__(self, ) -> Any:
        """
        Return repr(self).
        """
        ...
    def __lt__(self, value, ) -> Any:
        """
        Return self<value.
        """
        ...
    def __le__(self, value, ) -> Any:
        """
        Return self<=value.
        """
        ...
    def __eq__(self, value, ) -> Any:
        """
        Return self==value.
        """
        ...
    def __ne__(self, value, ) -> Any:
        """
        Return self!=value.
        """
        ...
    def __gt__(self, value, ) -> Any:
        """
        Return self>value.
        """
        ...
    def __ge__(self, value, ) -> Any:
        """
        Return self>=value.
        """
        ...
    def __init__(self,  *args, **kwargs) -> Any:
        """
        Initialize self.  See help(type(self)) for accurate signature.
        """
        ...
    def staticmethod(self,function) -> Any:
        """
        staticmethod(function) -> method

        Convert a function to be a static method.

        A static method does not receive an implicit first argument.
        To declare a static method, use this idiom:

             class C:
                 @staticmethod
                 def f(arg1, arg2, argN):
                     ...

        It can be called either on the class (e.g. C.f()) or on an instance
        (e.g. C().f()). Both the class and the instance are ignored, and
        neither is passed implicitly as the first argument to the method.

        Static methods in Python are similar to those found in Java or C++.
        For a more advanced concept, see the classmethod builtin.
        """
        ...
    def convertTime(self,*args: Any, **kwargs: Any) -> Any:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def denominator(self,*args: Any, **kwargs: Any) -> Any:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def staticmethod(self,function) -> Any:
        """
        staticmethod(function) -> method

        Convert a function to be a static method.

        A static method does not receive an implicit first argument.
        To declare a static method, use this idiom:

             class C:
                 @staticmethod
                 def f(arg1, arg2, argN):
                     ...

        It can be called either on the class (e.g. C.f()) or on an instance
        (e.g. C().f()). Both the class and the instance are ignored, and
        neither is passed implicitly as the first argument to the method.

        Static methods in Python are similar to those found in Java or C++.
        For a more advanced concept, see the classmethod builtin.
        """
        ...
    def staticmethod(self,function) -> Any:
        """
        staticmethod(function) -> method

        Convert a function to be a static method.

        A static method does not receive an implicit first argument.
        To declare a static method, use this idiom:

             class C:
                 @staticmethod
                 def f(arg1, arg2, argN):
                     ...

        It can be called either on the class (e.g. C.f()) or on an instance
        (e.g. C().f()). Both the class and the instance are ignored, and
        neither is passed implicitly as the first argument to the method.

        Static methods in Python are similar to those found in Java or C++.
        For a more advanced concept, see the classmethod builtin.
        """
        ...
    def isNTSC(self,*args: Any, **kwargs: Any) -> Any:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def isValid(self,*args: Any, **kwargs: Any) -> Any:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def numerator(self,*args: Any, **kwargs: Any) -> Any:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def supportsDropFrames(self,*args: Any, **kwargs: Any) -> Any:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def toFloat(self,*args: Any, **kwargs: Any) -> Any:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def toInt(self,*args: Any, **kwargs: Any) -> Any:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def toRational(self,*args: Any, **kwargs: Any) -> Any:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def toRationalString(self,*args: Any, **kwargs: Any) -> Any:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def toString(self,*args: Any, **kwargs: Any) -> Any:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def __copy__(self,*args: Any, **kwargs: Any) -> Any:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    __hash__: Any = None
    RoundingMode: Any = None
    k24: Any = None
    k25: Any = None
    k30: Any = None
    k50: Any = None
    k60: Any = None
    k24NTSC: Any = None
    k30NTSC: Any = None
    k60NTSC: Any = None
