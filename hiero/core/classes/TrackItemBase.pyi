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

class TrackItemBase:
    """
    Base class for objects which can exist on a timeline track which provides some common methods.  Not to be used directly.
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
    def __hash__(self, ) -> Any:
        """
        Return hash(self).
        """
        ...
    def __setattr__(self, name, value, ) -> Any:
        """
        Implement setattr(self, name, value).
        """
        ...
    def __delattr__(self, name, ) -> Any:
        """
        Implement delattr(self, name).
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
    def __bool__(self, ) -> Any:
        """
        True if self else False
        """
        ...
    def clone(self,*args, **kwargs) -> Any:
        """
        self.clone() -> returns a deep copy of this object.



        WARNING - DEPRECATED ( clone ): This method is deprecated and will not be present in future versions of the Python API.
        This method has been replaced by copy().
        """
        ...
    def copy(self,) -> Any:
        """
        self.copy() -> returns a deep copy of this object.
        """
        ...
    def duration(self,) -> Any:
        """
        self.duration() -> returns the timeline duration value for the item.

        @return: frames
        """
        ...
    def guid(self,*args: Any, **kwargs: Any) -> Any:
        """

        """
        ...
    def isEnabled(self,) -> Union[True, False]:
        """
        self.isEnabled() -> returns True if the track item is enabled.

        @return: True or False
        """
        ...
    def isNull(self,) -> Union[True, False]:
        """
        self.isNull() -> returns True if the track item is invalid.

        @return: True or False
        """
        ...
    def linkedItems(self,) -> tuple:
        """
        self.linkedItems() -> returns a tuple of track item objects linked to this one.

        @return: tuple of linked items
        """
        ...
    def move(self, time:int) -> Any:
        """
        self.move(time) -> moves the item in the sequence. This will keep the duration.

        @param time: frame value. If positive, the item moves right. If negative, the item moves left.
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
    def parent(self,) -> AudioTrack:
        """
        self.parent() -> returns the AudioTrack or VideoTrack that contains this item.

        @return: hiero.core.AudioTrack or hiero.core.VideoTrack object
        """
        ...
    def parentSequence(self,) -> Iterable:
        """
        self.parentSequence() -> returns the sequence for the current track item as a Python object, or None if no track or sequence is found.

        @return: hiero.core.Sequence | hiero.core.Clip
        """
        ...
    def parentTrack(self,*args: Any, **kwargs: Any) -> Any:
        """

        """
        ...
    def project(self,) -> Project:
        """
        self.project() -> returns the Project object that this is attached to, or None if the object is not attached to a project.

        @return: hiero.core.Project object
        """
        ...
    def sequence(self,) -> Iterable:
        """
        self.sequence() -> deprecated; use parentSequence() instead. Returns the sequence for the current track item as a Python object, or None if no track or sequence is found.

        @return: hiero.core.Sequence | hiero.core.Clip
        """
        ...
    def setEnabled(self, enabled) -> Any:
        """
        self.setEnabled(enabled) -> enables or disables the track item.

        @param enabled: Enabled state
        """
        ...
    def setTimelineIn(self, inTime:int) -> Any:
        """
        self.setTimelineIn(inTime) -> sets the timeline in value. Shrinks or grows the timeline duration, as appropriate.

        @param inTime: frame value
        """
        ...
    def setTimelineOut(self, outTime:int) -> Any:
        """
        self.setTimelineOut(outTime) -> sets the timeline out value. Shrinks or grows the timeline duration, as appropriate.

        @param outTime: frame value
        """
        ...
    def timelineIn(self,) -> Any:
        """
        self.timelineIn() -> returns the timeline in value for the track item.

        @return: frames
        """
        ...
    def timelineOut(self,) -> Any:
        """
        self.timelineOut() -> returns the timeline out value for the track item.

        @return: frames
        """
        ...
    def toString(self,) -> str:
        """
        self.toString() -> returns a description of the object. Equivalent to str(object).

        @return: string
        """
        ...
    def trimIn(self, time:int) -> Any:
        """
        self.trimIn(time) -> trims the left end of the item. This will grow or shrink the duration and the sourceDuration, but keep the playback speed.

        @param time: frame value. If positive, the item duration shrinks. If negative, the item duration grows.
        """
        ...
    def trimOut(self, time:int) -> Any:
        """
        self.trimOut(time) -> trims the right end of the item. This will grow or shrink the duration and the sourceDuration, but keep the playback speed.

        @param time: frame value. If positive, the item duration shrinks. If negative, the item duration grows.
        """
        ...
    def __copy__(self,*args: Any, **kwargs: Any) -> Any:
        """

        """
        ...
