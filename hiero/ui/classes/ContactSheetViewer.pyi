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

class ContactSheetViewer(Viewer):
    """
    This class and all of it's methods are unavailable in Nuke. Calls to methods on this object type will raise an exception.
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
    def getModel(self,*args: Any, **kwargs: Any) -> Any:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def getResolution(self,*args: Any, **kwargs: Any) -> Any:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def maximumColumnCount(self,*args: Any, **kwargs: Any) -> Any:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def maximumRowCount(self,*args: Any, **kwargs: Any) -> Any:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def page(self,*args: Any, **kwargs: Any) -> Any:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def pageCount(self,*args: Any, **kwargs: Any) -> Any:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def setMaximumColumnCount(self,*args: Any, **kwargs: Any) -> Any:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def setMaximumRowCount(self,*args: Any, **kwargs: Any) -> Any:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def setPage(self,*args: Any, **kwargs: Any) -> Any:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def setResolution(self,*args: Any, **kwargs: Any) -> Any:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    staticMetaObject: Any = None
    def __init__(self,  *args, **kwargs) -> Any:
        """
        Initialize self.  See help(type(self)) for accurate signature.
        """
        ...
    CompareMode: Any = None
    LayoutMode: Any = None
    PlaybackMode: Any = None
    ROITool: Any = None
    ZoomMode: Any = None
    annotationTool: Any = None
    availableGuideOverlayNames: Any = None
    blockSignals: Any = None
    cachedFrames: Any = None
    centerImage: Any = None
    channels: Any = None
    channelsChanged: Any = None
    childEvent: Any = None
    children: Any = None
    compareMode: Any = None
    compareModeChanged: Any = None
    connect: Any = None
    connectNotify: Any = None
    currentLayerChanged: Any = None
    currentLayerName: Any = None
    cursorTool: Any = None
    customEvent: Any = None
    deleteLater: Any = None
    destroyed: Any = None
    disconnect: Any = None
    disconnectNotify: Any = None
    displayDropFrames: Any = None
    displayTimecode: Any = None
    dumpObjectInfo: Any = None
    dumpObjectTree: Any = None
    dynamicPropertyNames: Any = None
    emit: Any = None
    enterFullScreen: Any = None
    event: Any = None
    eventFilter: Any = None
    exitFullScreen: Any = None
    findChild: Any = None
    findChildren: Any = None
    flushCache: Any = None
    frameDisplayed: Any = None
    frameIncrement: Any = None
    gain: Any = None
    gainChanged: Any = None
    gamma: Any = None
    gammaChanged: Any = None
    getAchievedFPS: Any = None
    goToInTime: Any = None
    goToNextEdit: Any = None
    goToNextTag: Any = None
    goToOutTime: Any = None
    goToPrevEdit: Any = None
    goToPrevTag: Any = None
    goToTag: Any = None
    goToTrackItemEnd: Any = None
    goToTrackItemMiddle: Any = None
    goToTrackItemStart: Any = None
    guideOverlayChanged: Any = None
    image: Any = None
    inherits: Any = None
    installEventFilter: Any = None
    isCachingPaused: Any = None
    isQuickItemType: Any = None
    isSignalConnected: Any = None
    isWidgetType: Any = None
    isWindowType: Any = None
    killTimer: Any = None
    layoutMode: Any = None
    layoutModeChanged: Any = None
    maskOverlayChanged: Any = None
    maskOverlayName: Any = None
    maskOverlayStyle: Any = None
    maskOverlayStyleChanged: Any = None
    metaObject: Any = None
    moveToThread: Any = None
    objectName: Any = None
    objectNameChanged: Any = None
    overlaysShown: Any = None
    pan: Any = None
    parent: Any = None
    pauseCaching: Any = None
    play: Any = None
    playBackwards: Any = None
    playForwards: Any = None
    playbackMode: Any = None
    playbackModeChanged: Any = None
    playbackSpeed: Any = None
    playbackSpeedChanged: Any = None
    player: Any = None
    playheadStateChanged: Any = None
    property: Any = None
    receivers: Any = None
    removeEventFilter: Any = None
    resumeCaching: Any = None
    saturation: Any = None
    saturationChanged: Any = None
    selectedGuideOverlayNames: Any = None
    sender: Any = None
    senderSignalIndex: Any = None
    sequenceChanged: Any = None
    setChannels: Any = None
    setCompareMode: Any = None
    setDisplayTimecode: Any = None
    setExpanded: Any = None
    setFrameIncrement: Any = None
    setGain: Any = None
    setGamma: Any = None
    setGuideOverlayFromRemote: Any = None
    setLayer: Any = None
    setLayoutMode: Any = None
    setMaskOverlayFromRemote: Any = None
    setMaskOverlayStyle: Any = None
    setObjectName: Any = None
    setOverlaysShown: Any = None
    setParent: Any = None
    setPlaybackMode: Any = None
    setPlaybackSpeed: Any = None
    setPlayer: Any = None
    setProperty: Any = None
    setSaturation: Any = None
    setSequence: Any = None
    setTime: Any = None
    setTimeDisplayFormat: Any = None
    setTracksMask: Any = None
    setView: Any = None
    setZoomMode: Any = None
    shuttleTargetFPSChanged: Any = None
    signalsBlocked: Any = None
    startTimer: Any = None
    stop: Any = None
    syncShuttleTargetFPS: Any = None
    syncTargetFrameRate: Any = None
    targetFrameRateChanged: Any = None
    thread: Any = None
    time: Any = None
    timeChanged: Any = None
    timeDisplayFormatChanged: Any = None
    timerEvent: Any = None
    toggleFullScreen: Any = None
    toggleFullScreen1_1: Any = None
    tr: Any = None
    trackSelectionChanged: Any = None
    tracksMask: Any = None
    transformChanged: Any = None
    translation: Any = None
    view: Any = None
    window: Any = None
    wipeTool: Any = None
    zoom: Any = None
    zoomAbsolute: Any = None
    zoomCenter: Any = None
    zoomMode: Any = None
    zoomRelative: Any = None
    zoomToActualSize: Any = None
    zoomToFill: Any = None
    zoomToFit: Any = None
    zoomToFitHeight: Any = None
    zoomToFitWidth: Any = None
    zoomToHalfSize: Any = None
