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

class Viewer(QObject):
    """
    Object for manipulating viewers in Hiero. Get the currently active viewer by calling hiero.ui.currentViewer().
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
    def ROITool(self,) -> Any:
        """
        self.ROITool() -> return the ROI tool for this viewer
        """
        ...
    def annotationTool(self,) -> Any:
        """
        self.annotationTool() -> return the annotation tool for this viewer.
        """
        ...
    def availableGuideOverlayNames(self,) -> Any:
        """
        self.availableGuideOverlayNames() -> returns the names of all the guide overlays available in the viewer. Can only be called from the user interface thread. Use hiero.core.executeInMainThread if you need to call it from a non-ui thread.

        @return: The names of all the guide overlays available in the viewer
        """
        ...
    def cachedFrames(self,) -> Any:
        """
        self.cachedFrames() -> get the frames which are currently cached in the viewer.

        @return: set containing the indices of the cached frames
        """
        ...
    def centerImage(self,) -> Any:
        """
        self.centerImage() -> centers the viewer, resetting the pan values.
        """
        ...
    def channels(self,) -> Viewer:
        """
        self.channels() -> returns the current channels in the viewer. Can only be called from the user interface thread. Use hiero.core.executeInMainThread if you need to call it from a non-ui thread.

        @return: a Viewer clip player's current channels
        """
        ...
    def compareMode(self,) -> Viewer:
        """
        self.compareMode() -> returns the compare mode for the viewer. Can only be called from the user interface thread. Use hiero.core.executeInMainThread if you need to call it from a non-ui thread.

        @return: a Viewer.CompareMode object
        """
        ...
    def currentLayerName(self,) -> str:
        """
        self.currentLayerName() -> returns the name of the current channels layer the viewer. Can only be called from the user interface thread. Use hiero.core.executeInMainThread if you need to call it from a non-ui thread.

        @return: a Viewer clip player's channels layer name
        """
        ...
    def cursorTool(self,*args: Any, **kwargs: Any) -> Any:
        """

        """
        ...
    def displayDropFrames(self,) -> bool:
        """
        self.displayDropFrames() -> True if the drop frames are beingdisplayed on the time format (when timecode is displayed)

        @return: True if the display frames are being displayed
        """
        ...
    def displayTimecode(self,) -> bool:
        """
        self.displayTimecode() -> True if the timecode is being displayed on the time format

        @return: True if the timecode is being displayed
        """
        ...
    def enterFullScreen(self,) -> Any:
        """
        self.enterFullScreen() -> puts the viewer into full screen mode. Can only be called from the user interface thread. Use hiero.core.executeInMainThread if you need to call it from a non-ui thread.
        """
        ...
    def exitFullScreen(self,) -> Any:
        """
        self.exitFullScreen() -> takes the viewer out of full screen mode. Can only be called from the user interface thread. Use hiero.core.executeInMainThread if you need to call it from a non-ui thread.
        """
        ...
    def flushCache(self,) -> Any:
        """
        self.flushCache() -> flush the cache on the viewer and pause caching.
        """
        ...
    def frameIncrement(self,) -> int|float:
        """
        self.frameIncrement() -> returns the frame increment for the viewer. Can only be called from the user interface thread. Use hiero.core.executeInMainThread if you need to call it from a non-ui thread.

        @return: the number of frames to skip or nudge
        """
        ...
    def gain(self,) -> Viewer:
        """
        self.gain() -> returns the gain value for the viewer. Can only be called from the user interface thread. Use hiero.core.executeInMainThread if you need to call it from a non-ui thread.

        @return: a Viewer clip player's gain value
        """
        ...
    def gamma(self,) -> Viewer:
        """
        self.gamma() -> returns the gamma value for the viewer. Can only be called from the user interface thread. Use hiero.core.executeInMainThread if you need to call it from a non-ui thread.

        @return: a Viewer clip player's gamma value
        """
        ...
    def getAchievedFPS(self,) -> float:
        """
        self.getAchievedFPS() -> returns the average fps achieved by the viewer.

        @return: floating point frames per second average
        """
        ...
    def goToNextEdit(self,) -> Any:
        """
        self.goToNextEdit() -> Move playhead to next edit. Can only be called from the user interface thread.
        """
        ...
    def goToNextTag(self,) -> Any:
        """
        self.goToNextTag() -> Move playhead to next tag. Can only be called from the user interface thread.
        """
        ...
    def goToPrevEdit(self,) -> Any:
        """
        self.goToPrevEdit() -> Move playhead to previous edit. Can only be called from the user interface thread.
        """
        ...
    def goToPrevTag(self,) -> Any:
        """
        self.goToPrevTag() -> Move playhead to previous tag. Can only be called from the user interface thread.
        """
        ...
    def image(self,) -> Any:
        """
        self.image() -> returns the contents of the viewer as an image, including all overlays. Can only be called from the user interface thread.

        @return: a PySide6.QtGui.QImage object
        """
        ...
    def isCachingPaused(self,) -> bool:
        """
        self.isCachingPaused() -> get whether caching is paused.

        @return: bool
        """
        ...
    def layoutMode(self,) -> Viewer:
        """
        self.layoutMode() -> returns the layout mode the viewer is currently in.

        @return: a Viewer.LayoutMode object
        """
        ...
    def maskOverlayName(self,) -> str:
        """
        self.maskOverlayName() -> returns the name of the current mask overlay in the viewer. Can only be called from the user interface thread. Use hiero.core.executeInMainThread if you need to call it from a non-ui thread.

        @return: The name of the mask overlay currently active in the viewer
        """
        ...
    def maskOverlayStyle(self,) -> Any:
        """
        self.maskOverlayStyle() -> returns the current mask overlay style set in the viewer. Can only be called from the user interface thread. Use hiero.core.executeInMainThread if you need to call it from a non-ui thread.

        @return: The current mask overlay style active in the viewer
        """
        ...
    def overlaysShown(self,) -> bool:
        """
        self.overlaysShown() -> get whether overlays are shown in the viewer.

        @return: bool
        """
        ...
    def pan(self, dx:float, dy:float) -> Any:
        """
        self.pan(dx, dy) -> pans the Viewer by (dx, dy).

        @param dx: float value to pan in x by
        @param dy: float value to pan in y by
        """
        ...
    def pauseCaching(self,) -> Any:
        """
        self.pauseCaching() -> pause caching on the viewer.
        """
        ...
    def play(self,) -> Any:
        """
        self.play() -> starts playback in the viewer in the forward direction. Can only be called from the user interface thread. Use hiero.core.executeInMainThread if you need to call it from a non-ui thread.
        """
        ...
    def playBackwards(self,) -> Any:
        """
        self.playBackwards() -> starts playback in the viewer in the backwards direction. Can only be called from the user interface thread. Use hiero.core.executeInMainThread if you need to call it from a non-ui thread.
        """
        ...
    def playForwards(self,) -> Any:
        """
        self.playForwards() -> starts playback in the viewer in the forward direction. Can only be called from the user interface thread. Use hiero.core.executeInMainThread if you need to call it from a non-ui thread.
        """
        ...
    def playbackMode(self,) -> Viewer:
        """
        self.playbackMode() -> returns the compare mode for the viewer. Can only be called from the user interface thread. Use hiero.core.executeInMainThread if you need to call it from a non-ui thread.

        @return: a Viewer.PlaybackMode object
        """
        ...
    def playbackSpeed(self,) -> Any:
        """
        self.playbackSpeed() -> Get the current playback speed, which will be 0 if playback is not currently in progress.
        """
        ...
    def player(self, index:int) -> Player:
        """
        self.player(index) -> returns the player object attached to this viewer, based on the input index.

        @param index: integer index of the player to retrieve
        @return: hiero.ui.Player object
        """
        ...
    def resumeCaching(self,) -> Any:
        """
        self.resumeCaching() -> resume caching on the viewer.
        """
        ...
    def saturation(self,) -> Viewer:
        """
        self.saturation() -> returns the saturation value for the viewer. Can only be called from the user interface thread. Use hiero.core.executeInMainThread if you need to call it from a non-ui thread.

        @return: a Viewer clip player's saturation value
        """
        ...
    def selectedGuideOverlayNames(self,) -> Any:
        """
        self.selectedGuideOverlayNames() -> returns the names of the current guide overlays in the viewer. Can only be called from the user interface thread. Use hiero.core.executeInMainThread if you need to call it from a non-ui thread.

        @return: The names of all the guide overlays currently active in the viewer
        """
        ...
    def setChannels(self, channels) -> Any:
        """
        self.setChannels(channels) -> Sets the channels in the viewer. Can only be called from the user interface thread. Use hiero.core.executeInMainThread if you need to call it from a non-ui thread.

        @param channels: the channels to be set in the viewer
        """
        ...
    def setCompareMode(self, mode) -> Any:
        """
        self.setCompareMode(mode) -> changes the compare mode for the viewer. Can only be called from the user interface thread. Use hiero.core.executeInMainThread if you need to call it from a non-ui thread.

        @param compareMode: a Viewer.CompareMode value
        """
        ...
    def setDisplayTimecode(self,displayTimecode) -> None:
        """
        self.setDisplayTimecode(displayTimecode) -> Sets the viewer to display Timecode if 'displayTimecode' is True, or Timeline Frame otherwise

        @return: None
        """
        ...
    def setExpandState(self) -> Any:
        """
        self.setExpandState() -> set the expanded state of the viewer. Can only be called from the user interface thread. Use hiero.core.executeInMainThread if you need to call it from a non-ui thread.

        @param expanded: Expand viewer
        """
        ...
    def setFrameIncrement(self, frames:int|float) -> Any:
        """
        self.setFrameIncrement(frames) -> changes the frame increment for the viewer. Can only be called from the user interface thread. Use hiero.core.executeInMainThread if you need to call it from a non-ui thread.

        @param frames: the number of frames to skip or nudge
        """
        ...
    def setGain(self, gain) -> Any:
        """
        self.setGain(gain) -> changes the gain for the viewer. Can only be called from the user interface thread. Use hiero.core.executeInMainThread if you need to call it from a non-ui thread.

        @param gain: a gain value to be set in the viewer
        """
        ...
    def setGamma(self, gamma) -> Any:
        """
        self.setGamma(gamma) -> changes the gamma for the viewer. Can only be called from the user interface thread. Use hiero.core.executeInMainThread if you need to call it from a non-ui thread.

        @param gamma: a gamma value to be set in the viewer
        """
        ...
    def setGuideOverlayFromRemote(self) -> Any:
        """
        self.setGuideOverlayFromRemote() -> Sets the guide overlays in the viewer from a remote source. Can only be called from the user interface thread. Use hiero.core.executeInMainThread if you need to call it from a non-ui thread.

        @param overlayNames: the names of the overlays to be set
        @param remoteOverlaysAvailable: the names of the overlays that are available to the remote client
        """
        ...
    def setLayer(self, layerName:str) -> Any:
        """
        self.setLayer(layerName) -> Sets the channels layer in the viewer. Can only be called from the user interface thread. Use hiero.core.executeInMainThread if you need to call it from a non-ui thread.

        @param layerName: the name of the channels layer to be set in the viewer
        """
        ...
    def setLayoutMode(self, mode) -> Any:
        """
        self.setLayoutMode(mode) -> changes the layout mode for the viewer. Can only be called from the user interface thread. Use hiero.core.executeInMainThread if you need to call it from a non-ui thread.

        @param layoutMode: a Viewer.LayoutMode value indicating what layout to set the viewer to
        """
        ...
    def setMaskOverlayFromRemote(self) -> Any:
        """
        self.setMaskOverlayFromRemote() -> Sets the guide overlays in the viewer from a remote source. Can only be called from the user interface thread. Use hiero.core.executeInMainThread if you need to call it from a non-ui thread.

        @param remoteOverlayName: the name of the overlay to be set
        """
        ...
    def setMaskOverlayStyle(self) -> Any:
        """
        self.setMaskOverlayStyle() -> Sets the channels in the viewer. Can only be called from the user interface thread. Use hiero.core.executeInMainThread if you need to call it from a non-ui thread.

        @param pyStyle: the mask style to be set in the viewer
        """
        ...
    def setOverlaysShown(self, show:bool) -> Any:
        """
        self.setOverlaysShown(show) -> set whether overlays are shown in the viewer.

        @param show: bool
        """
        ...
    def setCompareMode(self, mode:Viewer) -> Any:
        """
        self.setCompareMode(mode) -> changes the playback mode for the viewer. Can only be called from the user interface thread. Use hiero.core.executeInMainThread if you need to call it from a non-ui thread.

        @param mode: a Viewer.PlaybackMode value
        """
        ...
    def setPlaybackSpeed(self,speed) -> Any:
        """
        self.setPlaybackSpeed(speed) -> Set the current playback speed. Setting to 0 will stop, -1 play in reverse, etc.
        """
        ...
    def setPlayer(self, index:int) -> Any:
        """
        self.setPlayer(index) -> sets the active player if index is a valid player index.

        @param index: integer index of the player to set as the active player
        """
        ...
    def setSaturation(self, saturation) -> Any:
        """
        self.setSaturation(saturation) -> changes the saturation for the viewer. Can only be called from the user interface thread. Use hiero.core.executeInMainThread if you need to call it from a non-ui thread.

        @param saturation: a saturation value to be set in the viewer
        """
        ...
    def setSequence(self) -> Any:
        """
        self.setSequence() -> set the sequence for this viewer

        @param sequence: the sequence to set on this viewer
        @param indexOfPlayer: index to specify which of the players the sequence should be set on
        """
        ...
    def setTime(self, time:int) -> Any:
        """
        self.setTime(time) -> seeks the play head of the viewer to the time parameter. Works the same as scrubbing the timeline in the viewer. Can only be called from the user interface thread. Use hiero.core.executeInMainThread if you need to call it from a non-ui thread.

        @param time: frame to set the play head to
        """
        ...
    def setTimeDisplayFormat(self) -> Any:
        """
        self.setTimeDisplayFormat() -> Change the current time display format of the viewer

        @param displayTimecode: Display timecode
        @param displayDropFrames: Display drop frames
        """
        ...
    def setTracksMask(self) -> Any:
        """
        self.setTracksMask() -> modify the status of the tracks of one of the buffers. Can only be called from the user interface thread. Use hiero.core.executeInMainThread if you need to call it from a non-ui thread.

        @param indexOfPlayer: integer index of the player
        @param tracksMask: TracksMask instance
        """
        ...
    def setView(self, name:str, viewIndex:Optional[int] = None) -> Any:
        """
        setView(name, viewIndex) -> If name matches an existing view then the Viewers's active view for viewIndex is set to the view given by name.
        @param name: string
        @param viewIndex: optional; integer (for example in stereo a viewIndex of 0 corresponds to the primary view and 1 to the secondary view)
        """
        ...
    def setZoomMode(self, mode) -> Any:
        """
        self.setZoomMode(mode) -> Change the current zoom mode. Use zoomAbsolute or zoomRelative for Fixed instead of this method.

        @param mode: ZoomMode
        """
        ...
    def stop(self,) -> Any:
        """
        self.stop() -> stops playback in the viewer. Can only be called from the user interface thread. Use hiero.core.executeInMainThread if you need to call it from a non-ui thread.
        """
        ...
    def syncShuttleTargetFPS(self) -> Any:
        """
        self.syncShuttleTargetFPS() -> Syncs the current target frame rate of the shuttle target frame rate

        @param fps: Target frame rate for the shuttle tool
        """
        ...
    def syncTargetFrameRate(self) -> Any:
        """
        self.syncTargetFrameRate() -> Syncs the target frame rate of the viewer when it is modifiedby other client during a sync review

        @param numerator: Numerator of the target frame rate
        @param denominator: Denominator of the target frame rate
        """
        ...
    def time(self,) -> Any:
        """
        self.time() -> returns the current frame of the viewer.
        """
        ...
    def toggleFullScreen(self,) -> Any:
        """
        self.toggleFullScreen() -> toggles full screen mode for the viewer. Can only be called from the user interface thread. Use hiero.core.executeInMainThread if you need to call it from a non-ui thread.
        """
        ...
    def toggleFullScreen1_1(self,) -> Any:
        """
        self.toggleFullScreen1_1() -> toggles 1:1 full screen mode for the viewer. Can only be called from the user interface thread. Use hiero.core.executeInMainThread if you need to call it from a non-ui thread.
        """
        ...
    def tracksMask(self) -> TracksMask:
        """
        self.tracksMask() -> returns status of the tracks of one of the buffers. Can only be called from the user interface thread. Use hiero.core.executeInMainThread if you need to call it from a non-ui thread.

        @param indexOfPlayer: integer index of the player
        @return: TracksMask instance
        """
        ...
    def translation(self,) -> Any:
        """
        self.translation() -> current translation.

        @return: QPointF
        """
        ...
    def view(self, viewIndex:Optional[int] = None) -> Any:
        """
        view(viewIndex) -> Returns the name of the active view for viewIndex.
        @param viewIndex: optional; integer (for example in stereo a viewIndex of 0 corresponds to the primary view and 1 to the secondary view)
        """
        ...
    def window(self,) -> Any:
        """
        self.window() -> Return the viewer window
        """
        ...
    def wipeTool(self,) -> Any:
        """
        self.wipeTool() -> return the wipe tool for this viewer
        """
        ...
    def zoom(self,) -> float:
        """
        self.zoom() -> current zoom.

        @return: float
        """
        ...
    def zoomAbsolute(self, centerX, centerY, zoom:int|float) -> Any:
        """
        self.zoomAbsolute(centerX, centerY, zoom) -> sets the zoom to a specific center and zoom level, ignoring previous zoom state.

        @param centerX: new relative center of the zoom
        @param centerY: new relative center of the zoom
        @param zoom: float value scale by
        """
        ...
    def zoomCenter(self,) -> Any:
        """
        self.zoomCenter() -> current zoomCenter.

        @return: QPointF
        """
        ...
    def zoomMode(self,) -> Any:
        """
        self.zoomMode() -> current zoom mode.

        @return: ZoomMode
        """
        ...
    def zoomRelative(self, centerX, centerY, zoomFactor) -> Any:
        """
        self.zoomRelative(centerX, centerY, zoomFactor) -> scales the images relatively and repositions the image.

        @param centerX: new x center of the images, in image pixels
        @param centerY: new y center of the images, in image pixels
        @param zoom: float value scale by
        """
        ...
    def zoomToActualSize(self,) -> Any:
        """
        self.zoomToActualSize() -> scales and centers the images to the full size of the images.
        """
        ...
    def zoomToFill(self,) -> Any:
        """
        self.zoomToFill() -> scales the images so that it fills the viewer window.
        """
        ...
    def zoomToFit(self,) -> Any:
        """
        self.zoomToFit() -> scales the images so that it fits in the viewer window, maintaining the pixel aspect ratio.
        """
        ...
    def zoomToFitHeight(self,) -> Any:
        """
        self.zoomToFitHeight() -> scales the images so that the height of the images fits in the viewer window, maintaining the pixel aspect ratio.
        """
        ...
    def zoomToFitWidth(self,) -> Any:
        """
        self.zoomToFitWidth() -> scales the images so that the width of the image fits in the viewer window, maintaining the pixel aspect ratio.
        """
        ...
    def zoomToActualSize(self,) -> Any:
        """
        self.zoomToActualSize() -> scales and centers the images to half the size of the images.
        """
        ...
    LayoutMode: Any = None
    CompareMode: Any = None
    PlaybackMode: Any = None
    ZoomMode: Any = None
    timeChanged = Signal()
    timeDisplayFormatChanged = Signal()
    maskOverlayChanged = Signal()
    sequenceChanged = Signal()
    maskOverlayStyleChanged = Signal()
    shuttleTargetFPSChanged = Signal()
    guideOverlayChanged = Signal()
    trackSelectionChanged = Signal()
    frameDisplayed = Signal()
    gammaChanged = Signal()
    currentLayerChanged = Signal()
    transformChanged = Signal()
    playheadStateChanged = Signal()
    playbackModeChanged = Signal()
    saturationChanged = Signal()
    playbackSpeedChanged = Signal()
    layoutModeChanged = Signal()
    channelsChanged = Signal()
    compareModeChanged = Signal()
    targetFrameRateChanged = Signal()
    gainChanged = Signal()
    staticMetaObject: Any = None
    def _goToTag(self, tag:str) -> Any:
        """
        Move playhead to Tag.
        If Tag (Tag Object or Tag name) does not exists on the Viewer's Sequence/Clip
        a KeyError is raised.

        @param tag: a Tag object or the name of the desired tag.
        """
        ...
    def _goToInTime(self) -> Any:
        """
        Move playhead to In point
        """
        ...
    def _goToOutTime(self) -> Any:
        """
        Move playhead to Out point
        """
        ...
    def _goToTrackItemStart(self, trackItem:Iterable) -> Any:
        """
        Move playhead to start of the trackItem.

        @param trackItem: sequence's track item.
        """
        ...
    def _goToTrackItemEnd(self, trackItem:Iterable) -> Any:
        """
        Move playhead to end of the trackItem.

        @param trackItem: sequence's track item.
        """
        ...
    def _goToTrackItemMiddle(self, trackItem:Iterable) -> Any:
        """
        Move playhead to middle of the trackItem.

        @param trackItem: sequence's track item.
        """
        ...
    def __init__(self,  *args, **kwargs) -> Any:
        """
        Initialize self.  See help(type(self)) for accurate signature.
        """
        ...
    blockSignals: Any = None
    childEvent: Any = None
    children: Any = None
    connect: Any = None
    connectNotify: Any = None
    customEvent: Any = None
    deleteLater: Any = None
    destroyed: Any = None
    disconnect: Any = None
    disconnectNotify: Any = None
    dumpObjectInfo: Any = None
    dumpObjectTree: Any = None
    dynamicPropertyNames: Any = None
    emit: Any = None
    event: Any = None
    eventFilter: Any = None
    findChild: Any = None
    findChildren: Any = None
    inherits: Any = None
    installEventFilter: Any = None
    isQuickItemType: Any = None
    isSignalConnected: Any = None
    isWidgetType: Any = None
    isWindowType: Any = None
    killTimer: Any = None
    metaObject: Any = None
    moveToThread: Any = None
    objectName: Any = None
    objectNameChanged: Any = None
    parent: Any = None
    property: Any = None
    receivers: Any = None
    removeEventFilter: Any = None
    sender: Any = None
    senderSignalIndex: Any = None
    setObjectName: Any = None
    setParent: Any = None
    setProperty: Any = None
    signalsBlocked: Any = None
    startTimer: Any = None
    thread: Any = None
    timerEvent: Any = None
    tr: Any = None
