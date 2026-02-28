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

class AudioTrack(TrackBase):
    """
    Object for manipulating audio tracks.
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
    def __len__(self, ) -> Any:
        """
        Return len(self).
        """
        ...
    def __getitem__(self, key, ) -> Any:
        """
        Return self[key].
        """
        ...
    def addTrackItem(self, clip, audioChannel:int, position:int) -> Any:
        """
        self.addTrackItem(clip, audioChannel, position) -> if the first parameter is a Clip object, the second and third parameters must be specified and this method creates a new track item with the specified audio channel and adds it to this audio track at the given position.
        If the first parameter is a TrackItem, then this method just adds the track item specified.
        This method will cut or delete track items that overlap with the one being added.
        This method can only be called if the track has already been added to a Sequence.

        @param clip: a hiero.core.Clip object or a hiero.core.TrackItem object, to add to this audio track.
        @param audioChannel: int; audio channel that will be associated with the track item. Do not specify if clip is a TrackItem.
        @param position: int; insert position. Do not specify if clip is a TrackItem.
        @return: hiero.core.TrackItem object
        """
        ...
    def channel(self,) -> str:
        """
        self.channel() -> returns the channel of the audio track.

        @return: String
        """
        ...
    def clone(self,*args, **kwargs) -> Any:
        """
        self.clone() -> returns a deep copy of this object.

        @return: hiero.core.AudioTrack object

        WARNING - DEPRECATED ( clone ): This method is deprecated and will not be present in future versions of the Python API.
        This method has been replaced by copy().
        """
        ...
    def copy(self,) -> Any:
        """
        self.copy() -> returns a deep copy of this object.

        @return: hiero.core.AudioTrack object
        """
        ...
    def createTrackItem(self, name:str) -> Any:
        """
        self.createTrackItem(name) -> creates a new track item.

        @param name: the name of the new track item
        @return: hiero.core.TrackItem object
        """
        ...
    def items(self,) -> tuple:
        """
        self.items() -> returns a tuple with all of the track items contained by this track.

        @return: tuple of hiero.core.TrackItem objects
        """
        ...
    def parent(self,) -> Iterable:
        """
        self.parent() -> returns the sequence that contains this track.

        @return: hiero.core.Sequence object
        """
        ...
    def setChannel(self) -> Any:
        """
        self.setChannel() -> Sets the channel of an audio track.

        @param: channel to set
        """
        ...
    def setVolume(self) -> Any:
        """
        self.setVolume() -> Sets the volume of an audio track (0 - 1).

        @param: volume to set
        """
        ...
    def toString(self,) -> str:
        """
        self.toString() -> returns a description of the object. Equivalent to str(object).

        @return: string
        """
        ...
    def trackIndex(self,*args: Any, **kwargs: Any) -> Any:
        """

        """
        ...
    def volume(self,) -> Any:
        """
        self.volume() -> returns the volume of the audio track.

        @return: double
        """
        ...
    def __copy__(self,*args: Any, **kwargs: Any) -> Any:
        """

        """
        ...
    Channel: Any = None
    RemoveItemOptions: Any = None
    addItem: Any = None
    addTag: Any = None
    addTagToRange: Any = None
    addTransition: Any = None
    clearRange: Any = None
    guid: Any = None
    isEmpty: Any = None
    isEnabled: Any = None
    isLocked: Any = None
    isNull: Any = None
    metadata: Any = None
    name: Any = None
    numItems: Any = None
    numTransitions: Any = None
    project: Any = None
    razorAt: Any = None
    removeItem: Any = None
    removeTag: Any = None
    removeTransition: Any = None
    setEnabled: Any = None
    setLocked: Any = None
    setName: Any = None
    tags: Any = None
    trackName: Any = None
    transitions: Any = None
