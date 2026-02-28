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

class Sequence(SequenceBase):
    """
    Object for Sequences.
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
    def addTrack(self, track:Union[Any, Any]) -> Any:
        """
        self.addTrack(track) -> adds a video or audio track to the Sequence.

        @param track: video or audio track to add
        """
        ...
    def audioTrack(self, index:int) -> AudioTrack:
        """
        self.audioTrack(index) -> returns the audio track for the specified index.

        @param index: index of the audio track to return
        @return: hiero.core.AudioTrack
        """
        ...
    def audioTracks(self,) -> tuple:
        """
        self.audioTracks() -> returns a tuple with all of the audio tracks.

        @return: tuple of hiero.core.AudioTrack objects
        """
        ...
    def changeFramerateKeepFrames(self, toTimebase:int|float) -> Any:
        """
        self.changeFramerateKeepFrames(toTimebase) -> changes the timebase of the sequence, keeping frames of track items the same

        @param toTimebase: timebase to change to
        """
        ...
    def changeFramerateKeepTimecodes(self, toTimebase:int|float, roundingMode:int|float) -> Any:
        """
        self.changeFramerateKeepTimecodes(toTimebase, roundingMode) -> changes the timebase of the sequence, keeping timecodes of track items the same, according to the specified rounding mode

        @param toTimebase: timebase to change to
        @param roundingMode: rounding mode to use when converting timebases (hiero.core.TimeBase.kRoundNearest, hiero.core.TimeBase.kRound32Pulldown)
        """
        ...
    def clone(self,*args, **kwargs) -> Iterable:
        """
        self.clone() -> returns a deep copy of this object.

        @return: hiero.core.Sequence object

        WARNING - DEPRECATED ( clone ): This method is deprecated and will not be present in future versions of the Python API.
        This method has been replaced by copy().
        """
        ...
    def copy(self,) -> Iterable:
        """
        self.copy() -> returns a deep copy of this object.

        @return: hiero.core.Sequence object
        """
        ...
    def deserialize(self) -> Any:
        """
        self.deserialize() -> restore the sequence state from XML data

        @param rangeMin: The beginning of the timeline range effected by this change
        @param rangeMax: The end of the timeline range effected by this change
        """
        ...
    def guid(self,*args: Any, **kwargs: Any) -> Any:
        """

        """
        ...
    def importTracks(self, filePath:str) -> Any:
        """
        self.importTracks(filePath) -> imports all of the tracks from the file specified by the filePath argument.

        @param filePath: path to the file to import tracks from
        @return tracks: tuple of created tracks
        """
        ...
    def importTracksFromTimeBaseKeepFrames(self, filePath:str, srcTimebase:str) -> Any:
        """
        self.importTracksFromTimeBaseKeepFrames(filePath, srcTimebase) -> imports all of the tracks from the file specified by the filePath argument using the specified timebase.

        @param filePath: path to the file to import tracks from
        @param srcTimebase: timebase to use when reading the source file
        @return tracks: tuple of created tracks
        """
        ...
    def importTracksFromTimeBaseKeepTimecodes(self, filePath:str, srcTimebase:str, roundingMode:int|float) -> Any:
        """
        self.importTracksFromTimeBaseKeepTimecodes(filePath, srcTimebase, roundingMode) -> imports all of the tracks from the file specified by the filePath argument using the specified timebase.

        @param filePath: path to the file to import tracks from
        @param srcTimebase: timebase to use when reading the source file
        @param roundingMode: rounding mode to use when converting timebases (hiero.core.TimeBase.kRoundNearest, hiero.core.TimeBase.kRound32Pulldown)
        @return tracks: tuple of created tracks
        """
        ...
    def items(self,) -> tuple:
        """
        self.items() -> returns a tuple with all of the video tracks concatenated with all of the audio tracks. Can iterate over the video tracks first by using self.numVideoTracks. The audio tracks follow the video tracks in the tuple returned from this method.

        @return: tuple of hiero.core.VideoTrack and hiero.core.AudioTrack objects
        """
        ...
    def matchMedia(self, path:str) -> Any:
        """
        self.matchMedia(path) -> match media using the current rule configuration in hiero.core.conformer().

        @param path: path to the folder with the media to connect
        """
        ...
    def numAudioTracks(self,) -> int:
        """
        self.numAudioTracks() -> returns number of audio tracks contained by this sequence.

        @return: int
        """
        ...
    def numVideoTracks(self,) -> int:
        """
        self.numVideoTracks() -> returns number of video tracks contained by this sequence.

        @return: int
        """
        ...
    def reconnectMedia(self, path:str) -> Any:
        """
        self.reconnectMedia(path) -> For each of the Clips used by this Sequence, reconnects media found in the specified path.

        @param path: path containing media to reconnect to
        """
        ...
    def removeTrack(self, track:AudioTrack) -> Any:
        """
        self.removeTrack(track) -> removes the track from the Sequence.

        @param track: track to remove (hiero.core.AudioTrack or VideoTrack object)
        """
        ...
    def replaceClips(self, path:str) -> Any:
        """
        self.replaceClips(path) -> For each of the TrackItems in this sequence, replace it's Clip with media found in the specified path.

        @param path: path containing media to replace with
        """
        ...
    def serialize(self,) -> Any:
        """
        self.serialize() -> serialize the sequence object to XML
        """
        ...
    def trackItemAt(self, time:int) -> Any:
        """
        self.trackItemAt(time) -> returns the top-most video track item for the specified time that is enabled and has media.

        @param time: frame to get the trackitem for
        @return: hiero.core.TrackItem
        """
        ...
    def trackItemsAt(self, time:int, mediaType) -> tuple:
        """
        self.trackItemsAt(time, mediaType) -> finds enabled track items for the specified time, ordered from top-track to bottom-track (or for audio, min channel to max channel).

        @param time: frame to get the trackitems for
        @param mediaType: TrackItem.MediaType value specifying the media type of the track items to look for (defaults to kVideo)
        @return: tuple of hiero.core.TrackItem objects
        """
        ...
    def videoTrack(self, index:int) -> Any:
        """
        self.videoTrack(index) -> returns the video track for the specified index.

        @param index: index of the video track to return
        @return: hiero.core.VideoTrack
        """
        ...
    def videoTracks(self,) -> tuple:
        """
        self.videoTracks() -> returns a tuple with all of the video tracks.

        @return: tuple of hiero.core.VideoTrack objects
        """
        ...
    def __copy__(self,*args: Any, **kwargs: Any) -> Any:
        """

        """
        ...
    def _addClip(self, clip, time:int|float, videoTrackIndex:int=0, audioTrackIndex:int=-1) -> list:
        """
        Add a clip to a sequence, creating a TrackItem for each video/audio channel in the clip,
        adding them to the appropriate tracks and linking them together.  This has the same effect
        as dragging a clip from the Bin View to the Timeline View in the Hiero UI.

        @param clip: the clip to add
        @param time: the in time for created track items
        @param videoTrackIndex: index of the video track to add items to if the clip has video
        @param audioTrackIndex: index of the audio track to start adding items to if the clip has audio
        @return: list of created hiero.core.TrackItems
        """
        ...
    def _Sequence_addToNukeScript(self, script:str=None, additionalNodes=*args, disconnected:bool=False, masterTrackItem:str=None, includeEffects:str=True, outputToFormat:Iterable=None) -> None:
        """
        addToNukeScript(self, script)
        @param script: Nuke script object to add nodes to.
        @param includeRetimes: True/False include retimes
        @param retimeMethod: "Motion", "Blend", "Frame" - Knob setting for OFlow retime method
        @param additionalNodesCallback: callback to allow custom additional node per item function([Clip|TrackItem|Track|Sequence])
        @param offset: Optional, Global frame offset applied across whole script
        @param skipOffline: If True, offline clips are not included in the export
        @param mediaToSkip: List of MediaSources which should be excluded from the export
        @param disconnected: If True, tracks other than that containing the masterTrackItem are not connected to any inputs
        @param masterTrackItem: Used for controlling the script output if disconnected is specified
        @param includeEffects: If True, soft effects are included in the exported script
        @param outputToFormat: Format to use for output.  If not specified, the sequence's own format is used.
        @return: None

        Add nodes representing this Sequence to the specified script.
        If there are no clips in the Sequence, nothing is added.
        """
        ...
    PlayheadState: Any = None
    activePlayhead: Any = None
    addAnnotation: Any = None
    addTag: Any = None
    addTagToRange: Any = None
    annotations: Any = None
    autoDiskCacheMode: Any = None
    binItem: Any = None
    clearInTime: Any = None
    clearOutTime: Any = None
    clearPlayheadInTime: Any = None
    clearPlayheadOutTime: Any = None
    clearRange: Any = None
    disableSoftTrims: Any = None
    dropFrame: Any = None
    duration: Any = None
    editFinished: Any = None
    enableSoftTrims: Any = None
    format: Any = None
    framerate: Any = None
    inOutEnabled: Any = None
    inTime: Any = None
    isNull: Any = None
    metadata: Any = None
    name: Any = None
    outTime: Any = None
    playheadCount: Any = None
    playheadInTime: Any = None
    playheadOutTime: Any = None
    playheadState: Any = None
    playheadTime: Any = None
    posterFrame: Any = None
    project: Any = None
    rawView: Any = None
    razorAt: Any = None
    refreshInOutEnabled: Any = None
    removeAnnotation: Any = None
    removeTag: Any = None
    setActivePlayhead: Any = None
    setAutoDiskCacheMode: Any = None
    setDropFrame: Any = None
    setFormat: Any = None
    setFramerate: Any = None
    setInOutEnabled: Any = None
    setInTime: Any = None
    setName: Any = None
    setOutTime: Any = None
    setPlayheadEnabled: Any = None
    setPlayheadInTime: Any = None
    setPlayheadOutTime: Any = None
    setPlayheadTime: Any = None
    setPosterFrame: Any = None
    setSoftTrimsInTime: Any = None
    setSoftTrimsOutTime: Any = None
    setTimecodeStart: Any = None
    softTrimsEnabled: Any = None
    softTrimsInTime: Any = None
    softTrimsOutTime: Any = None
    tags: Any = None
    thumbnail: Any = None
    timecodeStart: Any = None
    timelineOffset: Any = None
    toString: Any = None
    writeAudioToFile: Any = None
