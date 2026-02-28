"""Stubs generated automatically from Nuke's internal interpreter."""
from __future__ import annotations
import sys
import typing
from typing import *
import nuke
import PySide6
from PySide6.QtWidgets import *
from PySide6.QtCore import Signal
from . import *
from typing import Any

class Viewer(Node):
    """

    """
    def __repr__(self, ) -> Any:
        """
        Return repr(self).
        """
        ...
    def __str__(self, ) -> Any:
        """
        Return str(self).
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
    def roi(self,) -> dict:
        """
        self.roi() -> dict
        Region of interest set in the viewer in pixel space coordinates.
        Returns None if the Viewer has no window yet.
        @return: Dict with keys x, y, r and t or None.
        """
        ...
    def roiEnabled(self,) -> Union[bool, None]:
        """
        self.roiEnabled() -> bool
        Whether the viewing of just a region of interest is enabled.
        Returns None if the Viewer has no window yet.
        @return: Boolean or None.
        """
        ...
    def setRoi(self, box:dict) -> None:
        """
        self.setRoi(box) -> None.
        Set the region of interest in pixel space.
        @param box: A dictionary with the x, y, r and t keys.@return: None.
        """
        ...
    def playbackRange(self,) -> int|float:
        """
        self.playbackRange() -> FrameRange.
        Return the frame range that's currently set to be played back in the viewer.@return: FrameRange.
        """
        ...
    def visibleRange(self,) -> int|float:
        """
        self.visibleRange() -> FrameRange.
        Return the frame range that is currently visible in the viewer.@return: FrameRange.
        """
        ...
    def frameCached(self,f) -> Any:
        """
        frameCached(f) -> Bool

        Determine whether frame /f/ is known to be in the memory cache.
        """
        ...
    def sendMouseEvent(self,) -> Any:
        """
        sendMouseEvent() -> Bool

        Temporary:
        Post a mouse event to the viewer window.
        """
        ...
    def recordMouse(self,) -> Any:
        """
        recordMouse() -> Bool

        Start viewer window mouse recording.@return: Recording started?
        """
        ...
    def recordMouseStop(self,) -> Any:
        """
        recordMouseStop()

        Stop viewer window mouse recording.
        """
        ...
    def replayMouseSync(self, xmlRecordingFilename) -> Any:
        """
        replayMouseSync(xmlRecordingFilename) -> Bool

        Start direct (synchronous) playback of a viewer window mouse recording.@param: Name of recording xml file to play@return: Replay succeeded?
        """
        ...
    def replayMouseAsync(self, xmlRecordingFilename) -> Any:
        """
        replayMouseAsync(xmlRecordingFilename) -> Bool

        Start timer based (asynchronous) playback of a viewer window mouse recording.@param: Name of recording xml file to play@return: Replay started?
        """
        ...
    def isPlayingOrRecording(self,) -> Any:
        """
        isPlayingOrRecording() -> Bool 

        @return: Is a recording being made or played?
        """
        ...
    def toggleMouseTrails(self,) -> Any:
        """
        toggleMouseTrails() -> Bool 

        Toggle mouse trails in the viewer window on/off.@return: Trails now showing?
        """
        ...
    def toggleWaitOnEvents(self,) -> Any:
        """
        toggleWaitOnEvents() -> Bool 

        Toggle whether asynchronous playback waits on each event.
        Otherwise events will be handled by the next nuke update.@return: Now waiting?
        """
        ...
    def capture(self,file) -> Any:
        """
        capture(file) -> None

        Capture the viewer image to a file.  Only jpg files are supported at present.  The image is captured immediately even if the viewer is mid-render.To capture a fully rendered image at a frame or frame range use nuke.render passing in the viewer node you want to capture.When using nuke.render the filename is specified by the 'file' knob on the viewer node.
        """
        ...
    def pauseUpdates(self,value) -> Any:
        """
        self.pauseUpdates(value) -> Bool

        Sets the viewer pauseUpdates state to value.
        """
        ...
    def __init__(self,  *args, **kwargs) -> Any:
        """
        Initialize self.  See help(type(self)) for accurate signature.
        """
        ...
    Class: Any = None
    addCallback: Any = None
    addKnob: Any = None
    allKnobs: Any = None
    autoplace: Any = None
    baseNode: Any = None
    bbox: Any = None
    canSetInput: Any = None
    channels: Any = None
    clearCallbacks: Any = None
    clearCustomIcon: Any = None
    cloneInstanceIndex: Any = None
    cloneInstanceNode: Any = None
    cloneInstances: Any = None
    clones: Any = None
    connectInput: Any = None
    deepSample: Any = None
    deepSampleCount: Any = None
    dependencies: Any = None
    dependent: Any = None
    error: Any = None
    executePythonCallback: Any = None
    fileDependencies: Any = None
    firstFrame: Any = None
    forceUpdateLocalization: Any = None
    forceValidate: Any = None
    format: Any = None
    frameRange: Any = None
    fullName: Any = None
    getLink: Any = None
    getNumKnobs: Any = None
    getStage: Any = None
    getTab: Any = None
    hasError: Any = None
    height: Any = None
    help: Any = None
    helpUrl: Any = None
    hideControlPanel: Any = None
    input: Any = None
    inputs: Any = None
    isClone: Any = None
    isCloneable: Any = None
    isLinked: Any = None
    isLocalizationOutdated: Any = None
    isLocalized: Any = None
    isSelected: Any = None
    knob: Any = None
    knobs: Any = None
    lastFrame: Any = None
    linkableKnobs: Any = None
    localizationProgress: Any = None
    lock: Any = None
    locked: Any = None
    maxInputs: Any = None
    maxOutputs: Any = None
    maximumInputs: Any = None
    maximumOutputs: Any = None
    metadata: Any = None
    minInputs: Any = None
    minimumInputs: Any = None
    name: Any = None
    numKnobs: Any = None
    opHashes: Any = None
    optionalInput: Any = None
    overrideKnob: Any = None
    parent: Any = None
    performanceInfo: Any = None
    pixelAspect: Any = None
    proxy: Any = None
    readKnobs: Any = None
    redraw: Any = None
    removeCallback: Any = None
    removeKnob: Any = None
    removeOverrideKnob: Any = None
    resetKnobsToDefault: Any = None
    rootNode: Any = None
    running: Any = None
    sample: Any = None
    screenHeight: Any = None
    screenWidth: Any = None
    selectOnly: Any = None
    setCustomIcon: Any = None
    setInput: Any = None
    setName: Any = None
    setSelected: Any = None
    setTab: Any = None
    setXYpos: Any = None
    setXpos: Any = None
    setYpos: Any = None
    showControlPanel: Any = None
    showInfo: Any = None
    shown: Any = None
    treeHasError: Any = None
    unlink: Any = None
    unlock: Any = None
    upstreamFrameRange: Any = None
    width: Any = None
    writeKnobs: Any = None
    xpos: Any = None
    ypos: Any = None
