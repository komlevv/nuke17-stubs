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

class VideoTrack(TrackBase):
    """
    Object for manipulating video tracks.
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
    def addSubTrackItem(self, subTrackItem:SubTrackItem, subTrackIndex:int) -> Any:
        """
        self.addSubTrackItem(subTrackItem, subTrackIndex) -> Add a subtrack item to the track on the given sub-track index.
        This method will cut or delete sub-track items that overlap with the one being added.

        @param subTrackItem: a hiero.core.SubTrackItem object to add.
        @param subTrackIndex: the index of the sub-track to add to.
        @return: the added item
        """
        ...
    def addTrackItem(self, clip:Clip, position:int) -> TrackItem:
        """
        self.addTrackItem(clip, position) -> if the first parameter is a Clip object, the second parameter must be specified and this method creates a new track item and adds it to this video track at the given position.
        If the first parameter is a TrackItem, then this method just adds the track item specified.
        This method will cut or delete track items that overlap with the one being added.
        This method can only be called if the track has already been added to a Sequence.

        @param clip: a hiero.core.Clip object or a hiero.core.TrackItem object, to add to this video track.
        @param position: int; insert position. Do not specify if clip is a TrackItem.
        @return: hiero.core.TrackItem object
        """
        ...
    def blendMode(self,) -> str:
        """
        self.blendMode() -> returns a string representing the blend-mode as it appears in the Nuke Merge Node, if the VideoTrack object has blending enabled.

        @return: String containing the blend-mode
        """
        ...
    def clone(self,*args, **kwargs) -> Any:
        """
        self.clone() -> returns a deep copy of this object.

        @return: hiero.core.VideoTrack object

        WARNING - DEPRECATED ( clone ): This method is deprecated and will not be present in future versions of the Python API.
        This method has been replaced by copy().
        """
        ...
    def copy(self,) -> Any:
        """
        self.copy() -> returns a deep copy of this object.

        @return: hiero.core.VideoTrack object
        """
        ...
    def createTrackItem(self, name:str) -> TrackItem:
        """
        self.createTrackItem(name) -> creates a new track item.

        @param name: the name of the new track item
        @return: hiero.core.TrackItem object
        """
        ...
    def isBlendEnabled(self,) -> Union[True, False]:
        """
        self.isBlendEnabled() -> returns True if the VideoTrack object has blending enabled.

        @return: True or False
        """
        ...
    def isBlendMaskEnabled(self,) -> Union[True, False]:
        """
        self.isBlendMaskEnabled() -> returns True if the VideoTrack object has blend-masking enabled.

        @return: True or False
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
    def removeSubTrackItem(self, subTrackItem:SubTrackItem, option=None) -> Any:
        """
        self.removeSubTrackItem(subTrackItem, option=eRemoveLinkedItems) -> removes a sub-track item from this track.

        @param subTrackItem: the hiero.core.SubTrackItem to remove from this track
        @param option: options controlling the remove behavior. By default linked items are also removed.
        """
        ...
    def setAllViews(self,) -> Any:
        """
        self.setAllViews() -> assigns all views to a VideoTrack in the form of an empty string since that represents all views.
        An error is raised if the track doesn't have a project with multiple views.
        """
        ...
    def setBlendEnabled(self,) -> Any:
        """
        self.setBlendEnabled() -> enables or disables blending on the VideoTrack, if it is not locked or restricted.
        An error is raised if the track is locked or restricted.
        """
        ...
    def setBlendMaskEnabled(self,) -> Any:
        """
        self.setBlendMaskEnabled() -> sets whether blend-masking is enabled or not, if it is not locked or restricted.
        An error is raised if the track is locked or restricted.
        """
        ...
    def setBlendMode(self,) -> Any:
        """
        self.setBlendMode() -> sets the blend mode to be used, if it is not locked or restricted. Expected strings are NUKE Merge Node operations.
        An error is raised if the track is locked or restricted.
        """
        ...
    def setView(self,) -> Any:
        """
        self.setView() -> assigns a view on a VideoTrack.
        An error is raised if the track doesn't have a project with multiple views, or the specified view is invalid.
        """
        ...
    def splitViewsToTracks(self,) -> Any:
        """
        self.splitViewsToTracks() -> split the views to separate tracks on the Timeline.
        An error is raised if the track doesn't have a project with multiple views.
        """
        ...
    def subTrackItems(self,) -> tuple:
        """
        self.subTrackItems() -> returns a tuple with an entry for each sub track in this track, each entry being a tuple of items
        on the corresponding sub track.

        @return: tuple of hiero.core.SubTrackItem sub-class objects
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
    def view(self,) -> str:
        """
        self.view() -> returns a string representing the view assigned to the VideoTrack. An empty string is returned if the track has multiple views assigned.

        @return: String containing the view name
        """
        ...
    def __copy__(self,*args: Any, **kwargs: Any) -> Any:
        """

        """
        ...
    def _VideoTrack_addToNukeScript(self, script:str=None, additionalNodes:list=*args, disconnected:bool=False, includeEffects:bool=True) -> Any:
        """
        Add a Read node for each track item to the script with Merge or Dissolve nodes
        to join them in a sequence. TimeClip nodes are added to pad any gaps between clips.

        @param script: Nuke script object to add nodes to.
        @param additionalNodes: List of nodes to be added post read, passed on to track items
        @param additionalNodesCallback: callback to allow custom additional node per item function([Clip|TrackItem|Track|Sequence])
        @param includeRetimes: True/False include retimes
        @param retimeMethod: "Motion", "Blend", "Frame" - Knob setting for OFlow retime method
        @param offset: Optional, Global frame offset applied across whole script
        @param skipOffline: If True, offline clips are not included in the export
        @param mediaToSkip: List of MediaSources which should be excluded from the export
        @param disconnected: If True, items on the track are not connected and no constant nodes are added to fill gaps
        @param includeEffects: If True, clip-level soft effects will be included in the output
        """
        ...
    def createEffect(self, effectType:Node=None, cloneFrom=None, copyFrom=None, trackItem:int|float=None, timelineIn:int|float=None, timelineOut:int|float=None, subTrackIndex=None) -> EffectTrackItem:
        """
        self.createEffect(trackItem=None, timelineIn=None, timelineOut=None, subTrackIndex=None) -> Create an effect item and add it to the track.

        The effect's node will be of type effectType or if cloneFrom is given, will be a clone of that.  It will use timing either based on trackItem if given or timelineIn and timelineOut.  If none of these are specified,
        the effect will cover the full duration of the track's parent sequence.

        @param effectType: the node type to create a soft effect for

        @param cloneFrom: if given, the new effect item will be cloned from this

        @param copyFrom: if given, the new effect item will be copied from this

        @param trackItem: if specified, the effect will be linked to the track item and use the same timing

        @param timelineIn: the effect start time

        @param timelineOut: the effect end time

        @param subTrackIndex: if specified, will be placed on the appropriate sub-track, otherwise will be placed on a new sub-track

        @return: the created EffectTrackItem object
        """
        ...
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
