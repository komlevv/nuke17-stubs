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

class EffectTrackItem(SubTrackItem):
    """
    Class representing an effect on a sequence.  EffectTrackItem is derived from SubTrackItem and thus EffectTrackItem objects can be placed and trimmed on VideoTrack subtracks.
    The effect's node can be accessed with effect.node(), which can then be manipulated through the nuke Node API.To create effects, it is recommended you use the hiero.core.VideoTrack.createEffect() method.

    Usage:
    EffectTrackItem(effectType)
    EffectTrackItem(effectType, timelineIn, timelineOut)
    """
    def __new__(self,*args, **kwargs) -> Any:
        """
        Create and return a new object.  See help(type) for accurate signature.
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
    def clone(self,) -> Any:
        """
        self.clone() -> returns a deep copy of this object but, unlike copy(), this clones the underlying Nuke node so that the knobs are shared.
        """
        ...
    def copy(self,) -> Any:
        """
        self.copy() -> returns a deep copy of this object.
        """
        ...
    def declone(self,) -> Any:
        """
        self.declone() -> Declones the effect item. Has no effect if the item is not a clone.
        """
        ...
    def executeNode(self, frames:int) -> Any:
        """
        self.executeNode(frames) -> execute the effect item's node

        @param frames: a sequence of frame numbers to execute
        """
        ...
    def isValid(self,) -> Any:
        """
        self.isValid() -> Returns true if the effect item is in a valid state and position and false otherwise.
        """
        ...
    def node(self,) -> Any:
        """
        self.node() -> Node

        Get the node used to apply the effect.

        @return: The effect node.
        """
        ...
    def nodeHasError(self,) -> Any:
        """
        self.nodeHasError() -> Returns True if the node is in error.

        Note that an error on a node may not appear if it has not been rendered e.g. by the viewer, because, it may have not been validated.
        """
        ...
    def toString(self,) -> str:
        """
        self.toString() -> returns a description of the object. Equivalent to str(object).

        @return: string
        """
        ...
    def __copy__(self,*args: Any, **kwargs: Any) -> Any:
        """

        """
        ...
    def _EffectTrackItem_addToNukeScript(self, script, offset=0, inputs=1, startHandle=0, endHandle=0, addLifetime=True) -> Any:
        """

        """
        ...
    def _EffectTrackItem_isRetimeEffect(self) -> Any:
        """
        Check if an EffectTrackItem applies a retime.  Currently this only applies to TimeWarp effects. 
        """
        ...
    def __EffectTrackItem_name(self) -> str:
        """
        self.name() -> Get the name of the effect's node.

        @return: string
        """
        ...
    def __EffectTrackItem_setName(self, name) -> Any:
        """
        self.setName() -> Set the name of the effect's node.
        """
        ...
    descString: Any = None
    duration: Any = None
    guid: Any = None
    isEnabled: Any = None
    isNull: Any = None
    linkedItems: Any = None
    move: Any = None
    moveTrackItems: Any = None
    parent: Any = None
    parentSequence: Any = None
    parentTrack: Any = None
    project: Any = None
    sequence: Any = None
    setEnabled: Any = None
    setTimelineIn: Any = None
    setTimelineOut: Any = None
    subTrackIndex: Any = None
    timelineIn: Any = None
    timelineOut: Any = None
    trimIn: Any = None
    trimOut: Any = None
